// The world engine. Each comp machine gets:
//   - a world: animated layers drawn at z-index -1 inside the workbench (its own stacking context),
//     so they sit behind every panel and every letter;
//   - see-through surfaces so the world shows through editor, sidebar, tabs and status bar
//     (menus, hovers and pickers stay solid);
//   - a session chrome: prompt, active-line light, power-on flicker.
// Pure functions so test.js can check them without VS Code.

const fs = require('fs');
const path = require('path');
const META = require('./theme-meta.json');

const MARK = '<!-- comp-themes-fx -->';
const LINK = `\t\t${MARK}<link rel="stylesheet" href="./comp-fx.css">\n`;

const n = (v) => Number(v) || 0;
const rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)).join(',');
const svg = (name) =>
	`url("data:image/svg+xml;base64,${fs.readFileSync(path.join(__dirname, 'worlds', name)).toString('base64')}")`;

// Surfaces made see-through while a comp world is on.
const CLEAR_VARS = [
	'editor-background', 'editorGutter-background', 'editorPane-background', 'editorGroup-emptyBackground',
	'editorGroupHeader-tabsBackground', 'editorGroupHeader-noTabsBackground', 'tab-inactiveBackground',
	'tab-unfocusedInactiveBackground', 'breadcrumb-background', 'minimap-background',
	'sideBar-background', 'sideBarSectionHeader-background', 'sideBarTitle-background',
	'activityBar-background', 'activityBarTop-background', 'panel-background', 'panelSectionHeader-background',
	'terminal-background', 'statusBar-background', 'statusBar-noFolderBackground',
	'titleBar-activeBackground', 'titleBar-inactiveBackground', 'surface-background', 'modernSideBar-background',
];
// VS Code 1.150's floating "modern UI" panels read these un-prefixed variables.
const CLEAR_RAW = ['--modern-ui-opaque-sidebar-background', '--modern-ui-sidebar-background'];
const PARTS = ['.monaco-grid-view', '.part.titlebar', '.part.activitybar', '.part.sidebar', '.part.editor',
	'.part.panel', '.part.auxiliarybar', '.part.statusbar', '.part.editor > .content', '.split-view-view',
	'.editor-group-container', '.editor-container'];

const LAYER = 'content: ""; position: fixed; pointer-events: none; z-index: -1;';

// ---------- worlds ----------

function phosphor(m, c, motion) {
	const id = rgb(m.id);
	return {
		base: `radial-gradient(ellipse 120% 95% at 50% 42%, #29303a 0%, #222830 55%, #13171c 100%)`,
		// Scanlines, an even sheen across the glass, and the thin reflection a curved tube catches at its top edge.
		l0: `${LAYER} inset: 0; background:
			repeating-linear-gradient(to bottom, rgba(0,0,0,${n(c.scanlines)}) 0 1px, transparent 1px 3px),
			radial-gradient(ellipse 70% 16% at 50% 0%, rgba(210,255,220,0.05), transparent 100%),
			radial-gradient(ellipse 55% 40% at 50% 38%, rgba(${id},0.035), transparent 100%);`,
		// Rolling refresh band, the slow bar every CRT draws down the glass.
		l1: `${LAYER} left: 0; right: 0; top: 0; height: 26vh; background: linear-gradient(to bottom, transparent,
			rgba(${id},0.035) 40%, rgba(190,255,200,0.06) 50%, rgba(${id},0.035) 60%, transparent);
			${motion ? 'animation: comp-roll 11s linear infinite;' : 'display: none;'}`,
		// Phosphor grain (still, never animated) and the tube's darker curved corners.
		l2: `${LAYER} inset: 0; opacity: 0.28; background: ${svg('grain.svg')} 0 0 / 240px 240px repeat;
			box-shadow: inset 0 0 90px 30px rgba(0,0,0,0.45);`,
		keyframes: `@keyframes comp-roll { from { transform: translateY(-30vh); } to { transform: translateY(110vh); } }`,
	};
}

