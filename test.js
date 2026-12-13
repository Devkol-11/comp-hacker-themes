// node test.js : checks the workbench.html patch is reversible byte-for-byte and the CSS builds for every theme.
const assert = require('assert');
const { buildCss, patchHtml, MARK, META } = require('./fx');
const pkg = require('./package.json');

// Same shape as VS Code's workbench.html head/body boundary.
const original = '<html>\n\t<head>\n\t\t<link rel="stylesheet" href="../x.css">\n\t</head>\n\t<body></body>\n</html>\n';
const on = patchHtml(original, true);
assert.ok(on.includes(MARK) && on.includes('href="./comp-fx.css"'), 'link inserted');
assert.ok(on.indexOf(MARK) < on.indexOf('</head>'), 'link inside <head>');
assert.strictEqual(patchHtml(on, true), on, 'applying twice is a no-op');
assert.strictEqual(patchHtml(on, false), original, 'removal restores the original exactly');

const props = pkg.contributes.configuration.properties;
const labels = pkg.contributes.themes.map((t) => t.label);
const cfg = {};
for (const [name, m] of Object.entries(META)) {
	assert.ok(labels.includes(name), `${name} listed in package.json`);
	assert.ok(props[`compThemes.${m.key}`], `${name} has settings`);
	cfg[m.key] = props[`compThemes.${m.key}`].default;
}
const css = buildCss(cfg);
for (const name of Object.keys(META)) assert.ok(css.includes(`[class*="${name}"]`), `${name} has CSS`);
assert.ok(!/undefined|NaN/.test(css), 'every knob filled');
// Partial user settings must not break the CSS (VS Code merges object settings, but be safe).
assert.ok(!/undefined|NaN/.test(buildCss({ ...cfg, green: { uiFontFamily: 'monospace' } })), 'partial knobs');
console.log(`ok (${Object.keys(META).length} themes)`);
