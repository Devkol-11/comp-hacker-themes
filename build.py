"""Single source for the comp hacker themes.

Run: python build.py
Writes themes/<name>-color-theme.json, theme-meta.json (read by fx.js / extension.js) and the
theme list + settings in package.json, then checks every colour pair for readable contrast.

The formula: "phosphor + signal colours"
  1. One seamless surface (the Prime Stream method): chrome one shade darker than the editor,
     no borders, so the window reads as a single screen.
  2. One identity hue per theme carries the hacker look: keywords, functions, cursor, UI bars.
  3. Three signal hues give every literal its own colour: strings, numbers, types.
  4. Plain variables use a calm neutral ink, so the eye lands on meaning first.
  5. Style marks meaning, as popular themes do: italic = comments, parameters, this/self,
     built-ins; bold = declarations; underline = mutable variables and links;
     strikethrough = deprecated.
  6. Effects sit behind the text (scanlines, grid) or at the edges (vignette, flare).
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent

THEMES = [
    dict(
        name="comp_green", label="comp_green",
        about="Green CRT terminal on a slate screen, blue lens flare (from t1)",
        chrome="#232931", bg="#2a313b", raised="#343d49", line="#313a46", guide="#3a4650",
        id="#4cdc62",      # identity: phosphor green
        kw="#4cdc62", fn="#8dff9c", ink="#d2e6d6", prop="#a9d6b4",
        type="#5fd7e0", string="#e8cf72", num="#ff9f6e",
        punct="#8aa894", param="#c4f2cd", self="#4cdc62",
        comment="#8aa594", muted="#7f9a88",
        find="#6c9ce4", err="#ff7b7b", warn="#e5c76b",
        light="108,156,228",  # lens-flare blue
        fx=dict(fontFamily="'IBM Plex Mono', 'JetBrains Mono', monospace",
                uiFontFamily="'Glass TTY VT220', 'IBM Plex Mono', monospace",
                fontSize=15, lineHeight=1.6, letterSpacing=0, ligatures=False,
                glow=0, glowStrength=35, scanlines=0.12, vignette=0.3, flare=0.22, grid=0, flicker=False),
    ),
    dict(
        name="comp_blue", label="comp_blue",
        about="Cyan and blue code floating in a navy void (from t2)",
        chrome="#01040d", bg="#040a1b", raised="#0b1b34", line="#081530", guide="#10284a",
        id="#35a6ec",
        kw="#35a6ec", fn="#8fdcff", ink="#d3e6f0", prop="#a6c8dc",
        type="#5fe3c0", string="#ecc77a", num="#c79bff",
        punct="#7d9cb8", param="#bfe0f5", self="#35a6ec",
        comment="#6688ad", muted="#5f7fa3",
        find="#35a6ec", err="#ff7b8f", warn="#e8c66a",
        light="40,110,200",  # grid navy
        fx=dict(fontFamily="'Ubuntu Mono', monospace",
                uiFontFamily="'Ubuntu Mono', monospace",
                fontSize=17, lineHeight=1.55, letterSpacing=0.2, ligatures=False,
                glow=0, glowStrength=35, scanlines=0, vignette=0.3, flare=0, grid=0.05, flicker=False),
    ),
    dict(
        name="comp_amber", label="comp_amber",
        about="Amber phosphor terminal on warm black, like an IBM 5151 monitor",
        chrome="#0b0804", bg="#120d07", raised="#22190d", line="#1b140a", guide="#2e2414",
        id="#ffb000",      # P3 amber phosphor
        kw="#ffb000", fn="#ffd27a", ink="#f2e4c8", prop="#dcc49c",
        type="#7fd1c3", string="#b8d47a", num="#ff7a59",
        punct="#ab9670", param="#f7deb0", self="#ffb000",
        comment="#9a8560", muted="#958160",
        find="#ffb000", err="#ff6f61", warn="#ffd27a",
        light="255,176,0",
        fx=dict(fontFamily="'Space Mono', 'IBM Plex Mono', monospace",
                uiFontFamily="'Space Mono', monospace",
                fontSize=14, lineHeight=1.7, letterSpacing=0, ligatures=False,
                glow=0, glowStrength=35, scanlines=0.14, vignette=0.35, flare=0, grid=0, flicker=False),
    ),
    dict(
        name="comp_red", label="comp_red",
        about="Red-team console: crimson on near-black",
        chrome="#080405", bg="#0f0709", raised="#211016", line="#190b10", guide="#2e141b",
        id="#ff3b5c",
        kw="#ff5470", fn="#ff9aae", ink="#f1dfe3", prop="#d8b6be",
        type="#b99bff", string="#7fe0c8", num="#ffb86b",
        punct="#ad8790", param="#f6c9d2", self="#ff5470",
        comment="#9a727c", muted="#94707a",
        find="#ff3b5c", err="#ff3b5c", warn="#ffb86b",
        light="255,59,92",
        fx=dict(fontFamily="'JetBrains Mono', 'IBM Plex Mono', monospace",
                uiFontFamily="'JetBrains Mono', monospace",
                fontSize=15, lineHeight=1.6, letterSpacing=0, ligatures=False,
                glow=0, glowStrength=35, scanlines=0.08, vignette=0.35, flare=0, grid=0, flicker=False),
    ),
]

CLEAR = "#00000000"


def ui(p):
    i, ch, bg, ink = p["id"], p["chrome"], p["bg"], p["ink"]
    return {
        "focusBorder": CLEAR,
        "contrastBorder": CLEAR,
        "foreground": ink,
        "descriptionForeground": p["muted"],
        "errorForeground": p["err"],
        "icon.foreground": p["prop"],
        "selection.background": i + "40",
        "widget.shadow": "#00000060",
        "widget.border": p["guide"],
        "sash.hoverBorder": i + "80",
        "textLink.foreground": i,
        "textLink.activeForeground": p["fn"],
        "textPreformat.foreground": p["string"],
        "textCodeBlock.background": ch,
        "textBlockQuote.background": ch,
        "textBlockQuote.border": i,

        "titleBar.activeBackground": ch,
        "titleBar.activeForeground": ink,
        "titleBar.inactiveBackground": ch,
        "titleBar.inactiveForeground": p["muted"],
        "titleBar.border": CLEAR,
        "menu.background": ch,
        "menu.foreground": ink,
        "menu.selectionBackground": i,
        "menu.selectionForeground": ch,
        "menu.separatorBackground": p["guide"],
        "menu.border": p["guide"],
        "menubar.selectionBackground": p["raised"],
        "commandCenter.background": bg,
        "commandCenter.foreground": p["prop"],
        "commandCenter.border": p["guide"],
        "commandCenter.activeBackground": p["raised"],

        "activityBar.background": ch,
        "activityBar.foreground": i,
        "activityBar.inactiveForeground": p["muted"],
        "activityBar.activeBorder": i,
        "activityBar.border": CLEAR,
        "activityBarBadge.background": i,
        "activityBarBadge.foreground": ch,

        "sideBar.background": ch,
        "sideBar.foreground": p["prop"],
        "sideBar.border": CLEAR,
        "sideBarTitle.foreground": i,
        "sideBarSectionHeader.background": ch,
        "sideBarSectionHeader.foreground": i,
        "sideBarSectionHeader.border": CLEAR,

        # Inverse video: the selected row is a solid identity bar with dark text, like a VT220.
        "list.activeSelectionBackground": i,
        "list.activeSelectionForeground": ch,
        "list.activeSelectionIconForeground": ch,
        "list.inactiveSelectionBackground": p["raised"],
        "list.inactiveSelectionForeground": ink,
        "list.hoverBackground": p["line"],
        "list.hoverForeground": ink,
        "list.focusOutline": CLEAR,
        "list.focusAndSelectionOutline": CLEAR,
        "list.highlightForeground": i,
        "list.focusHighlightForeground": ch,
        "list.errorForeground": p["err"],
        "list.warningForeground": p["warn"],
        "tree.indentGuidesStroke": p["guide"],

        "editorGroupHeader.tabsBackground": ch,
        "editorGroupHeader.tabsBorder": CLEAR,
        "editorGroupHeader.border": CLEAR,
        "editorGroup.border": p["guide"],
        "tab.activeBackground": bg,
        "tab.activeForeground": ink,
        "tab.activeBorderTop": i,
        "tab.activeBorder": CLEAR,
        "tab.unfocusedActiveBorderTop": p["muted"],
        "tab.inactiveBackground": ch,
        "tab.inactiveForeground": p["muted"],
        "tab.hoverBackground": p["line"],
        "tab.border": CLEAR,
        "breadcrumb.foreground": p["muted"],
        "breadcrumb.focusForeground": ink,
        "breadcrumb.activeSelectionForeground": i,
        "breadcrumb.background": bg,

        "editor.background": bg,
        "editor.foreground": ink,
        "editorLineNumber.foreground": p["muted"] + "a0",
        "editorLineNumber.activeForeground": i,
        "editorCursor.foreground": i,
        "editorCursor.background": bg,
        "editor.selectionBackground": i + "38",
        "editor.inactiveSelectionBackground": i + "1c",
        "editor.selectionHighlightBackground": i + "1c",
        "editor.selectionHighlightBorder": i + "50",
        "editor.wordHighlightBackground": p["fn"] + "16",
        "editor.wordHighlightBorder": p["fn"] + "40",
        "editor.wordHighlightStrongBackground": p["fn"] + "24",
        "editor.findMatchBackground": p["find"] + "60",
        "editor.findMatchBorder": p["find"],
        "editor.findMatchHighlightBackground": p["find"] + "30",
        "editor.lineHighlightBackground": p["line"] + "c0",
        "editor.lineHighlightBorder": CLEAR,
        "editor.rangeHighlightBackground": i + "12",
        "editorWhitespace.foreground": p["guide"],
        "editorIndentGuide.background1": p["guide"],
        "editorIndentGuide.activeBackground1": p["muted"] + "90",
        "editorRuler.foreground": p["guide"],
        "editorBracketMatch.background": i + "28",
        "editorBracketMatch.border": i + "90",
        # Bracket pairs cycle identity -> signal hues, so nesting depth reads at a glance.
        **{f"editorBracketHighlight.foreground{n}": c
           for n, c in enumerate([i, p["type"], p["string"], i, p["type"], p["string"]], 1)},
        "editorBracketHighlight.unexpectedBracket.foreground": p["err"],
        "editorBracketPairGuide.activeBackground1": i + "70",
        "editorBracketPairGuide.activeBackground2": p["type"] + "70",
        "editorBracketPairGuide.activeBackground3": p["string"] + "70",
        "editorGutter.background": bg,
        "editorGutter.addedBackground": i,
        "editorGutter.modifiedBackground": p["type"],
        "editorGutter.deletedBackground": p["err"],
        "editorError.foreground": p["err"],
        "editorWarning.foreground": p["warn"],
        "editorInfo.foreground": p["type"],
        "editorHint.foreground": p["muted"],
        "editorCodeLens.foreground": p["muted"],
        "editorInlayHint.foreground": p["muted"],
        "editorInlayHint.background": p["raised"] + "80",
        "editorGhostText.foreground": p["muted"],
        "editorLink.activeForeground": i,
        "editorOverviewRuler.border": CLEAR,
        "editorOverviewRuler.findMatchForeground": p["find"],
        "editorOverviewRuler.selectionHighlightForeground": i + "80",
        "editorWidget.background": ch,
        "editorWidget.border": p["guide"],
        "editorSuggestWidget.background": ch,
        "editorSuggestWidget.border": p["guide"],
        "editorSuggestWidget.foreground": ink,
        "editorSuggestWidget.selectedBackground": i,
        "editorSuggestWidget.selectedForeground": ch,
        "editorSuggestWidget.selectedIconForeground": ch,
        "editorSuggestWidget.highlightForeground": i,
        "editorSuggestWidget.focusHighlightForeground": ch,
        "editorHoverWidget.background": ch,
        "editorHoverWidget.border": p["guide"],
        "editorStickyScroll.background": bg,
        "editorStickyScroll.shadow": "#00000060",
        "editorStickyScrollHover.background": p["line"],
        "peekView.border": i,
        "peekViewEditor.background": ch,
        "peekViewResult.background": ch,
        "peekViewTitle.background": ch,
        "peekViewEditor.matchHighlightBackground": p["find"] + "40",
        "minimap.background": bg,
        "minimap.selectionHighlight": i + "80",
        "minimapSlider.background": ink + "14",
        "minimapSlider.hoverBackground": ink + "24",
        "scrollbar.shadow": CLEAR,
        "scrollbarSlider.background": ink + "18",
        "scrollbarSlider.hoverBackground": ink + "30",
        "scrollbarSlider.activeBackground": i + "60",

        "panel.background": ch,
        "panel.border": p["guide"],
        "panelTitle.activeForeground": i,
        "panelTitle.inactiveForeground": p["muted"],
        "panelTitle.activeBorder": i,
        "panelSection.border": CLEAR,
        "terminal.background": ch,
        "terminal.foreground": ink,
        "terminal.selectionBackground": i + "40",
        "terminalCursor.foreground": i,
        "terminalCursor.background": ch,
        "terminal.ansiBlack": ch,
        "terminal.ansiRed": p["err"],
        "terminal.ansiGreen": "#4cdc62",
        "terminal.ansiYellow": "#e8cf72",
        "terminal.ansiBlue": "#35a6ec",
        "terminal.ansiMagenta": "#c79bff",
        "terminal.ansiCyan": "#5fd7e0",
        "terminal.ansiWhite": ink,
        "terminal.ansiBrightBlack": p["muted"],
        "terminal.ansiBrightRed": "#ff9a9a",
        "terminal.ansiBrightGreen": "#8dff9c",
        "terminal.ansiBrightYellow": "#ffe08a",
        "terminal.ansiBrightBlue": "#8fdcff",
        "terminal.ansiBrightMagenta": "#dcc2ff",
        "terminal.ansiBrightCyan": "#a0f0f5",
        "terminal.ansiBrightWhite": "#ffffff",

        "statusBar.background": ch,
        "statusBar.foreground": p["prop"],
        "statusBar.border": CLEAR,
        "statusBar.focusBorder": CLEAR,
        "statusBar.debuggingBackground": i,
        "statusBar.debuggingForeground": ch,
        "statusBar.noFolderBackground": ch,
        "statusBarItem.remoteBackground": i,
        "statusBarItem.remoteForeground": ch,
        "statusBarItem.hoverBackground": p["raised"],

        "input.background": bg,
        "input.foreground": ink,
        "input.border": p["guide"],
        "input.placeholderForeground": p["muted"],
        "inputOption.activeBorder": i,
        "inputOption.activeBackground": i + "30",
        "dropdown.background": bg,
        "dropdown.border": p["guide"],
        "dropdown.foreground": ink,
        "checkbox.background": bg,
        "checkbox.border": p["guide"],
        "button.background": i,
        "button.foreground": ch,
        "button.hoverBackground": p["fn"],
        "button.border": CLEAR,
        "button.secondaryBackground": p["raised"],
        "button.secondaryForeground": ink,
        "badge.background": i,
        "badge.foreground": ch,
        "progressBar.background": i,
        "quickInput.background": ch,
        "quickInputList.focusBackground": i,
        "quickInputList.focusForeground": ch,
        "quickInputList.focusIconForeground": ch,
        "pickerGroup.foreground": p["type"],
        "pickerGroup.border": p["guide"],
        "keybindingLabel.foreground": ink,
        "keybindingLabel.background": p["raised"],
        "keybindingLabel.border": p["guide"],
        "keybindingLabel.bottomBorder": p["guide"],
        "notifications.background": ch,
        "notifications.border": p["guide"],
        "notificationCenterHeader.background": ch,
        "notificationToast.border": p["guide"],
        "gitDecoration.addedResourceForeground": "#7fd98c",
        "gitDecoration.modifiedResourceForeground": p["type"],
        "gitDecoration.deletedResourceForeground": p["err"],
        "gitDecoration.untrackedResourceForeground": "#7fd98c",
        "gitDecoration.ignoredResourceForeground": p["muted"],
        "gitDecoration.conflictingResourceForeground": p["warn"],
        "diffEditor.insertedTextBackground": "#4cdc6222",
        "diffEditor.removedTextBackground": "#ff6b6b22",
        "welcomePage.tileBackground": ch,
    }


def tokens(p):
    def t(scope, fg, style=""):
        return {"scope": scope, "settings": {"foreground": fg, "fontStyle": style}}

    return [
        t(["comment", "punctuation.definition.comment", "string.comment"], p["comment"], "italic"),
        t(["keyword", "storage", "storage.type", "storage.modifier", "keyword.control"], p["kw"]),
        t(["keyword.operator", "punctuation", "meta.brace", "punctuation.section",
           "punctuation.separator", "punctuation.terminator", "punctuation.accessor"], p["punct"]),
        t(["keyword.operator.new", "keyword.operator.expression", "keyword.operator.logical.python",
           "keyword.operator.wordlike"], p["kw"]),
        t(["entity.name.function", "meta.function-call", "variable.function",
           "support.function.any-method"], p["fn"]),
        t(["support.function", "support.function.builtin"], p["fn"], "italic"),
        t(["entity.name.type", "entity.name.class", "support.type", "support.class",
           "entity.other.inherited-class", "storage.type.primitive", "storage.type.built-in",
           "entity.name.type.interface"], p["type"]),
        t(["string", "string.quoted", "string.template", "punctuation.definition.string"], p["string"]),
        t(["constant.character.escape", "string.regexp", "punctuation.definition.template-expression",
           "punctuation.section.embedded", "constant.other.placeholder"], p["id"]),
        t(["constant.numeric", "constant.language", "constant.character", "support.constant",
           "variable.other.constant", "variable.other.enummember"], p["num"]),
        t(["variable", "variable.other", "variable.other.readwrite", "meta.definition.variable"], p["ink"]),
        t(["variable.parameter", "meta.parameter", "variable.parameter.function"], p["param"], "italic"),
        t(["variable.other.property", "variable.other.object.property", "support.variable.property",
           "meta.object-literal.key", "entity.name.variable.field"], p["prop"]),
        t(["variable.language.this", "variable.language.self", "variable.language.super",
           "variable.parameter.function.language.special.self"], p["self"], "italic"),
        t(["entity.name.namespace", "entity.name.module", "entity.name.package"], p["prop"], "italic"),
        t(["meta.decorator", "entity.name.function.decorator", "punctuation.decorator",
           "storage.type.annotation"], p["id"], "italic"),
        t(["entity.name.tag", "meta.tag.sgml"], p["kw"]),
        t(["entity.other.attribute-name"], p["type"], "italic"),
        t(["support.type.property-name.json", "support.type.property-name"], p["type"]),
        t(["invalid", "invalid.illegal"], p["err"], "underline"),
        t(["invalid.deprecated"], p["warn"], "strikethrough"),
        t(["markup.heading", "entity.name.section"], p["id"], "bold"),
        t(["markup.bold"], p["fn"], "bold"),
        t(["markup.italic"], p["prop"], "italic"),
        t(["markup.inline.raw", "markup.fenced_code", "markup.raw"], p["string"]),
        t(["markup.underline.link", "string.other.link"], p["type"], "underline"),
        t(["markup.quote"], p["comment"], "italic"),
        t(["markup.list punctuation.definition.list"], p["id"]),
        t(["markup.inserted"], "#7fd98c"),
        t(["markup.deleted"], p["err"]),
        t(["markup.changed"], p["type"]),
    ]


def semantic(p):
    return {
        "variable": p["ink"],
        "variable.readonly": p["ink"],  # TS marks every const readonly; numbers colour here made half the code orange
        "variable.defaultLibrary": {"foreground": p["self"], "italic": True},
        "parameter": {"foreground": p["param"], "italic": True},
        "property": p["prop"],
        "property.readonly": p["prop"],
        "function": p["fn"],
        "method": p["fn"],
        "function.declaration": {"foreground": p["fn"], "bold": True},
        "method.declaration": {"foreground": p["fn"], "bold": True},
        "function.defaultLibrary": {"foreground": p["fn"], "italic": True},
        "method.defaultLibrary": {"foreground": p["fn"], "italic": True},
        "class": p["type"],
        "class.declaration": {"foreground": p["type"], "bold": True},
        "class.defaultLibrary": {"foreground": p["type"], "italic": True},
        "interface": {"foreground": p["type"], "italic": True},
        "type": p["type"],
        "typeParameter": {"foreground": p["type"], "italic": True},
        "enum": p["type"],
        "enumMember": p["num"],
        "namespace": {"foreground": p["prop"], "italic": True},
        "selfParameter": {"foreground": p["self"], "italic": True},
        "decorator": {"foreground": p["id"], "italic": True},
        "*.mutable": {"underline": True},
        "*.deprecated": {"strikethrough": True},
    }


def theme(p):
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": p["name"],
        "type": "dark",
        "semanticHighlighting": True,
        "colors": ui(p),
        "tokenColors": tokens(p),
        "semanticTokenColors": semantic(p),
    }


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def write_manifest():
    path = ROOT / "package.json"
    pkg = json.loads(path.read_text())
    prime = [t for t in pkg["contributes"]["themes"] if t["label"].startswith("Prime")]
    pkg["contributes"]["themes"] = prime + [
        {"label": p["label"], "uiTheme": "vs-dark", "path": f"./themes/{p['name']}-color-theme.json"}
        for p in THEMES
    ]
    props = pkg["contributes"]["configuration"]["properties"]
    for k in [k for k in props if k != "compThemes.effects"]:
        del props[k]
    for p in THEMES:
        props[f"compThemes.{str(p['name']).split('_')[1]}"] = {
            "type": "object",
            "default": p["fx"],
            "markdownDescription": (
                f"Settings for **{p['name']}**: {p['about']}. List only the keys you want to change. "
                "`glow`: halo size in px (0 = off). `glowStrength`: halo opacity in %. "
                "`scanlines`, `vignette`, `flare`, `grid`: 0 to 1. `flicker`: true/false. `ligatures`: true/false."
            ),
        }
    path.write_text(json.dumps(pkg, indent=2) + "\n")


if __name__ == "__main__":
    low = []
    for p in THEMES:
        (ROOT / "themes" / f"{p['name']}-color-theme.json").write_text(json.dumps(theme(p), indent=2) + "\n")
        roles = ("ink", "kw", "fn", "prop", "type", "string", "num", "punct", "param", "self", "id")
        checks = [(k, p[k], p["bg"], 4.5) for k in roles]
        checks += [("comment", p["comment"], p["bg"], 4.5), ("muted", p["muted"], p["chrome"], 3.0),
                   ("ui text", p["prop"], p["chrome"], 4.5), ("inverse", p["chrome"], p["id"], 4.5)]
        print(p["name"])
        for k, f, b, need in checks:
            r = contrast(f, b)
            if r < need:
                low.append(f"{p['name']} {k}")
            print(f"  {k:8} {f} on {b}: {r:4.1f}:1 {'ok' if r >= need else 'LOW'}")
    meta = {p["name"]: {"key": str(p["name"]).split("_")[1], "id": p["id"], "cursor": p["fn"], "light": p["light"]}
            for p in THEMES}
    (ROOT / "theme-meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    write_manifest()
    assert not low, f"below WCAG minimum: {low}"