function nightsky(m, c, motion) {
	return {
		base: `linear-gradient(112deg, transparent 28%, rgba(130,150,255,0.045) 44%, rgba(185,170,255,0.07) 50%, rgba(130,150,255,0.045) 56%, transparent 72%),
			radial-gradient(ellipse 45% 35% at 82% 16%, rgba(96,64,190,0.14), transparent 70%),
			radial-gradient(ellipse 50% 40% at 12% 92%, rgba(30,110,200,0.12), transparent 70%),
			linear-gradient(to bottom, #081236 0%, #050b1e 48%, #02050e 100%)`,
		// Far stars drift slowly; near stars twinkle and drift slower still (parallax).
		l0: `${LAYER} top: 0; bottom: 0; left: 0; right: -900px; will-change: transform;
			background: ${svg('stars-far.svg')} 0 0 / 900px 700px repeat;
			${motion ? 'animation: comp-drift-far 420s linear infinite;' : ''}`,
		l1: `${LAYER} top: 0; bottom: 0; left: 0; right: -1400px; will-change: transform, opacity;
			background: ${svg('stars-near.svg')} 0 0 / 1400px 1000px repeat;
			${motion ? 'animation: comp-twinkle 5.5s ease-in-out infinite alternate, comp-drift-near 900s linear infinite;' : ''}`,
		// A rare shooting star.
		l2: motion
			? `${LAYER} top: 9vh; left: 74vw; width: 190px; height: 2px; border-radius: 2px; opacity: 0;
				background: linear-gradient(90deg, transparent, rgba(215,232,255,0.95));
				box-shadow: 0 0 8px rgba(190,215,255,0.6); animation: comp-shoot 19s linear infinite 4s;`
			: 'display: none;',
		keyframes: `
@keyframes comp-drift-far { from { transform: translateX(0); } to { transform: translateX(-900px); } }
@keyframes comp-drift-near { from { transform: translateX(0); } to { transform: translateX(-1400px); } }
@keyframes comp-twinkle { from { opacity: 1; } to { opacity: 0.45; } }
@keyframes comp-shoot {
	0% { opacity: 0; transform: translate(0, 0) rotate(154deg); }
	0.8% { opacity: 1; }
	4.5% { opacity: 0; transform: translate(-460px, 220px) rotate(154deg); }
	100% { opacity: 0; transform: translate(-460px, 220px) rotate(154deg); }
}`,
	};
}

function sonar(m, c, motion) {
	const id = rgb(m.id);
	const at = '78% 72%';
	return {
		base: `radial-gradient(circle at ${at}, #1c1408 0%, #110c06 42%, #070503 100%)`,
		// Range rings, crosshair and scanlines.
		l0: `${LAYER} inset: 0; background:
			repeating-linear-gradient(to bottom, rgba(0,0,0,${n(c.scanlines)}) 0 1px, transparent 1px 3px),
			repeating-radial-gradient(circle at ${at}, rgba(${id},0.075) 0 1px, transparent 1px 96px),
			linear-gradient(90deg, transparent calc(78% - 0.5px), rgba(${id},0.07) calc(78% - 0.5px), rgba(${id},0.07) calc(78% + 0.5px), transparent calc(78% + 0.5px)),
			linear-gradient(transparent calc(72% - 0.5px), rgba(${id},0.07) calc(72% - 0.5px), rgba(${id},0.07) calc(72% + 0.5px), transparent calc(72% + 0.5px));`,
		// The sweep arm with its fading trail, leading edge brightest.
		l1: `${LAYER} width: 200vmax; height: 200vmax; left: calc(78vw - 100vmax); top: calc(72vh - 100vmax); border-radius: 50%;
			background: conic-gradient(from 0deg, transparent 0deg 280deg, rgba(${id},0.035) 330deg, rgba(${id},0.13) 359deg, rgba(255,214,120,0.22) 360deg);
			-webkit-mask-image: radial-gradient(circle, #000 0%, #000 22%, transparent 42%);
			${motion ? 'animation: comp-sweep 9s linear infinite;' : ''}`,
		// Contacts that ping.
		l2: `${LAYER} inset: 0; background:
			radial-gradient(circle 4px at 63% 44%, rgba(255,210,120,0.65), transparent),
			radial-gradient(circle 18px at 63% 44%, rgba(${id},0.12), transparent),
			radial-gradient(circle 3px at 88% 58%, rgba(255,210,120,0.55), transparent),
			radial-gradient(circle 14px at 88% 58%, rgba(${id},0.10), transparent),
			radial-gradient(circle 3px at 71% 88%, rgba(255,210,120,0.5), transparent);
			${motion ? 'animation: comp-ping 9s ease-out infinite;' : ''}`,
		keyframes: `
@keyframes comp-sweep { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
@keyframes comp-ping { 0% { opacity: 1; } 55% { opacity: 0.12; } 100% { opacity: 1; } }`,
	};
}

