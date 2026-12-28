# -*- mode: python ; coding: utf-8 -*-
# Gera dist\EDMS-Cover-Tools.exe (arquivo unico, sem console).
#   python -m PyInstaller EDMS-Cover-Tools.spec --noconfirm

a = Analysis(
    ['tools/edms_cover_tools_gui.py'],
    pathex=['tools'],
    binaries=[],
    datas=[
        ('tools/app.ico', '.'), ('tools/font_sms.bin', '.'),
        # copia da firmware para instalar sem internet (ver tools/edms_firmware.py)
        ('Firmware/MSOS.mso', 'firmware'),
        ('Firmware/SAVE/save-states.dat', 'firmware/SAVE'), ('Firmware/SAVE/cheats-jogos.dat', 'firmware/SAVE'),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['capstone', 'numpy'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='EDMS-Cover-Tools',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    icon=['tools/app.ico'],
)
