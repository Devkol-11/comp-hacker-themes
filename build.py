"""Single source for the comp machines.

Run: python build.py
Writes themes/<name>-color-theme.json, worlds/*.svg (background artwork), theme-meta.json (read by
fx.js / extension.js) and the theme list + settings in package.json, then checks every colour
pair for readable contrast.

The angle: every theme is a machine you have broken into. The editor is that machine's screen.
  1. A world lives behind the code: CRT glass, a night sky, a sonar scope, an intrusion feed.
     It is drawn on a layer below every panel, so it can never cover a letter.
  2. A period typeface per machine (VT220 terminal, pixel readout, IBM PC, intrusion console).
  3. Ink, not syntax colours: one hue family per machine; roles differ by tint and brightness.
     No italic or bold (the pixel fonts have none): underline = mutable / links,
     strikethrough = deprecated.
  4. The chrome is a session on that machine: a prompt, a live uptime / keystroke readout,
     a power-on flicker when the theme starts.
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).parent

THEMES = [
    dict(
        name="comp_green", label="comp_green", machine="phosphor", world="phosphor",
        about="PHOSPHOR: a 1983 DEC terminal in a dark room. Curved slate CRT glass with phosphor grain, a rolling refresh band, light on the line you are editing",
        chrome="#1f252d", bg="#262d36", raised="#323b47", line="#2e3743", guide="#36443f",
        id="#4cdc62",
        kw="#5dff7a", fn="#8dff9e", fnd="#c6ffce", ink="#7ee48c", prop="#9fe8aa",
        type="#4fe8b8", string="#c6f25e", num="#ddff7a",
        punct="#5aae6c", param="#8ff5a3", self="#5dff7a",
        comment="#79b083", muted="#6f9c79",
        find="#6c9ce4", err="#ff7b7b", warn="#e5c76b",
        fx=dict(fontFamily="'VT323', monospace", uiFontFamily="'VT323', monospace",
                fontSize=22, lineHeight=1.3, letterSpacing=0, ligatures=False, uiFontSize=17,
                world=1, motion=True, glow=1, bleed=0, scanlines=0.12, vignette=0.4, boot=True, hud=True),
    ),
    dict(
        name="comp_blue", label="comp_blue", machine="nightwatch", world="nightsky",
        about="NIGHTWATCH: an observatory uplink at 3am. Drifting stars, twinkling stars, a faint Milky Way, a rare shooting star",
        chrome="#030716", bg="#050b1e", raised="#0e1c38", line="#0b1730", guide="#13254a",
        id="#5aa9ff",
        kw="#5aa9ff", fn="#e4efff", fnd="#ffffff", ink="#a9c4ec", prop="#8fb2e0",
        type="#7fd6ff", string="#bdb3ff", num="#ffe3a0",
        punct="#6a88b8", param="#c9dcfb", self="#5aa9ff",
        comment="#6f88b4", muted="#6680aa",
        find="#5aa9ff", err="#ff7b8f", warn="#ffe3a0",
        fx=dict(fontFamily="'Departure Mono', monospace", uiFontFamily="'Departure Mono', monospace",
                fontSize=15, lineHeight=1.65, letterSpacing=0, ligatures=False,
                world=1, motion=True, glow=0.6, bleed=0, scanlines=0, vignette=0.35, boot=True, hud=True),
    ),
    dict(
        name="comp_amber", label="comp_amber", machine="sonar", world="sonar",
        about="SONAR: a submarine contact console. Range rings, a slow sweep arm, contacts that ping",
        chrome="#0a0703", bg="#110c06", raised="#22190c", line="#1b1409", guide="#2e2413",
        id="#ffb000",
        kw="#ffb000", fn="#ffe0a0", fnd="#fff3d6", ink="#ecbe68", prop="#d9b47c",
        type="#ff9a45", string="#f3dca6", num="#ff8050",
        punct="#ae8640", param="#f6d090", self="#ffb000",
        comment="#a8874c", muted="#9c7f4c",
        find="#ffb000", err="#ff6f61", warn="#ffe0a0",
        fx=dict(fontFamily="'PxPlus IBM VGA 9x16', monospace", uiFontFamily="'PxPlus IBM VGA 9x16', monospace",
                fontSize=16, lineHeight=1.5, letterSpacing=0, ligatures=False,
                world=1, motion=True, glow=0.6, bleed=0, scanlines=0.12, vignette=0.45, boot=True, hud=True),
    ),
    dict(
        name="comp_red", label="comp_red", machine="breach", world="breach",
        about="BREACH: a live intrusion. Hex dump rain, an alert glow breathing at the edges, a glitching title bar",
        chrome="#080304", bg="#0e0608", raised="#22101a", line="#1a0b10", guide="#2e141b",
        id="#ff2f55",
        kw="#ff4566", fn="#ffd5dc", fnd="#fff0f2", ink="#f2909f", prop="#dc9eaa",
        type="#ff7d92", string="#ffb8a2", num="#ff9460",
        punct="#c85d70", param="#f8bdc8", self="#ff4566",
        comment="#a8707c", muted="#9c6672",
        find="#ff2f55", err="#ff2f55", warn="#ff9460",
        fx=dict(fontFamily="'Share Tech Mono', monospace", uiFontFamily="'Share Tech Mono', monospace",
                fontSize=16, lineHeight=1.6, letterSpacing=0.2, ligatures=False,
                world=1, motion=True, glow=0.6, bleed=0, scanlines=0.06, vignette=0.45, boot=True, hud=True),
    ),
    dict(
        name="comp_violet", label="comp_violet", machine="nightcity", world="neonrain",
        about="NEON RAIN: a city at night through a rain-streaked window. Out-of-focus neon drifting, two layers of rain",
        chrome="#0a0512", bg="#100819", raised="#22123a", line="#1b0e2c", guide="#2e1a48",
        id="#ff4fd8",
        kw="#ff5ad9", fn="#f4c8ff", fnd="#fff0ff", ink="#d4aaff", prop="#c39cf0",
        type="#7fe8ff", string="#ffb3dc", num="#ffd37a",
        punct="#a06ac8", param="#e9c6ff", self="#ff5ad9",
        comment="#9c7cbc", muted="#8f70b0",
        find="#7fe8ff", err="#ff6b8b", warn="#ffd37a",
        fx=dict(fontFamily="'Kode Mono', monospace", uiFontFamily="'Kode Mono', monospace",
                fontSize=15, lineHeight=1.6, letterSpacing=0, ligatures=False,
                world=1, motion=True, glow=0.6, bleed=0, scanlines=0, vignette=0.4, boot=True, hud=True),
    ),
    dict(
        name="comp_teal", label="comp_teal", machine="recon", world="topo",
        about="RECON: a drone reconnaissance map. Topographic contours panning underneath, a coordinate grid, breathing waypoints",
        chrome="#020a09", bg="#04100e", raised="#0b2420", line="#081c18", guide="#123430",
        id="#2de2c0",
        kw="#2de2c0", fn="#b4fff0", fnd="#eafffb", ink="#8fd8c6", prop="#7fc6b6",
        type="#6fd4ff", string="#c4f5a6", num="#ffcf6b",
        punct="#4f9e8e", param="#c2f2e6", self="#2de2c0",
        comment="#6fa898", muted="#64988a",
        find="#ffcf6b", err="#ff7b7b", warn="#ffcf6b",
        fx=dict(fontFamily="'Martian Mono', monospace", uiFontFamily="'Martian Mono', monospace",
                fontSize=13.5, lineHeight=1.75, letterSpacing=0, ligatures=False,
                world=1, motion=True, glow=0.6, bleed=0, scanlines=0, vignette=0.4, boot=True, hud=True),
    ),
]


def stars_svg(w, h, count, seed, rmin, rmax, glow):
    """A tile of random stars. Glow stars get a soft halo (a radial gradient, not a filter)."""
    rnd = random.Random(seed)
    tints = ["#ffffff", "#dfe9ff", "#c9dcff", "#fff4dc"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">']
    if glow:
        out.append('<defs><radialGradient id="h"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".55"/>'
                   '<stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></radialGradient></defs>')
    for _ in range(count):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        r = rnd.uniform(rmin, rmax)
        if glow:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 5:.1f}" fill="url(#h)"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{rnd.choice(tints)}" '
                   f'opacity="{rnd.uniform(0.35, 1):.2f}"/>')
    out.append("</svg>")
    return "".join(out)


def hexrain_svg(w, h, seed):
    """Columns of hex bytes for the BREACH feed; each column has a brighter head."""
    rnd = random.Random(seed)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           'font-family="Share Tech Mono, Consolas, monospace" font-size="11">']
    for x in range(10, w, 46):
        head = rnd.randrange(0, h, 22)
        for y in range(16, h, 22):
            d = (head - y) % h
            op = 0.9 if d < 22 else max(0.08, 0.6 - d / h)
            out.append(f'<text x="{x}" y="{y}" fill="#b8173a" opacity="{op:.2f}">{rnd.randrange(256):02X}</text>')
    out.append("</svg>")
    return "".join(out)


def grain_svg(w, h, seed):
    """Static phosphor grain: fractal noise, desaturated, as a still texture (never animated)."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
            f'<filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{seed}" stitchTiles="stitch"/>'
            '<feColorMatrix type="saturate" values="0"/></filter>'
            f'<rect width="{w}" height="{h}" filter="url(#g)" opacity=".55"/></svg>')


