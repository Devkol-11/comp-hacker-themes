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
	# Re-runs: an identical copy is already there, or the editor holds the file open. Keep it either way.
	if ((Test-Path $dest) -and (Get-FileHash $dest).Hash -eq (Get-FileHash $file).Hash) { "already installed $name"; return }
	try { Copy-Item $file $dest -Force -ErrorAction Stop } catch { "skipped $name (in use; close your editor and run again to update it)"; return }
	New-ItemProperty -Path $reg -Name "$name (TrueType)" -Value $dest -PropertyType String -Force | Out-Null
	"installed $name"
}
function Get-File($url, $name) {
	$out = Join-Path $tmp $name
	Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $out
	$out
}

$gf = 'https://raw.githubusercontent.com/google/fonts/main/ofl'

# comp_green: VT323 (SIL OFL 1.1)
Install-Font 'VT323' (Get-File "$gf/vt323/VT323-Regular.ttf" 'VT323-Regular.ttf')

# comp_blue: B612 Mono, designed for Airbus cockpit displays (SIL OFL 1.1)
Install-Font 'B612 Mono' (Get-File "$gf/b612mono/B612Mono-Regular.ttf" 'B612Mono-Regular.ttf')
Install-Font 'B612 Mono Bold' (Get-File "$gf/b612mono/B612Mono-Bold.ttf" 'B612Mono-Bold.ttf')

# comp_amber: PxPlus IBM VGA 9x16 from the Ultimate Oldschool PC Font Pack by VileR (CC BY-SA 4.0)
$zip = Get-File 'https://int10h.org/oldschool-pc-fonts/download/oldschool_pc_font_pack_v2.2_win.zip' 'oldschool.zip'
Expand-Archive -Force $zip "$tmp\oldschool"
Install-Font 'PxPlus IBM VGA 9x16' (Get-ChildItem -Recurse "$tmp\oldschool" -Filter 'PxPlus_IBM_VGA_9x16.ttf' | Select-Object -First 1).FullName

# comp_red: Share Tech Mono (SIL OFL 1.1)
Install-Font 'Share Tech Mono' (Get-File "$gf/sharetechmono/ShareTechMono-Regular.ttf" 'ShareTechMono-Regular.ttf')

# comp_violet: Kode Mono (SIL OFL 1.1)
Install-Font 'Kode Mono' (Get-File "$gf/kodemono/KodeMono%5BROND,wdth,wght%5D.ttf" 'KodeMono.ttf')

# comp_teal: Martian Mono (SIL OFL 1.1)
Install-Font 'Martian Mono' (Get-File "$gf/martianmono/MartianMono%5Bwdth,wght%5D.ttf" 'MartianMono.ttf')

Remove-Item -Recurse -Force $tmp
'Done. Restart VS Code so it sees the new fonts.'
