# Gera o executavel da EDMS Cover Tools em dist\EDMS-Cover-Tools.exe
#   powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
python -m pip install --quiet --upgrade -r requirements.txt
python -m PyInstaller EDMS-Cover-Tools.spec --noconfirm --clean
Write-Host "Pronto: dist\EDMS-Cover-Tools.exe"