def bokeh_svg(w, h, count, seed):
    """Out-of-focus city lights: soft discs in neon pink, cyan, violet and sodium amber."""
    rnd = random.Random(seed)
    cols = ["#ff4fd8", "#7fe8ff", "#a77bff", "#ffb35a", "#ff6b9a"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>']
    for i, c in enumerate(cols):
        out.append(f'<radialGradient id="b{i}"><stop offset="0" stop-color="{c}" stop-opacity=".9"/>'
                   f'<stop offset=".55" stop-color="{c}" stop-opacity=".45"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    out.append("</defs>")
    for _ in range(count):
        # Lights cluster low, like a street seen through the glass.
        x, y = rnd.uniform(0, w), h * (0.35 + 0.65 * rnd.random() ** 0.6)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(14, 60):.0f}" fill="url(#b{rnd.randrange(len(cols))})" '
                   f'opacity="{rnd.uniform(0.25, 0.8):.2f}"/>')
    out.append("</svg>")
    return "".join(out)


def rain_svg(w, h, count, seed, lmin, lmax, width, op):
    """Slanted rain streaks; the tile repeats vertically so the layer can fall forever."""
    rnd = random.Random(seed)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" stroke-linecap="round">']
    for _ in range(count):
        x, y, l = rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(lmin, lmax)
        out.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - l * 0.18:.0f}" y2="{y + l:.0f}" stroke="#cfe6ff" '
                   f'stroke-width="{width}" opacity="{rnd.uniform(op * 0.4, op):.2f}"/>')
    out.append("</svg>")
    return "".join(out)


