# Installs the free fonts the comp machines use, for the current Windows user (no admin needed).
# Run: powershell -ExecutionPolicy Bypass -File install-fonts.ps1
$ErrorActionPreference = 'Stop'
$tmp = Join-Path $env:TEMP "comp-fonts-$(Get-Random)"
New-Item -ItemType Directory -Force $tmp | Out-Null
$dir = "$env:LOCALAPPDATA\Microsoft\Windows\Fonts"
New-Item -ItemType Directory -Force $dir | Out-Null
$reg = 'HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts'

function Install-Font($name, $file) {
	$dest = Join-Path $dir (Split-Path $file -Leaf)
	Copy-Item $file $dest -Force
	New-ItemProperty -Path $reg -Name "$name (TrueType)" -Value $dest -PropertyType String -Force | Out-Null
	"installed $name"
}
function Get-File($url, $name) {
	$out = Join-Path $tmp $name
	Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $out
	$out
}

# comp_green: Glass TTY VT220 (public domain)
Install-Font 'Glass TTY VT220' (Get-File 'https://raw.githubusercontent.com/svofski/glasstty/master/Glass_TTY_VT220.ttf' 'Glass_TTY_VT220.ttf')

# comp_blue: Departure Mono (SIL OFL 1.1)
$zip = Get-File 'https://github.com/rektdeckard/departure-mono/releases/download/v1.500/DepartureMono-1.500.zip' 'departure.zip'
Expand-Archive -Force $zip "$tmp\departure"
Install-Font 'Departure Mono' (Get-ChildItem -Recurse "$tmp\departure" -Filter 'DepartureMono-Regular.otf' | Select-Object -First 1).FullName

# comp_amber: PxPlus IBM VGA 9x16 from the Ultimate Oldschool PC Font Pack by VileR (CC BY-SA 4.0)
$zip = Get-File 'https://int10h.org/oldschool-pc-fonts/download/oldschool_pc_font_pack_v2.2_win.zip' 'oldschool.zip'
Expand-Archive -Force $zip "$tmp\oldschool"
Install-Font 'PxPlus IBM VGA 9x16' (Get-ChildItem -Recurse "$tmp\oldschool" -Filter 'PxPlus_IBM_VGA_9x16.ttf' | Select-Object -First 1).FullName

# comp_red: Share Tech Mono (SIL OFL 1.1)
Install-Font 'Share Tech Mono' (Get-File 'https://raw.githubusercontent.com/google/fonts/main/ofl/sharetechmono/ShareTechMono-Regular.ttf' 'ShareTechMono-Regular.ttf')

Remove-Item -Recurse -Force $tmp
'Done. Restart VS Code so it sees the new fonts.'