function breach(m, c, motion) {
	const id = rgb(m.id);
	return {
		base: `radial-gradient(ellipse 90% 60% at 50% 0%, #22091a 0%, #0e0608 55%, #060203 100%)`,
		// Hex dump rain.
		fade: 0.6,
		l0: `${LAYER} top: -990px; bottom: 0; left: 0; right: 0; will-change: transform;
			background: ${svg('hexrain.svg')} 0 0 / 644px 990px repeat;
			${motion ? 'animation: comp-rain 55s linear infinite;' : ''}`,
		l1: 'display: none;',
		// Intrusion alert breathing at the edges.
		l2: `${LAYER} inset: 0; box-shadow: inset 0 0 140px rgba(${id},0.12);
			background: repeating-linear-gradient(to bottom, rgba(0,0,0,${n(c.scanlines)}) 0 1px, transparent 1px 3px);
			${motion ? 'animation: comp-alert 3.5s ease-in-out infinite alternate;' : ''}`,
		keyframes: `
@keyframes comp-rain { from { transform: translateY(0); } to { transform: translateY(990px); } }
@keyframes comp-alert { from { opacity: 0.35; } to { opacity: 1; } }
@keyframes comp-glitch {
	0%, 91%, 93.5%, 100% { transform: none; text-shadow: none; }
	91.5% { transform: translateX(3px); text-shadow: -2px 0 rgba(0,255,230,0.6), 2px 0 rgba(255,0,70,0.8); }
	92.5% { transform: translateX(-2px) skewX(-8deg); text-shadow: 2px 0 rgba(0,255,230,0.6), -2px 0 rgba(255,0,70,0.8); }
}`,
		extra: motion ? `animation: comp-glitch 12s steps(1) infinite;` : '',
	};
}

function neonrain(m, c, motion) {
	return {
		base: `radial-gradient(ellipse 60% 45% at 18% 100%, rgba(255,79,216,0.11), transparent 70%),
			radial-gradient(ellipse 55% 40% at 85% 100%, rgba(127,232,255,0.08), transparent 70%),
			linear-gradient(to bottom, #130a24 0%, #0e071b 50%, #07040d 100%)`,
		// Out-of-focus city lights drifting past the window.
		fade: 0.34,
		l0: `${LAYER} top: 0; bottom: 0; left: 0; right: -1600px; will-change: transform;
			background: ${svg('bokeh.svg')} 0 0 / 1600px 100% repeat-x;
			${motion ? 'animation: comp-bokeh 300s linear infinite;' : ''}`,
		// Far rain: fine, slow. Near rain: longer streaks, a little faster. Both slant with the wind.
		l1: `${LAYER} top: -600px; bottom: 0; left: 0; right: -120px; opacity: 0.5; will-change: transform;
			background: ${svg('rain-far.svg')} 0 0 / 400px 600px repeat;
			${motion ? 'animation: comp-rain-far 6s linear infinite;' : ''}`,
		l2: `${LAYER} top: -700px; bottom: 0; left: 0; right: -140px; opacity: 0.55; will-change: transform;
			background: ${svg('rain-near.svg')} 0 0 / 500px 700px repeat;
			${motion ? 'animation: comp-rain-near 3.8s linear infinite;' : ''}`,
		keyframes: `
@keyframes comp-bokeh { from { transform: translateX(0); } to { transform: translateX(-1600px); } }
@keyframes comp-rain-far { from { transform: translate(0, 0); } to { transform: translate(-108px, 600px); } }
@keyframes comp-rain-near { from { transform: translate(0, 0); } to { transform: translate(-126px, 700px); } }`,
	};
}