def topo_svg(w, h, seed):
    """Contour lines around a few hills: nested closed curves with a wavy radius."""
    import math
    rnd = random.Random(seed)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" fill="none" stroke="#2de2c0">']
    for _ in range(7):
        cx, cy, base = rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(140, 320)
        waves = [(rnd.randint(2, 6), rnd.uniform(0, 6.28), rnd.uniform(0.04, 0.14)) for _ in range(3)]
        for k in range(1, 11):
            r0 = base * k / 10
            pts = []
            for i in range(73):
                a = i / 72 * 2 * math.pi
                r = r0 * (1 + sum(amp * math.sin(f * a + ph + k * 0.25) for f, ph, amp in waves))
                pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
            width = 1.4 if k % 5 == 0 else 0.7  # every fifth line is an index contour
            out.append(f'<polyline points="{" ".join(pts)}" stroke-width="{width}" opacity="{0.9 if k % 5 == 0 else 0.55}"/>')
    out.append("</svg>")
    return "".join(out)


def write_worlds():
    d = ROOT / "worlds"
    d.mkdir(exist_ok=True)
    (d / "stars-far.svg").write_text(stars_svg(900, 700, 220, 7, 0.35, 0.9, False))
    (d / "stars-near.svg").write_text(stars_svg(1400, 1000, 46, 11, 0.8, 1.6, True))
    (d / "hexrain.svg").write_text(hexrain_svg(644, 990, 23))
    (d / "grain.svg").write_text(grain_svg(240, 240, 5))
    (d / "bokeh.svg").write_text(bokeh_svg(1600, 900, 70, 31))
    (d / "rain-near.svg").write_text(rain_svg(500, 700, 70, 41, 40, 90, 1.2, 0.55))
    (d / "rain-far.svg").write_text(rain_svg(400, 600, 160, 43, 14, 34, 0.7, 0.35))
    (d / "topo.svg").write_text(topo_svg(1800, 1200, 53))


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
        t(["comment", "punctuation.definition.comment", "string.comment"], p["comment"]),
        t(["keyword", "storage", "storage.type", "storage.modifier", "keyword.control"], p["kw"]),
        t(["keyword.operator", "punctuation", "meta.brace", "punctuation.section",
           "punctuation.separator", "punctuation.terminator", "punctuation.accessor"], p["punct"]),
        t(["keyword.operator.new", "keyword.operator.expression", "keyword.operator.logical.python",
           "keyword.operator.wordlike"], p["kw"]),
        t(["entity.name.function", "meta.function-call", "variable.function",
           "support.function.any-method", "support.function", "support.function.builtin"], p["fn"]),
        t(["entity.name.type", "entity.name.class", "support.type", "support.class",
           "entity.other.inherited-class", "storage.type.primitive", "storage.type.built-in",
           "entity.name.type.interface"], p["type"]),
        t(["string", "string.quoted", "string.template", "punctuation.definition.string"], p["string"]),
        t(["constant.character.escape", "string.regexp", "punctuation.definition.template-expression",
           "punctuation.section.embedded", "constant.other.placeholder"], p["kw"]),
        t(["constant.numeric", "constant.language", "constant.character", "support.constant",
           "variable.other.constant", "variable.other.enummember"], p["num"]),
        t(["variable", "variable.other", "variable.other.readwrite", "meta.definition.variable"], p["ink"]),
        t(["variable.parameter", "meta.parameter", "variable.parameter.function"], p["param"]),
        t(["variable.other.property", "variable.other.object.property", "support.variable.property",
           "meta.object-literal.key", "entity.name.variable.field"], p["prop"]),
        t(["variable.language.this", "variable.language.self", "variable.language.super",
           "variable.parameter.function.language.special.self"], p["self"]),
        t(["entity.name.namespace", "entity.name.module", "entity.name.package"], p["prop"]),
        t(["meta.decorator", "entity.name.function.decorator", "punctuation.decorator",
           "storage.type.annotation"], p["kw"]),
        t(["entity.name.tag", "meta.tag.sgml"], p["kw"]),
        t(["entity.other.attribute-name"], p["type"]),
        t(["support.type.property-name.json", "support.type.property-name"], p["type"]),
        t(["invalid", "invalid.illegal"], p["err"], "underline"),
        t(["invalid.deprecated"], p["warn"], "strikethrough"),
        t(["markup.heading", "entity.name.section"], p["fnd"], "underline"),
        t(["markup.bold"], p["fnd"]),
        t(["markup.italic"], p["prop"]),
        t(["markup.inline.raw", "markup.fenced_code", "markup.raw"], p["string"]),
        t(["markup.underline.link", "string.other.link"], p["type"], "underline"),
        t(["markup.quote"], p["comment"]),
        t(["markup.list punctuation.definition.list"], p["kw"]),
        t(["markup.inserted"], p["fn"]),
        t(["markup.deleted"], p["err"]),
        t(["markup.changed"], p["type"]),
    ]


