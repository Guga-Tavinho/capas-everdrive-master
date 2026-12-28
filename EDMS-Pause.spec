# -*- mode: python ; coding: utf-8 -*-
# Gera dist\EDMS-Pause.exe (arquivo unico, sem console).
#   python -m PyInstaller EDMS-Pause.spec --noconfirm

a = Analysis(
    ['tools/edms_pause_checker.py'],
    pathex=['tools'],
    datas=[('tools/app.ico', '.')],
    excludes=['PIL', 'numpy', 'capstone'],
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='EDMS-Pause',
    debug=False,
    strip=False,
    upx=False,
    console=False,
    icon=['tools/app.ico'],
)