function topo(m, c, motion) {
	const id = rgb(m.id);
	const pin = (x, y) => `radial-gradient(circle 3px at ${x} ${y}, rgba(255,207,107,0.95), transparent),
			radial-gradient(circle 16px at ${x} ${y}, transparent 11px, rgba(255,207,107,0.45) 12px, transparent 14px)`;
	return {
		base: `radial-gradient(ellipse 80% 70% at 50% 45%, #072420 0%, #04120f 55%, #020807 100%)`,
		// Contour map panning underneath, like a drone's ground track.
		fade: 0.26,
		l0: `${LAYER} top: -1200px; left: -1800px; right: 0; bottom: 0; will-change: transform;
			background: ${svg('topo.svg')} 0 0 / 1800px 1200px repeat;
			${motion ? 'animation: comp-pan 900s linear infinite;' : ''}`,
		// Coordinate grid: major lines every 120px, minor every 24px.
		l1: `${LAYER} inset: 0; background:
			linear-gradient(rgba(${id},0.07) 1px, transparent 1px) 0 0 / 100% 120px,
			linear-gradient(90deg, rgba(${id},0.07) 1px, transparent 1px) 0 0 / 120px 100%,
			linear-gradient(rgba(${id},0.025) 1px, transparent 1px) 0 0 / 100% 24px,
			linear-gradient(90deg, rgba(${id},0.025) 1px, transparent 1px) 0 0 / 24px 100%;`,
		// Waypoints that breathe slowly.
		l2: `${LAYER} inset: 0; background: ${pin('62%', '30%')}, ${pin('84%', '64%')}, ${pin('70%', '86%')}, ${pin('91%', '22%')};
			${motion ? 'animation: comp-breathe 6s ease-in-out infinite alternate;' : ''}`,
		keyframes: `
@keyframes comp-pan { from { transform: translate(0, 0); } to { transform: translate(1800px, 1200px); } }
@keyframes comp-breathe { from { opacity: 0.35; } to { opacity: 1; } }`,
	};
}

const WORLDS = { phosphor, nightsky, sonar, breach, neonrain, topo };

// ---------- per-machine stylesheet ----------

