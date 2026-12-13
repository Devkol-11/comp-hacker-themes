#!/usr/bin/env sh
# Installs the free fonts the comp machines use, for the current user (macOS or Linux).
# Run: sh install-fonts.sh
set -eu

case "$(uname -s)" in
	Darwin) DEST="$HOME/Library/Fonts" ;;
	*) DEST="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/comp" ;;
esac
mkdir -p "$DEST"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
get() { curl -fsSL "$1" -o "$TMP/$2"; }

# comp_green: Glass TTY VT220 (public domain)
get https://raw.githubusercontent.com/svofski/glasstty/master/Glass_TTY_VT220.ttf Glass_TTY_VT220.ttf
cp "$TMP/Glass_TTY_VT220.ttf" "$DEST/"

# comp_blue: Departure Mono (SIL OFL 1.1)
get https://github.com/rektdeckard/departure-mono/releases/download/v1.500/DepartureMono-1.500.zip departure.zip
unzip -qo "$TMP/departure.zip" -d "$TMP/departure"
find "$TMP/departure" -name 'DepartureMono-Regular.otf' -exec cp {} "$DEST/" \;

# comp_amber: PxPlus IBM VGA 9x16 from the Ultimate Oldschool PC Font Pack by VileR (CC BY-SA 4.0)
get https://int10h.org/oldschool-pc-fonts/download/oldschool_pc_font_pack_v2.2_win.zip oldschool.zip
unzip -qo "$TMP/oldschool.zip" -d "$TMP/oldschool"
find "$TMP/oldschool" -name 'PxPlus_IBM_VGA_9x16.ttf' -exec cp {} "$DEST/" \;

# comp_red: Share Tech Mono (SIL OFL 1.1)
get https://raw.githubusercontent.com/google/fonts/main/ofl/sharetechmono/ShareTechMono-Regular.ttf ShareTechMono-Regular.ttf
cp "$TMP/ShareTechMono-Regular.ttf" "$DEST/"

command -v fc-cache >/dev/null 2>&1 && fc-cache -f "$DEST" >/dev/null
echo "Fonts installed to $DEST. Restart your editor so it sees them."
