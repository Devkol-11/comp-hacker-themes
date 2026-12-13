const vscode = require('vscode');
const fs = require('fs');
const path = require('path');
const { buildCss, patchHtml, META } = require('./fx');
const Global = vscode.ConfigurationTarget.Global;

// Settings a comp theme takes over while active; the user's own values come back when they leave.
function owned(c) {
	return {
		'editor.fontFamily': c.fontFamily,
		'editor.fontSize': c.fontSize,
		'editor.lineHeight': c.lineHeight,
		'editor.letterSpacing': c.letterSpacing,
		'editor.fontLigatures': !!c.ligatures,
		'editor.renderLineHighlight': 'all',
		'editor.cursorStyle': 'block',
		'editor.cursorBlinking': 'phase',
		'editor.cursorSmoothCaretAnimation': 'off',
		'terminal.integrated.fontFamily': c.fontFamily,
		'terminal.integrated.fontSize': c.fontSize,
		'terminal.integrated.lineHeight': 1.2,
		'terminal.integrated.cursorStyle': 'block',
		'terminal.integrated.cursorBlinking': true,
		// The DOM renderer has a see-through background, so the world shows behind the terminal too.
		'terminal.integrated.gpuAcceleration': c.world === 0 ? 'auto' : 'off',
	};
}

async function syncSettings(ctx) {
	const cfg = vscode.workspace.getConfiguration();
	const key = META[cfg.get('workbench.colorTheme')]?.key;
	const saved = ctx.globalState.get('savedSettings');
	if (key) {
		const want = owned(cfg.get(`compThemes.${key}`));
		// Snapshot the user's own values once per key, including keys added by later pack versions.
		const missing = Object.keys(want).filter((k) => !(saved && k in saved));
		if (missing.length) {
			const add = Object.fromEntries(missing.map((k) => [k, cfg.inspect(k).globalValue ?? null]));
			await ctx.globalState.update('savedSettings', { ...saved, ...add });
		}
		for (const [k, v] of Object.entries(want)) {
			if (cfg.inspect(k).globalValue !== v) await cfg.update(k, v, Global);
		}
	} else if (saved) {
		for (const [k, v] of Object.entries(saved)) await cfg.update(k, v ?? undefined, Global);
		await ctx.globalState.update('savedSettings', undefined);
	}
}

function workbenchDir() {
	for (const d of ['electron-browser', 'electron-sandbox']) {
		const dir = path.join(vscode.env.appRoot, 'out', 'vs', 'code', d, 'workbench');
		if (fs.existsSync(path.join(dir, 'workbench.html'))) return dir;
	}
}

// Writes comp-fx.css and the <link> to it into VS Code's workbench.html. Returns true when a reload is needed.
function syncEffects() {
	const cfg = vscode.workspace.getConfiguration('compThemes');
	const dir = workbenchDir();
	if (!dir) throw new Error("can't find VS Code's workbench.html in this version");
	const html = path.join(dir, 'workbench.html');
	const cssFile = path.join(dir, 'comp-fx.css');
	const on = cfg.get('effects');
	const src = fs.readFileSync(html, 'utf8');
	const next = patchHtml(src, on);
	let changed = next !== src;
	if (on) {
		const css = buildCss(Object.fromEntries(Object.values(META).map((m) => [m.key, cfg.get(m.key)])));
		if (!fs.existsSync(cssFile) || fs.readFileSync(cssFile, 'utf8') !== css) {
			fs.writeFileSync(cssFile, css);
			changed = true;
		}
	} else if (fs.existsSync(cssFile)) {
		fs.rmSync(cssFile);
		changed = true;
	}
	if (next !== src) fs.writeFileSync(html, next);
	return changed;
}

async function refresh(ctx) {
	await syncSettings(ctx);
	try {
		if (syncEffects()) {
			const pick = await vscode.window.showInformationMessage(
				'Comp themes: hacker effects updated. Reload the window to see them.',
				'Reload'
			);
			if (pick) vscode.commands.executeCommand('workbench.action.reloadWindow');
		}
	} catch (e) {
		vscode.window.showErrorMessage(`Comp themes: could not apply hacker effects: ${e.message}`);
	}
}

// Session readout in the status bar: real uptime and keystrokes since this window opened.
function startHud(ctx) {
	const item = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left, -1000);
	const started = Date.now();
	let keys = 0;
	const pad = (v) => String(v).padStart(2, '0');
	const render = () => {
		const cfg = vscode.workspace.getConfiguration();
		const m = META[cfg.get('workbench.colorTheme')];
		if (!m || cfg.get(`compThemes.${m.key}`).hud === false) return item.hide();
		const t = Math.floor((Date.now() - started) / 1000);
		item.text = `[up ${pad(Math.floor(t / 3600))}:${pad(Math.floor(t / 60) % 60)}:${pad(t % 60)}] [keys ${keys}]`;
		item.tooltip = `${m.machine}: time since this window opened, and characters typed`;
		item.show();
	};
	const timer = setInterval(render, 1000);
	ctx.subscriptions.push(item, { dispose: () => clearInterval(timer) },
		vscode.workspace.onDidChangeTextDocument((e) => {
			if (e.document.uri.scheme === 'file' || e.document.uri.scheme === 'untitled') {
				for (const ch of e.contentChanges) keys += Math.max(ch.text.length, ch.rangeLength ? 1 : 0);
			}
		}));
	render();
}

function activate(ctx) {
	startHud(ctx);
	ctx.subscriptions.push(
		vscode.window.onDidChangeActiveColorTheme(() => refresh(ctx)),
		vscode.workspace.onDidChangeConfiguration((e) => {
			if (e.affectsConfiguration('compThemes')) refresh(ctx);
		})
	);
	return refresh(ctx); // also re-applies the patch after a VS Code update wiped it
}

module.exports = { activate };