function layer(theme, c) {
	const m = META[theme];
	const s = `.monaco-workbench[class*="${theme}"]`;
	const id = rgb(m.id);
	const motion = c.motion !== false;
	const strength = Math.min(Math.max(c.world === undefined ? 1 : n(c.world), 0), 1);
	const glow = Math.min(Math.max(n(c.glow), 0), 1);
	const w = strength > 0 ? WORLDS[m.world](m, c, motion) : null;

	const css = [`\n/* ==== ${theme}: ${m.machine} ==== */`];
	css.push(`${s} { font-family: ${c.uiFontFamily} !important; }`);
	css.push(`${s} * { border-radius: 0 !important; }`);
	// Pixel fonts with a small x-height (VT323) need a larger size to match VS Code's 13px interface text.
	if (n(c.uiFontSize) > 0) {
		// Only text nodes: sizing whole rows also enlarges file icons, which then overlap the names.
		css.push(`${s} .monaco-list-row .label-name, ${s} .monaco-list-row .label-description, ${s} .tab .label-name,
${s} .statusbar-item, ${s} .composite.title h2, ${s} .pane-header .title, ${s} .breadcrumbs-control .label-name,
${s} .menubar-menu-button, ${s} .window-title { font-size: ${n(c.uiFontSize)}px !important; }`);
	}
	if (c.boot !== false && motion) css.push(`${s} { animation: comp-boot 0.9s ease-out 1; }`);

	if (w) {
		css.push(`${s} { isolation: isolate; background: ${w.base} !important;
	${CLEAR_VARS.map((v) => `--vscode-${v}: transparent !important;`).join(' ')}
	${CLEAR_RAW.map((v) => `${v}: transparent !important;`).join(' ')}
	--vscode-tab-activeBackground: rgba(${id},0.07) !important;
	--vscode-editorStickyScroll-background: ${m.bg}e6 !important;
	--vscode-sideBarStickyScroll-background: ${m.chrome}e6 !important; }`);
		const strong = `${s}.monaco-workbench.monaco-workbench`;
		css.push(`${PARTS.map((p) => `${strong} ${p}`).join(', ')} { background-color: transparent !important; ${CLEAR_RAW.map((v) => `${v}: transparent !important;`).join(' ')} }`);
		css.push(`${s}::before { ${w.l0} opacity: ${strength * (w.fade || 1)}; }`);
		css.push(`${s} > .monaco-grid-view::before { ${w.l1} }`);
		css.push(`${s} > .monaco-grid-view::after { ${w.l2} }`);
		if (w.extra) css.push(`${s} .part.titlebar .window-title { ${w.extra} }`);
		css.push(w.keyframes);
	}

	// Phosphor bleed: a 1px shadow in the glyph's own colour thickens thin CRT strokes (no halo).
	if (n(c.bleed) > 0) {
		css.push(`${s} .monaco-editor .view-lines span { text-shadow: 0 0 ${n(c.bleed)}px currentColor; }`);
	}

	// Edges only: vignette never reaches the middle of the code.
	if (n(c.vignette) > 0) {
		css.push(`${s}::after { content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 100000;
	background: radial-gradient(ellipse at center, transparent 62%, rgba(0,0,0,${n(c.vignette)}) 100%); }`);
	}

	// Light on the line you are editing (the glow moved off the letters, onto the beam behind them).
	if (glow > 0) {
		css.push(`${s} .monaco-editor .view-overlays .current-line {
	background: linear-gradient(90deg, rgba(${id},${(0.2 * glow).toFixed(3)}), rgba(${id},${(0.06 * glow).toFixed(3)}) 45%, transparent 92%) !important;
	box-shadow: 0 0 26px rgba(${id},${(0.14 * glow).toFixed(3)}); border: 0 !important; }
${s} .monaco-editor .margin-view-overlays .current-line-margin { background: rgba(${id},${(0.12 * glow).toFixed(3)}) !important; border: 0 !important; }
${s} .monaco-editor .line-numbers.active-line-number { text-shadow: 0 0 8px rgba(${id},${(0.9 * glow).toFixed(2)}); }
${s} .monaco-editor .cursors-layer .cursor { box-shadow: 0 0 10px rgba(${id},${(0.9 * glow).toFixed(2)}); }
${s} .tab.active .label-name, ${s} .statusbar::before, ${s} .part.sidebar .composite.title h2 { text-shadow: 0 0 7px rgba(${id},${(0.7 * glow).toFixed(2)}); }`);
	}

	// Session chrome: the machine's prompt and paths instead of product labels.
	css.push(`${s} .monaco-editor .line-numbers.active-line-number::before { content: ">"; position: absolute; left: 2px; color: ${m.id}; }
${s} .tab.active .label-name::before { content: "> "; color: ${m.id}; }
${s} .statusbar::before { content: "root@${m.machine}:~$"; color: ${m.id}; padding: 0 10px; align-self: center; white-space: nowrap; }
${s} .part.sidebar .composite.title h2 { text-transform: lowercase; color: ${m.id}; }
${s} .part.sidebar .composite.title h2::before { content: "~/"; }
${s} .pane-header .title { text-transform: lowercase !important; }
${s} .pane-header .title::before { content: "./"; }`);
	return css.join('\n');
}

function buildCss(cfg) {
	return `/* Generated by the comp themes extension from compThemes.* settings. Edit the settings, not this file. */
@keyframes comp-boot {
	0% { clip-path: inset(49.7% 0 49.7% 0); filter: brightness(4) saturate(0); }
	30% { clip-path: inset(49.7% 0 49.7% 0); filter: brightness(3) saturate(0.4); }
	55% { clip-path: inset(0 0 0 0); filter: brightness(1.7); }
	100% { clip-path: inset(0 0 0 0); filter: none; }
}
@media (prefers-reduced-motion: reduce) {
	.monaco-workbench[class*="comp_"], .monaco-workbench[class*="comp_"]::before,
	.monaco-workbench[class*="comp_"] > .monaco-grid-view::before, .monaco-workbench[class*="comp_"] > .monaco-grid-view::after,
	.monaco-workbench[class*="comp_"] .window-title { animation: none !important; }
}
${Object.keys(META).map((t) => layer(t, cfg[META[t].key] || {})).join('\n')}
`;
}

// Adds (on=true) or removes our one marked <link> line; anything else in the file is untouched.
function patchHtml(src, on) {
	const has = src.includes(MARK);
	if (on && !has) return src.replace(/^([ \t]*)<\/head>/m, `${LINK}$1</head>`);
	if (!on && has) return src.replace(LINK, '');
	return src;
}

module.exports = { buildCss, patchHtml, MARK, META };