def semantic(p):
    # Declarations get the brightest tint of the ink: they are the "headlines" of the code.
    return {
        "variable": p["ink"],
        "variable.readonly": p["ink"],
        "variable.defaultLibrary": p["self"],
        "parameter": p["param"],
        "property": p["prop"],
        "function": p["fn"],
        "method": p["fn"],
        "function.declaration": p["fnd"],
        "method.declaration": p["fnd"],
        "class": p["type"],
        "class.declaration": p["fnd"],
        "interface": p["type"],
        "type": p["type"],
        "typeParameter": p["type"],
        "enum": p["type"],
        "enumMember": p["num"],
        "namespace": p["prop"],
        "selfParameter": p["self"],
        "decorator": p["kw"],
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
                "`world`: background strength 0 to 1 (0 = plain). `motion`: animate the world. `glow`: strength of the light on the line you are editing, 0 to 1. "
                "`uiFontSize`: interface text size in px (0 = VS Code's own). `bleed`: px of same-colour spread that thickens thin pixel strokes (0 = off). `scanlines`, `vignette`: 0 to 1. `boot`: power-on flicker. `hud`: live session readout in the status bar."
            ),
        }
    path.write_text(json.dumps(pkg, indent=2) + "\n")


if __name__ == "__main__":
    low = []
    for p in THEMES:
        (ROOT / "themes" / f"{p['name']}-color-theme.json").write_text(json.dumps(theme(p), indent=2) + "\n")
        roles = ("ink", "kw", "fn", "fnd", "prop", "type", "string", "num", "punct", "param", "self", "id")
        checks = [(k, p[k], p["bg"], 4.5) for k in roles]
        checks += [("comment", p["comment"], p["bg"], 4.5), ("muted", p["muted"], p["chrome"], 3.0),
                   ("ui text", p["prop"], p["chrome"], 4.5), ("inverse", p["chrome"], p["id"], 4.5)]
        print(p["name"])
        for k, f, b, need in checks:
            r = contrast(f, b)
            if r < need:
                low.append(f"{p['name']} {k}")
            print(f"  {k:8} {f} on {b}: {r:4.1f}:1 {'ok' if r >= need else 'LOW'}")
    meta = {p["name"]: {"key": str(p["name"]).split("_")[1], "machine": p["machine"], "world": p["world"],
                        "id": p["id"], "ink": p["ink"], "cursor": p["fn"], "bg": p["bg"], "chrome": p["chrome"]}
            for p in THEMES}
    write_worlds()
    (ROOT / "theme-meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    write_manifest()
    assert not low, f"below WCAG minimum: {low}"
