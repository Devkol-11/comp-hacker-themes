# Downloads the free fonts the comp themes use and installs them for the current Windows user (no admin needed).
# Run: powershell -ExecutionPolicy Bypass -File install-fonts.ps1
$ErrorActionPreference = 'Stop'
$gf = 'https://raw.githubusercontent.com/google/fonts/main'
$fonts = [ordered]@{
	'Glass TTY VT220'              = 'https://raw.githubusercontent.com/svofski/glasstty/master/Glass_TTY_VT220.ttf'
	'IBM Plex Mono'                = "$gf/ofl/ibmplexmono/IBMPlexMono-Regular.ttf"
	'IBM Plex Mono Italic'         = "$gf/ofl/ibmplexmono/IBMPlexMono-Italic.ttf"
	'IBM Plex Mono Bold'           = "$gf/ofl/ibmplexmono/IBMPlexMono-Bold.ttf"
	'IBM Plex Mono Bold Italic'    = "$gf/ofl/ibmplexmono/IBMPlexMono-BoldItalic.ttf"
	'JetBrains Mono'               = "$gf/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf"
	'JetBrains Mono Italic'        = "$gf/ofl/jetbrainsmono/JetBrainsMono-Italic%5Bwght%5D.ttf"
	'Space Mono'                   = "$gf/ofl/spacemono/SpaceMono-Regular.ttf"
	'Space Mono Italic'            = "$gf/ofl/spacemono/SpaceMono-Italic.ttf"
	'Space Mono Bold'              = "$gf/ofl/spacemono/SpaceMono-Bold.ttf"
	'Space Mono Bold Italic'       = "$gf/ofl/spacemono/SpaceMono-BoldItalic.ttf"
	'Ubuntu Mono'                  = "$gf/ufl/ubuntumono/UbuntuMono-Regular.ttf"
	'Ubuntu Mono Italic'           = "$gf/ufl/ubuntumono/UbuntuMono-Italic.ttf"
	'Ubuntu Mono Bold'             = "$gf/ufl/ubuntumono/UbuntuMono-Bold.ttf"
	'Ubuntu Mono Bold Italic'      = "$gf/ufl/ubuntumono/UbuntuMono-BoldItalic.ttf"
}
$dir = "$env:LOCALAPPDATA\Microsoft\Windows\Fonts"
New-Item -ItemType Directory -Force $dir | Out-Null
$reg = 'HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts'
foreach ($name in $fonts.Keys) {
	$file = Join-Path $dir (($name -replace ' ', '') + '.ttf')
	Invoke-WebRequest -UseBasicParsing -Uri $fonts[$name] -OutFile $file
	New-ItemProperty -Path $reg -Name "$name (TrueType)" -Value $file -PropertyType String -Force | Out-Null
	"installed $name"
}
'Done. Restart VS Code so it sees the new fonts.'
