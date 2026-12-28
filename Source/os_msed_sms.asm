;--------------------------------------------------------
; File Created by SDCC : free open source ANSI-C Compiler
; Version 3.3.0 #8604 (May 11 2013) (MINGW64)
; This file was generated Mon Dec 28 01:15:47 2026
;--------------------------------------------------------
	.module os_msed
	.optsdcc -mz80
	
;--------------------------------------------------------
; Public variables in this module
;--------------------------------------------------------
	.globl __osLoadSram
	.globl __osSaveSram
	.globl _osSetRomCfg
	.globl _osBusca
	.globl _osPauseVelho
	.globl _g_set_vdp_reg
	.globl _osRomMenu
	.globl _bi_cheats
	.globl _bi_ficha_perfil
	.globl _bi_ficha_busca
	.globl _bi_ficha_setor
	.globl _bi_est_remendo
	.globl _bi_menu_grava
	.globl _bi_pause_scan
	.globl _bi_pause_sector
	.globl _bi_install_os
	.globl _bi_set_ram_bank
	.globl _bi_set_rom_bank
	.globl _str_copy
	.globl _str_extension_list
	.globl _str_extension
	.globl _str_cmp_len
	.globl _diskInit
	.globl _bi_is_gg_cart
	.globl _bi_usb_wr_byte
	.globl _bi_usb_rd_byte
	.globl _bi_usb_rd_busy
	.globl _bi_usb_to_rom
	.globl _bi_start_game
	.globl _bi_flash_erase
	.globl _bi_init
	.globl _guiDrawMenu
	.globl _guiPrintError
	.globl _gAppendChar
	.globl _gDrawStringCx
	.globl _gSetXY
	.globl _gDrawString
	.globl _gConsPrint
	.globl _gCleanScreen
	.globl _gRepaint
	.globl _gSetFont
	.globl _sysJoyWait
	.globl _gSetSGpal
	.globl _sysInit
	.globl _gSetPal
	.globl _fat_make_dir
	.globl _fat_write_file
	.globl _fat_open_file_by_name
	.globl _fat_make_sync_name
	.globl _fat_read
	.globl _fat_skip_sectors
	.globl _fat_open_file
	.globl _fat_init
	.globl _os_cfg
	.globl _rom_inf
	.globl _pause_volta
	.globl _pause_fim
	.globl _est_ficha
	.globl _est_soma
	.globl _pause_antigo
	.globl _pause_sig
	.globl _est_miracle
	.globl _pause_cdm
	.globl _pause_tipo
	.globl _pause_menu
	.globl _pause_tam
	.globl _pause_hook
	.globl _pause_ult
	.globl _pause_slot1
	.globl _pause_len
	.globl _cheat_lido
	.globl _cheat_fim
	.globl _cheat_rom
	.globl _cheat_tam
	.globl _pause_org
	.globl _pause_pos
	.globl _usb_to_rom_code
	.globl _spi_to_rom_code
	.globl _flash_erase_code
	.globl _os_ram
	.globl _ram_ptr
	.globl _bi_card_type
	.globl _joy
	.globl _cart_3e
	.globl _sobre_str
	.globl _pause_velho
	.globl _osInit
	.globl _osUsbListener
	.globl _osFileMenu
	.globl _osMallocRam
	.globl _osReleaseRam
	.globl _osMainMenu
	.globl _osCfgToggle
	.globl _osPausePass
	.globl _osPauseFind
	.globl _osCheats
	.globl _osFicha
	.globl _osOpenRom
	.globl _osExitBrowser
	.globl _osGetDate
	.globl _osGetTime
	.globl _osAbout
	.globl _osStartGame
	.globl _osSelectGame
	.globl _osSaveSram
	.globl _osLoadSram
	.globl _osCLeanGameSram
	.globl _osSaveRamMenu
	.globl _osFileToSram
	.globl _osSramToFile
	.globl _osUpdateMenu
	.globl _osUpdate
	.globl _osSelectGameUsb
	.globl _osUpdateUsb
;--------------------------------------------------------
; special function registers
;--------------------------------------------------------
;--------------------------------------------------------
; ram data
;--------------------------------------------------------
	.area _DATA
_cart_3e::
	.ds 1
_joy::
	.ds 2
_bi_card_type::
	.ds 1
_ram_ptr::
	.ds 2
_os_ram::
	.ds 4096
_flash_erase_code::
	.ds 128
_spi_to_rom_code::
	.ds 128
_usb_to_rom_code::
	.ds 128
_pause_pos::
	.ds 2
_pause_org::
	.ds 82
_cheat_tam::
	.ds 2
_cheat_rom::
	.ds 65
_cheat_fim::
	.ds 1
_cheat_lido::
	.ds 1
_pause_len::
	.ds 1
_pause_slot1::
	.ds 1
_pause_ult::
	.ds 1
_pause_hook::
	.ds 2
_pause_tam::
	.ds 1
_pause_menu::
	.ds 1
_pause_tipo::
	.ds 1
_pause_cdm::
	.ds 1
_est_miracle::
	.ds 1
_pause_sig::
	.ds 2
_pause_antigo::
	.ds 1
_est_soma::
	.ds 4
_est_ficha::
	.ds 2
_pause_fim::
	.ds 1
_pause_volta::
	.ds 2
_rom_inf::
	.ds 2
_os_cfg::
	.ds 1
;--------------------------------------------------------
; ram data
;--------------------------------------------------------
	.area _INITIALIZED
;--------------------------------------------------------
; absolute external ram data
;--------------------------------------------------------
	.area _DABS (ABS)
;--------------------------------------------------------
; global & static initialisations
;--------------------------------------------------------
	.area _HOME
	.area _GSINIT
	.area _GSFINAL
	.area _GSINIT
;--------------------------------------------------------
; Home
;--------------------------------------------------------
	.area _HOME
	.area _HOME
;--------------------------------------------------------
; code
;--------------------------------------------------------
	.area _CODE
;os_msed.c:131: u8 osInit() {
;	---------------------------------
; Function osInit
; ---------------------------------
_osInit_start::
_osInit:
	push	ix
	ld	ix,#0
	add	ix,sp
	dec	sp
;os_msed.c:134: rom_inf = (RomInfo *) 0x8000;
	ld	hl,#_rom_inf + 0
	ld	(hl), #0x00
	ld	hl,#_rom_inf + 1
	ld	(hl), #0x80
;os_msed.c:137: bi_init();
	call	_bi_init
;os_msed.c:138: sysInit();
	call	_sysInit
;os_msed.c:140: ram_ptr = OS_RAM_SIZE;
	ld	hl,#_ram_ptr + 0
	ld	(hl), #0x00
	ld	hl,#_ram_ptr + 1
	ld	(hl), #0x10
;os_msed.c:142: gSetFont((u8 *) 0x8000 - 1024);
	ld	hl,#0x7C00
	push	hl
	call	_gSetFont
	pop	af
;os_msed.c:144: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:145: gDrawStringCx("Sistema iniciando...", 12);
	ld	de,#__str_0
	ld	a,#0x0C
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;os_msed.c:146: gRepaint();
	call	_gRepaint
;os_msed.c:148: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:149: os_cfg = rom_inf->os_cfg;
	ld	de,(_rom_inf)
	ld	l, e
	ld	h, d
	ld	bc, #0x0203
	add	hl, bc
	ld	a,(hl)
;os_msed.c:150: if ((os_cfg & 0xf8) != CFG_MARCA)os_cfg = CFG_MARCA | CFG_VOLTA;
	ld	(#_os_cfg + 0),a
	and	a, #0xF8
	sub	a, #0xA0
	jr	Z,00102$
	ld	hl,#_os_cfg + 0
	ld	(hl), #0xA4
00102$:
;os_msed.c:151: if (rom_inf->crc != 0xaa55) {
	ld	l, e
	ld	h, d
	ld	bc, #0x0201
	add	hl, bc
	ld	b,(hl)
	inc	hl
	ld	h,(hl)
	ld	a,b
	sub	a, #0x55
	jr	NZ,00124$
	ld	a,h
	sub	a, #0xAA
	jr	Z,00104$
00124$:
;os_msed.c:153: rom_inf->run_cfg = 0;
	ld	hl,#0x0200
	add	hl,de
	ld	(hl),#0x00
;os_msed.c:154: rom_inf->crc = 0xaa55;
	ld	hl,(_rom_inf)
	ld	bc,#0x0201
	add	hl,bc
	ld	(hl),#0x55
	inc	hl
	ld	(hl),#0xAA
;os_msed.c:155: rom_inf->file_name[0] = 0;
	ld	hl,(_rom_inf)
	ld	(hl),#0x00
;os_msed.c:156: osCLeanGameSram();
	call	_osCLeanGameSram
;os_msed.c:158: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:159: gDrawStringCx("Settings reset to default", 10);
	ld	de,#__str_1
	ld	a,#0x0A
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;os_msed.c:160: gDrawStringCx("Press any key", 12);
	ld	de,#__str_2
	ld	a,#0x0C
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;os_msed.c:161: gRepaint();
	call	_gRepaint
;os_msed.c:162: sysJoyWait();
	call	_sysJoyWait
;os_msed.c:163: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:164: gSetXY(0, 0);
	ld	hl,#0x0000
	push	hl
	call	_gSetXY
	pop	af
00104$:
;os_msed.c:166: bi_set_rom_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
;os_msed.c:168: resp = diskInit();
	call	_diskInit
;os_msed.c:169: if (resp)return resp;
	ld	-1 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00106$
	ld	l,-1 (ix)
	jr	00109$
00106$:
;os_msed.c:171: resp = fat_init();
	call	_fat_init
;os_msed.c:172: if (resp)return resp;
	ld	-1 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00108$
	ld	l,-1 (ix)
	jr	00109$
00108$:
;os_msed.c:174: return 0;
	ld	l,#0x00
00109$:
	inc	sp
	pop	ix
	ret
_osInit_end::
_pause_velho:
	.db #0xF5	; 245
	.db #0xDB	; 219
	.db #0xDC	; 220
	.db #0xE6	; 230
	.db #0x31	; 49	'1'
	.db #0x20	; 32
	.db #0x0A	; 10
	.db #0xDB	; 219
	.db #0xDC	; 220
	.db #0x2F	; 47
	.db #0xE6	; 230
	.db #0x31	; 49	'1'
	.db #0x20	; 32
	.db #0xF9	; 249
	.db #0xCD	; 205
	.db #0x66	; 102	'f'
	.db #0x00	; 0
	.db #0xF1	; 241
	.db #0xC3	; 195
__str_0:
	.ascii "Sistema iniciando..."
	.db 0x00
__str_1:
	.ascii "Settings reset to default"
	.db 0x00
__str_2:
	.ascii "Press any key"
	.db 0x00
;os_msed.c:183: void osUsbListener() {
;	---------------------------------
; Function osUsbListener
; ---------------------------------
_osUsbListener_start::
_osUsbListener:
	dec	sp
;os_msed.c:189: if (bi_usb_rd_busy())return;
	call	_bi_usb_rd_busy
	ld	a,l
	or	a, a
	jr	NZ,00111$
;os_msed.c:192: cmd = bi_usb_rd_byte();
	call	_bi_usb_rd_byte
	ld	iy,#0
	add	iy,sp
	ld	0 (iy),l
;os_msed.c:193: if (cmd != (u8) '+')return;
	ld	a,0 (iy)
	sub	a, #0x2B
	jr	NZ,00111$
;os_msed.c:195: cmd = bi_usb_rd_byte();
	call	_bi_usb_rd_byte
	ld	iy,#0
	add	iy,sp
	ld	0 (iy),l
;os_msed.c:197: switch (cmd) {
	ld	a, 0 (iy)
	cp	a,#0x66
	jr	Z,00111$
	cp	a,#0x67
	jr	Z,00106$
	cp	a,#0x6F
	jr	Z,00107$
	cp	a,#0x73
	jr	Z,00111$
	sub	a, #0x74
	jr	NZ,00111$
;os_msed.c:200: bi_usb_wr_byte((u8) 'k');
	ld	a,#0x6B
	push	af
	inc	sp
	call	_bi_usb_wr_byte
	inc	sp
;os_msed.c:201: break;
	jr	00111$
;os_msed.c:202: case 'g':
00106$:
;os_msed.c:203: osSelectGameUsb();
	call	_osSelectGameUsb
;os_msed.c:204: osStartGame();
	call	_osStartGame
;os_msed.c:205: break;
	jr	00111$
;os_msed.c:206: case 'o':
00107$:
;os_msed.c:208: osUpdateUsb();
	call	_osUpdateUsb
;os_msed.c:218: }
00111$:
	inc	sp
	ret
_osUsbListener_end::
;os_msed.c:222: u8 osRomMenu(FatFullRecord *rec) {
;	---------------------------------
; Function osRomMenu
; ---------------------------------
_osRomMenu_start::
_osRomMenu:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-11
	add	hl,sp
	ld	sp,hl
;os_msed.c:226: const u8 * rom_menu_str[] = {
	ld	hl,#0x0000
	add	hl,sp
	ld	e,l
	ld	d,h
	ld	(hl),#<(__str_3)
	inc	hl
	ld	(hl),#>(__str_3)
	ld	l, e
	ld	h, d
	inc	hl
	inc	hl
	ld	bc,#__str_4
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0004
	add	hl,de
	ld	bc,#__str_5
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0006
	add	hl,de
	ld	bc,#__str_6
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0008
	add	hl,de
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
;os_msed.c:230: cheat_tam = 0;
	ld	hl,#_cheat_tam + 0
	ld	(hl), #0x00
	ld	hl,#_cheat_tam + 1
	ld	(hl), #0x00
;os_msed.c:231: cheat_rom[0] = 0;
	ld	hl,#_cheat_rom
	ld	(hl),#0x00
;os_msed.c:232: cheat_fim = 0;
	ld	hl,#_cheat_fim + 0
	ld	(hl), #0x00
;os_msed.c:233: cheat_lido = 0;
	ld	hl,#_cheat_lido + 0
	ld	(hl), #0x00
00111$:
;os_msed.c:235: sel = guiDrawMenu(rom_menu_str, 0);
	ld	l, e
	ld	h, d
	push	de
	ld	bc,#0x0000
	push	bc
	push	hl
	call	_guiDrawMenu
	pop	af
	pop	af
	pop	de
;os_msed.c:236: if (sel != 2)break;
	ld	a,l
	sub	a, #0x02
	jr	NZ,00105$
;os_msed.c:237: resp = osCheats(rec);
	push	de
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_osCheats
	pop	af
	pop	de
;os_msed.c:238: if (resp)return resp;
	ld	-1 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00111$
	ld	l,-1 (ix)
	jr	00113$
00105$:
;os_msed.c:240: if (sel > 2)return 0;
	ld	a,#0x02
	sub	a, l
	jr	NC,00107$
	ld	l,#0x00
	jr	00113$
00107$:
;os_msed.c:242: resp = osSelectGame(rec);
	push	hl
	ld	c,4 (ix)
	ld	b,5 (ix)
	push	bc
	call	_osSelectGame
	pop	af
	ld	a,l
	pop	hl
;os_msed.c:243: if (resp || sel)return resp;
	ld	-1 (ix), a
	or	a,a
	jr	NZ,00108$
	or	a,l
	jr	Z,00109$
00108$:
	ld	l,-1 (ix)
	jr	00113$
00109$:
;os_msed.c:244: return osStartGame();
	call	_osStartGame
00113$:
	ld	sp,ix
	pop	ix
	ret
_osRomMenu_end::
__str_3:
	.ascii "Menu de arquivos"
	.db 0x00
__str_4:
	.ascii "Carregar e iniciar"
	.db 0x00
__str_5:
	.ascii "Apenas carregar"
	.db 0x00
__str_6:
	.ascii "Cheats"
	.db 0x00
;os_msed.c:247: u8 osFileMenu(FatFullRecord *rec) {
;	---------------------------------
; Function osFileMenu
; ---------------------------------
_osFileMenu_start::
_osFileMenu:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-18
	add	hl,sp
	ld	sp,hl
;os_msed.c:250: const u8 * zip_list[] = {"zip", "rar", "7z", "7z ", 0};
	ld	hl,#0x0000
	add	hl,sp
	ld	c,l
	ld	b,h
	ld	(hl),#<(__str_7)
	inc	hl
	ld	(hl),#>(__str_7)
	ld	l, c
	ld	h, b
	inc	hl
	inc	hl
	ld	de,#__str_8
	ld	(hl),e
	inc	hl
	ld	(hl),d
	ld	hl,#0x0004
	add	hl,bc
	ld	de,#__str_9
	ld	(hl),e
	inc	hl
	ld	(hl),d
	ld	hl,#0x0006
	add	hl,bc
	ld	de,#__str_10
	ld	(hl),e
	inc	hl
	ld	(hl),d
	ld	hl,#0x0008
	add	hl,bc
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
;os_msed.c:251: const u8 * zip_menu_str[] = {
	ld	hl,#0x000A
	add	hl,sp
	ld	-2 (ix),l
	ld	-1 (ix),h
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(hl),#<(__str_11)
	inc	hl
	ld	(hl),#>(__str_11)
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	inc	hl
	inc	hl
	ld	de,#__str_12
	ld	(hl),e
	inc	hl
	ld	(hl),d
	ld	a,-2 (ix)
	add	a, #0x04
	ld	l,a
	ld	a,-1 (ix)
	adc	a, #0x00
	ld	h,a
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
;os_msed.c:256: if (str_extension(".mso", rec->name)) {
	ld	e,4 (ix)
	ld	d,5 (ix)
	ld	hl,#__str_13
	push	bc
	push	de
	push	de
	push	hl
	call	_str_extension
	pop	af
	pop	af
	ld	a,l
	pop	de
	pop	bc
	or	a, a
	jr	Z,00108$
;os_msed.c:257: return osUpdateMenu(rec);
	push	de
	call	_osUpdateMenu
	pop	af
	jr	00110$
00108$:
;os_msed.c:258: } else if (str_extension_list(zip_list, rec->name)) {
	push	de
	push	de
	push	bc
	call	_str_extension_list
	pop	af
	pop	af
	ld	a,l
	pop	de
	or	a, a
	jr	Z,00105$
;os_msed.c:259: guiDrawMenu(zip_menu_str, 0);
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	bc,#0x0000
	push	bc
	push	hl
	call	_guiDrawMenu
	pop	af
	pop	af
;os_msed.c:260: return 0;
	ld	l,#0x00
	jr	00110$
00105$:
;os_msed.c:261: } else if (str_extension(".srm", rec->name)) {
	ld	hl,#__str_14
	push	de
	push	de
	push	hl
	call	_str_extension
	pop	af
	pop	af
	ld	a,l
	pop	de
	or	a, a
	jr	Z,00102$
;os_msed.c:262: resp = osSaveRamMenu(rec);
	push	de
	call	_osSaveRamMenu
	pop	af
	jr	00109$
00102$:
;os_msed.c:264: resp = osRomMenu(rec);
	push	de
	call	_osRomMenu
	pop	af
00109$:
;os_msed.c:266: return resp;
00110$:
	ld	sp,ix
	pop	ix
	ret
_osFileMenu_end::
__str_7:
	.ascii "zip"
	.db 0x00
__str_8:
	.ascii "rar"
	.db 0x00
__str_9:
	.ascii "7z"
	.db 0x00
__str_10:
	.ascii "7z "
	.db 0x00
__str_11:
	.ascii "File Menu"
	.db 0x00
__str_12:
	.ascii "ROM file must be unzipped"
	.db 0x00
__str_13:
	.ascii ".mso"
	.db 0x00
__str_14:
	.ascii ".srm"
	.db 0x00
;os_msed.c:269: void *osMallocRam(u16 size) {
;	---------------------------------
; Function osMallocRam
; ---------------------------------
_osMallocRam_start::
_osMallocRam:
;os_msed.c:271: if (ram_ptr < size) {
	ld	hl,#2
	add	hl,sp
	ld	a,(#_ram_ptr + 0)
	sub	a, (hl)
	ld	a,(#_ram_ptr + 1)
	inc	hl
	sbc	a, (hl)
	jr	NC,00103$
;os_msed.c:272: guiPrintError(ERR_OUT_OF_RAM1);
	ld	a,#0x35
	push	af
	inc	sp
	call	_guiPrintError
	inc	sp
00104$:
;os_msed.c:273: for (;;)osUsbListener();
	call	_osUsbListener
	jr	00104$
00103$:
;os_msed.c:276: ram_ptr -= size;
	ld	hl,#2
	add	hl,sp
	push	de
	ld	iy,#_ram_ptr
	push	iy
	pop	de
	ld	a,(de)
	sub	a, (hl)
	ld	(de),a
	inc	de
	ld	a,(de)
	inc	hl
	sbc	a, (hl)
	ld	(de),a
	pop	de
;os_msed.c:277: return (void *) &os_ram[ram_ptr];
	ld	a,(#_ram_ptr + 0)
	add	a, #<(_os_ram)
	ld	d,a
	ld	a,(#_ram_ptr + 1)
	adc	a, #>(_os_ram)
	ld	e,a
	ld	l, d
	ld	h, e
	ret
_osMallocRam_end::
;os_msed.c:280: void osReleaseRam(u16 size) {
;	---------------------------------
; Function osReleaseRam
; ---------------------------------
_osReleaseRam_start::
_osReleaseRam:
;os_msed.c:282: ram_ptr += size;
	ld	hl,#2
	add	hl,sp
	push	de
	ld	iy,#_ram_ptr
	push	iy
	pop	de
	ld	a,(de)
	add	a, (hl)
	ld	(de),a
	inc	de
	ld	a,(de)
	inc	hl
	adc	a, (hl)
	ld	(de),a
	pop	de
;os_msed.c:283: if (ram_ptr > OS_RAM_SIZE) {
	xor	a, a
	ld	iy,#_ram_ptr
	cp	a, 0 (iy)
	ld	a,#0x10
	ld	iy,#_ram_ptr
	sbc	a, 1 (iy)
	ret	NC
;os_msed.c:284: guiPrintError(ERR_OUT_OF_RAM2);
	ld	a,#0x36
	push	af
	inc	sp
	call	_guiPrintError
	inc	sp
00104$:
;os_msed.c:285: for (;;)osUsbListener();
	call	_osUsbListener
	jr	00104$
	ret
_osReleaseRam_end::
;os_msed.c:291: u8 osMainMenu() {
;	---------------------------------
; Function osMainMenu
; ---------------------------------
_osMainMenu_start::
_osMainMenu:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-25
	add	hl,sp
	ld	sp,hl
;os_msed.c:294: const u8 * menu_str[] = {
	ld	hl,#0x0001
	add	hl,sp
	ld	e,l
	ld	d,h
	ld	(hl),#<(__str_15)
	inc	hl
	ld	(hl),#>(__str_15)
	ld	l, e
	ld	h, d
	inc	hl
	inc	hl
	ld	bc,#__str_16
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0004
	add	hl,de
	ld	bc,#__str_17
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0006
	add	hl,de
	ld	-6 (ix),l
	ld	-5 (ix),h
	ld	l,-6 (ix)
	ld	h,-5 (ix)
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
	ld	hl,#0x0008
	add	hl,de
	ld	-4 (ix),l
	ld	-3 (ix),h
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
	ld	hl,#0x000A
	add	hl,de
	ld	-2 (ix),l
	ld	-1 (ix),h
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
	ld	hl,#0x000C
	add	hl,de
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
;os_msed.c:299: selector = 0;
	ld	-25 (ix),#0x00
	ld	-10 (ix),e
	ld	-9 (ix),d
00110$:
;os_msed.c:301: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:302: menu_str[3] = os_cfg & CFG_SEM_PAUSE ? "Pause no controle: nao" : "Pause no controle: sim";
	ld	hl,#_os_cfg+0
	bit	0, (hl)
	jr	Z,00114$
	ld	de,#__str_18
	jr	00115$
00114$:
	ld	de,#__str_19
00115$:
	ld	l,-6 (ix)
	ld	h,-5 (ix)
	ld	(hl),e
	inc	hl
	ld	(hl),d
;os_msed.c:303: menu_str[4] = os_cfg & CFG_SEM_EST ? "Save State: nao" : "Save State: sim";
	ld	hl,#_os_cfg+0
	bit	1, (hl)
	jr	Z,00116$
	ld	de,#__str_20
	jr	00117$
00116$:
	ld	de,#__str_21
00117$:
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	ld	(hl),e
	inc	hl
	ld	(hl),d
;os_msed.c:304: menu_str[5] = os_cfg & CFG_VOLTA ? "Voltar ao menu: sim" : "Voltar ao menu: nao";
	ld	hl,#_os_cfg+0
	bit	2, (hl)
	jr	Z,00118$
	ld	-8 (ix),#<(__str_22)
	ld	-7 (ix),#>(__str_22)
	jr	00119$
00118$:
	ld	-8 (ix),#<(__str_23)
	ld	-7 (ix),#>(__str_23)
00119$:
	ld	d,-8 (ix)
	ld	e,-7 (ix)
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(hl),d
	inc	hl
	ld	(hl),e
;os_msed.c:305: selector = guiDrawMenu(menu_str, selector);
	ld	l,-25 (ix)
	ld	h,#0x00
	ld	e,-10 (ix)
	ld	d,-9 (ix)
	push	hl
	push	de
	call	_guiDrawMenu
	pop	af
	pop	af
;os_msed.c:306: if (selector == 0)osStartGame();
	ld	-25 (ix), l
	ld	a, l
	or	a, a
	jr	NZ,00102$
	call	_osStartGame
00102$:
;os_msed.c:307: if (selector == 1)osAbout();
	ld	a,-25 (ix)
	dec	a
	jr	NZ,00104$
	call	_osAbout
00104$:
;os_msed.c:308: if (selector == 0xff)break;
	ld	a,-25 (ix)
	inc	a
	jr	Z,00109$
;os_msed.c:309: if (selector > 1)osCfgToggle(1 << (selector - 2)); //na ordem de CFG_SEM_PAUSE, CFG_SEM_EST e CFG_VOLTA
	ld	a,#0x01
	sub	a, -25 (ix)
	jp	NC,00110$
	ld	b,-25 (ix)
	dec	b
	dec	b
	push	af
	ld	h,#0x01
	pop	af
	inc	b
	jr	00151$
00150$:
	sla	h
00151$:
	djnz	00150$
	push	hl
	inc	sp
	call	_osCfgToggle
	inc	sp
	jp	00110$
00109$:
;os_msed.c:313: return 0;
	ld	l,#0x00
	ld	sp,ix
	pop	ix
	ret
_osMainMenu_end::
__str_15:
	.ascii "Menu principal"
	.db 0x00
__str_16:
	.ascii "Iniciar jogo"
	.db 0x00
__str_17:
	.ascii "Sobre"
	.db 0x00
__str_18:
	.ascii "Pause no controle: nao"
	.db 0x00
__str_19:
	.ascii "Pause no controle: sim"
	.db 0x00
__str_20:
	.ascii "Save State: nao"
	.db 0x00
__str_21:
	.ascii "Save State: sim"
	.db 0x00
__str_22:
	.ascii "Voltar ao menu: sim"
	.db 0x00
__str_23:
	.ascii "Voltar ao menu: nao"
	.db 0x00
;os_msed.c:317: void osCfgToggle(u8 bit) {
;	---------------------------------
; Function osCfgToggle
; ---------------------------------
_osCfgToggle_start::
_osCfgToggle:
;os_msed.c:319: os_cfg ^= bit;
	ld	a,(#_os_cfg + 0)
	ld	iy,#2
	add	iy,sp
	xor	a, 0 (iy)
	ld	(#_os_cfg + 0),a
;os_msed.c:320: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:321: rom_inf->os_cfg = os_cfg;
	ld	hl,(_rom_inf)
	ld	bc,#0x0203
	add	hl,bc
	ld	a,(#_os_cfg + 0)
	ld	(hl),a
;os_msed.c:322: bi_set_rom_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	ret
_osCfgToggle_end::
;os_msed.c:327: u8 osPauseVelho(u8 *buff, u8 sector) {
;	---------------------------------
; Function osPauseVelho
; ---------------------------------
_osPauseVelho_start::
_osPauseVelho:
	push	ix
	ld	ix,#0
	add	ix,sp
;os_msed.c:331: if (sector == 0) {
	ld	a,6 (ix)
	or	a, a
	jr	NZ,00104$
;os_msed.c:332: pause_antigo = buff[0x38] == 0xc3 && *((u16 *) &buff[0x39]) == VELHO_POS;
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	de, #0x0038
	add	hl, de
	ld	h,(hl)
	ld	a,4 (ix)
	add	a, #0x39
	ld	e,a
	ld	a,5 (ix)
	adc	a, #0x00
	ld	d,a
	ld	a,h
	sub	a, #0xC3
	jr	NZ,00120$
	ld	l, e
	ld	h, d
	ld	b,(hl)
	inc	hl
	ld	h,(hl)
	ld	a,b
	sub	a, #0xD8
	jr	NZ,00156$
	ld	a,h
	sub	a, #0x7F
	jr	Z,00121$
00156$:
00120$:
	ld	a,#0x00
	jr	00122$
00121$:
	ld	a,#0x01
00122$:
	ld	(#_pause_antigo + 0),a
;os_msed.c:333: if (pause_volta)*((u16 *) &buff[0x39]) = pause_volta;
	ld	a,(#_pause_volta + 1)
	ld	hl,#_pause_volta + 0
	or	a,(hl)
	jr	Z,00104$
	ld	a,(#_pause_volta + 0)
	ld	(de),a
	inc	de
	ld	a,(#_pause_volta + 1)
	ld	(de),a
00104$:
;os_msed.c:335: if (sector != VELHO_POS / 512 || !pause_antigo)return 0;
	ld	a,6 (ix)
	sub	a, #0x3F
	jr	NZ,00105$
	ld	a,(#_pause_antigo + 0)
	or	a, a
	jr	NZ,00106$
00105$:
	ld	l,#0x00
	jr	00118$
00106$:
;os_msed.c:337: buff += VELHO_POS % 512;
	ld	a,4 (ix)
	add	a, #0xD8
	ld	4 (ix),a
	ld	a,5 (ix)
	adc	a, #0x01
	ld	5 (ix),a
;os_msed.c:338: if (!pause_volta) {
	ld	a,(#_pause_volta + 1)
	ld	hl,#_pause_volta + 0
;os_msed.c:339: for (i = 0; i < sizeof (pause_velho); i++) {
	or	a,(hl)
	jr	NZ,00131$
	ld	e,a
00114$:
;os_msed.c:340: if (buff[i] != pause_velho[i])return 0;
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	d,#0x00
	add	hl, de
	ld	b,(hl)
	ld	hl,#_pause_velho
	ld	d,#0x00
	add	hl, de
	ld	d,(hl)
	ld	a,b
	sub	a, d
	jr	Z,00115$
	ld	l,#0x00
	jr	00118$
00115$:
;os_msed.c:339: for (i = 0; i < sizeof (pause_velho); i++) {
	inc	e
	ld	a,e
	sub	a, #0x13
	jr	C,00114$
;os_msed.c:342: pause_volta = *((u16 *) &buff[i]);
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	d,#0x00
	add	hl, de
	ld	a,(hl)
	ld	iy,#_pause_volta
	ld	0 (iy),a
	inc	hl
	ld	a,(hl)
	ld	(#_pause_volta + 1),a
;os_msed.c:343: return 1;
	ld	l,#0x01
	jr	00118$
;os_msed.c:345: for (i = 0; i < VELHO_SIZE; i++)buff[i] = 0xff;
00131$:
	ld	e,#0x00
00116$:
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	d,#0x00
	add	hl, de
	ld	(hl),#0xFF
	inc	e
	ld	a,e
	sub	a, #0x18
	jr	C,00116$
;os_msed.c:346: return 0;
	ld	l,#0x00
00118$:
	pop	ix
	ret
_osPauseVelho_end::
;os_msed.c:351: u8 osPausePass(u8 modo) {
;	---------------------------------
; Function osPausePass
; ---------------------------------
_osPausePass_start::
_osPausePass:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	dec	sp
;os_msed.c:354: u8 fim = 0;
	ld	-3 (ix),#0x00
;os_msed.c:355: u8 resp = 0;
	ld	-2 (ix),#0x00
;os_msed.c:356: u8 *buff = osMallocRam(SECTOR_SIZE + RAM_CODE_SIZE);
	ld	hl,#0x0240
	push	hl
	call	_osMallocRam
	pop	af
	inc	sp
	inc	sp
	push	hl
;os_msed.c:358: for (i = 0; i < (modo == PASSE_GRAVA ? pause_fim : PAUSE_SECTORS) && file.sec_available; i++) {
	ld	a,4 (ix)
	sub	a, #0x04
	jr	NZ,00158$
	ld	a,#0x01
	jr	00159$
00158$:
	xor	a,a
00159$:
	ld	-1 (ix),a
	ld	a,4 (ix)
	sub	a, #0x03
	jr	NZ,00160$
	ld	a,#0x01
	jr	00161$
00160$:
	xor	a,a
00161$:
	ld	e,a
	ld	d,#0x00
00119$:
	ld	a,e
	or	a, a
	jr	Z,00122$
	ld	iy,#_pause_fim
	ld	h,0 (iy)
	jr	00123$
00122$:
	ld	h,#0x40
00123$:
	ld	a,d
	sub	a, h
	jp	NC,00116$
	ld	hl, (#_file + 12)
	ld	a,h
	or	a,l
	jp	Z,00116$
;os_msed.c:359: resp = fat_read(buff, 1, RAM);
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	ld	hl,#0x0001
	push	hl
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	de
;os_msed.c:360: if (resp)break;
	ld	-2 (ix), l
	ld	a, l
	or	a, a
	jp	NZ,00116$
;os_msed.c:361: if (osPauseVelho(buff, i))break;
	push	de
	push	de
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_osPauseVelho
	pop	af
	inc	sp
	ld	a,l
	pop	de
;os_msed.c:362: if (modo != PASSE_GRAVA)bi_pause_scan(buff, i);
	or	a,a
	jp	NZ,00116$
	or	a,e
	jr	NZ,00106$
	push	de
	push	de
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_bi_pause_scan
	pop	af
	inc	sp
	pop	de
00106$:
;os_msed.c:363: if (modo == PASSE_SOMA) {
	ld	a,-1 (ix)
	or	a, a
	jr	Z,00108$
;os_msed.c:364: bi_ficha_setor(buff, i, 0);
	push	de
	xor	a, a
	push	af
	inc	sp
	push	de
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_bi_ficha_setor
	pop	af
	pop	af
	pop	de
;os_msed.c:365: continue;
	jr	00115$
00108$:
;os_msed.c:367: bi_est_remendo(buff, i, modo);
	push	de
	ld	a,4 (ix)
	push	af
	inc	sp
	push	de
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_bi_est_remendo
	pop	af
	pop	af
	pop	de
;os_msed.c:368: bi_ficha_setor(buff, i, modo);
	push	de
	ld	a,4 (ix)
	push	af
	inc	sp
	push	de
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_bi_ficha_setor
	pop	af
	pop	af
	pop	de
;os_msed.c:369: if (!fim)fim = bi_pause_sector(buff, i, modo);
	ld	a,-3 (ix)
	or	a, a
	jr	NZ,00110$
	push	de
	ld	a,4 (ix)
	push	af
	inc	sp
	push	de
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_bi_pause_sector
	pop	af
	pop	af
	pop	de
	ld	-3 (ix),l
00110$:
;os_msed.c:371: if (fim && !(pause_menu && pause_pos))break;
	ld	a,-3 (ix)
	or	a, a
	jr	Z,00115$
	ld	a,(#_pause_menu + 0)
	or	a, a
	jr	Z,00116$
	ld	a,(#_pause_pos + 1)
	ld	iy,#_pause_pos
	or	a,0 (iy)
	jr	Z,00116$
00115$:
;os_msed.c:358: for (i = 0; i < (modo == PASSE_GRAVA ? pause_fim : PAUSE_SECTORS) && file.sec_available; i++) {
	inc	d
	jp	00119$
00116$:
;os_msed.c:373: osReleaseRam(SECTOR_SIZE + RAM_CODE_SIZE);
	ld	hl,#0x0240
	push	hl
	call	_osReleaseRam
	pop	af
;os_msed.c:375: return resp;
	ld	l,-2 (ix)
	ld	sp,ix
	pop	ix
	ret
_osPausePass_end::
;os_msed.c:379: u8 osPauseFind(FatFullRecord *rec, u8 modo) {
;	---------------------------------
; Function osPauseFind
; ---------------------------------
_osPauseFind_start::
_osPauseFind:
	dec	sp
;os_msed.c:385: pause_volta = 0;
	ld	iy,#_pause_volta
	ld	0 (iy),#0x00
	ld	iy,#_pause_volta
	ld	1 (iy),#0x00
;os_msed.c:386: pause_menu = 0;
	ld	iy,#_pause_menu
	ld	0 (iy),#0x00
;os_msed.c:387: if (modo != PASSE_SOMA && file.sec_available <= MENU_MAX_SECTORS) {
	ld	iy,#5
	add	iy,sp
	ld	a,0 (iy)
	sub	a, #0x04
	jr	Z,00122$
	ld	hl, (#_file + 12)
	ld	a,#0x80
	cp	a, l
	ld	a,#0x07
	sbc	a, h
	jr	C,00122$
;os_msed.c:388: buff = osMallocRam(SECTOR_SIZE + RAM_CODE_SIZE);
	ld	hl,#0x0240
	push	hl
	call	_osMallocRam
;os_msed.c:389: pause_menu = bi_menu_grava(buff);
	ex	(sp),hl
	call	_bi_menu_grava
	pop	af
	ld	iy,#_pause_menu
	ld	0 (iy),l
;os_msed.c:390: osReleaseRam(SECTOR_SIZE + RAM_CODE_SIZE);
	ld	hl,#0x0240
	push	hl
	call	_osReleaseRam
	pop	af
00122$:
;os_msed.c:394: pause_pos = 0;
	ld	hl,#_pause_pos + 0
	ld	(hl), #0x00
	ld	hl,#_pause_pos + 1
	ld	(hl), #0x00
;os_msed.c:395: volta = pause_volta;
	ld	de,(_pause_volta)
;os_msed.c:396: resp = osPausePass(modo);
	push	de
	ld	hl, #7+0
	add	hl, sp
	ld	a, (hl)
	push	af
	inc	sp
	call	_osPausePass
	inc	sp
	pop	de
	ld	iy,#0
	add	iy,sp
	ld	0 (iy),l
;os_msed.c:397: if (resp)return resp;
	ld	a,0 (iy)
	or	a, a
	jr	Z,00105$
	ld	l,0 (iy)
	jp	00123$
00105$:
;os_msed.c:398: resp = osOpenRom(rec);
	push	de
	ld	hl, #5
	add	hl, sp
	ld	c, (hl)
	inc	hl
	ld	b, (hl)
	push	bc
	call	_osOpenRom
	pop	af
	pop	de
	ld	iy,#0
	add	iy,sp
	ld	0 (iy),l
;os_msed.c:399: if (!resp && volta != pause_volta)continue;
	ld	a,0 (iy)
	or	a, a
	jr	NZ,00107$
	ld	a,(#_pause_volta + 0)
	sub	a, e
	jr	NZ,00122$
	ld	a,(#_pause_volta + 1)
	sub	a, d
	jr	NZ,00122$
00107$:
;os_msed.c:400: if (resp || !pause_menu)return resp;
	ld	hl, #0+0
	add	hl, sp
	ld	a, (hl)
	or	a, a
	jr	NZ,00109$
	ld	a,(#_pause_menu + 0)
	or	a, a
	jr	NZ,00110$
00109$:
	ld	iy,#0
	add	iy,sp
	ld	l,0 (iy)
	jr	00123$
00110$:
;os_msed.c:402: if (pause_slot1)pause_tipo -= 2;
	ld	a,(#_pause_slot1 + 0)
	or	a, a
	jr	Z,00113$
	ld	hl, #_pause_tipo+0
	dec	(hl)
	ld	hl, #_pause_tipo+0
	dec	(hl)
00113$:
;os_msed.c:403: if (pause_pos >= 0x4000 && pause_tipo != 3)pause_pos = 0;
	ld	a,(#_pause_pos + 1)
	and	a, #0xC0
	jr	Z,00115$
	ld	a,(#_pause_tipo + 0)
	sub	a, #0x03
	jr	Z,00115$
	ld	hl,#_pause_pos + 0
	ld	(hl), #0x00
	ld	hl,#_pause_pos + 1
	ld	(hl), #0x00
00115$:
;os_msed.c:404: if (pause_pos && !pause_cdm)return 0;
	ld	a,(#_pause_pos + 1)
	ld	hl,#_pause_pos + 0
	or	a,(hl)
	jr	Z,00118$
	ld	a,(#_pause_cdm + 0)
	or	a,a
	jr	NZ,00118$
	ld	l,a
	jr	00123$
00118$:
;os_msed.c:405: pause_menu = 0;
	ld	hl,#_pause_menu + 0
	ld	(hl), #0x00
	jp	00122$
00123$:
	inc	sp
	ret
_osPauseFind_end::
;os_msed.c:410: void osBusca(u8 *nome) {
;	---------------------------------
; Function osBusca
; ---------------------------------
_osBusca_start::
_osBusca:
	push	ix
	ld	ix,#0
	add	ix,sp
;os_msed.c:413: u8 *buff = (u8 *) fat_dir; //o browser e osLoadSram leem de novo
	ld	de,(_fat_dir)
;os_msed.c:414: FatFullRecord *dat = (FatFullRecord *) osMallocRam(sizeof (FatFullRecord));
	push	de
	ld	hl,#0x00E5
	push	hl
	call	_osMallocRam
	pop	af
	pop	de
	ld	c, l
	ld	b, h
;os_msed.c:416: est_ficha = 0;
	ld	hl,#_est_ficha + 0
	ld	(hl), #0x00
	ld	hl,#_est_ficha + 1
	ld	(hl), #0x00
;os_msed.c:417: if (!fat_open_file_by_name(nome, dat, 0)) {
	push	de
	ld	hl,#0x0000
	push	hl
	push	bc
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_fat_open_file_by_name
	pop	af
	pop	af
	pop	af
	ld	a,l
	pop	de
	or	a, a
	jr	NZ,00110$
;os_msed.c:419: while (!fat_read(buff, 1, RAM) && !est_ficha) {
00106$:
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	ld	hl,#0x0001
	push	hl
	push	de
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	ld	a,l
	pop	de
	or	a, a
	jr	NZ,00110$
	ld	a,(#_est_ficha + 1)
	ld	hl,#_est_ficha + 0
	or	a,(hl)
	jr	NZ,00110$
;os_msed.c:420: n = bi_ficha_busca(buff);
	push	de
	push	de
	call	_bi_ficha_busca
	pop	af
	pop	de
;os_msed.c:421: if (fat_skip_sectors(n ? n - 1 : 128))break;
	ld	a,l
	or	a, a
	jr	Z,00113$
	ld	c,l
	ld	b,#0x00
	dec	bc
	jr	00114$
00113$:
	ld	bc,#0x0080
00114$:
	push	hl
	push	de
	push	bc
	call	_fat_skip_sectors
	pop	af
	ld	a,l
	pop	de
	pop	hl
;os_msed.c:422: if (n)est_ficha = buff;
	or	a,a
	jr	NZ,00110$
	or	a,l
	jr	Z,00106$
	ld	(_est_ficha),de
	jr	00106$
00110$:
;os_msed.c:425: osReleaseRam(sizeof (FatFullRecord));
	ld	hl,#0x00E5
	push	hl
	call	_osReleaseRam
	pop	af
	pop	ix
	ret
_osBusca_end::
;os_msed.c:431: u8 osCheats(FatFullRecord *rec) {
;	---------------------------------
; Function osCheats
; ---------------------------------
_osCheats_start::
_osCheats:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-52
	add	hl,sp
	ld	sp,hl
;os_msed.c:434: u8 *buff = (u8 *) fat_dir;
	ld	hl,(_fat_dir)
	ld	-12 (ix),l
	ld	-11 (ix),h
;os_msed.c:436: u8 *tit = "Cheats";
	ld	bc,#__str_24
;os_msed.c:438: u8 sel = 0;
	ld	-10 (ix),#0x00
;os_msed.c:440: if (!cheat_lido) {
	ld	a,(#_cheat_lido + 0)
	or	a, a
	jr	NZ,00127$
;os_msed.c:441: cheat_lido = 1;
	ld	hl,#_cheat_lido + 0
	ld	(hl), #0x01
;os_msed.c:442: i = osOpenRom(rec);
	push	bc
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_osOpenRom
	pop	af
	pop	bc
;os_msed.c:443: if (!i)i = osPauseFind(rec, PASSE_SOMA);
	ld	-9 (ix), l
	ld	a, l
	or	a, a
	jr	NZ,00102$
	push	bc
	ld	a,#0x04
	push	af
	inc	sp
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_osPauseFind
	pop	af
	inc	sp
	pop	bc
	ld	-9 (ix),l
00102$:
;os_msed.c:444: if (i)return i;
	ld	a,-9 (ix)
	or	a, a
	jr	Z,00104$
	ld	l,-9 (ix)
	jp	00120$
00104$:
;os_msed.c:445: osBusca(CHEAT_ARQUIVO);
	ld	hl,#__str_25
	push	bc
	push	hl
	call	_osBusca
	pop	af
	pop	bc
;os_msed.c:446: if (!est_ficha || buff[2] != '[')buff[2] = 0;
	ld	a,(#_est_ficha + 1)
	ld	hl,#_est_ficha + 0
	or	a,(hl)
	jr	Z,00105$
	ld	l,-12 (ix)
	ld	h,-11 (ix)
	inc	hl
	inc	hl
	ld	a,(hl)
	sub	a, #0x5B
	jr	Z,00127$
00105$:
	ld	l,-12 (ix)
	ld	h,-11 (ix)
	inc	hl
	inc	hl
	ld	(hl),#0x00
00127$:
	ld	a,-12 (ix)
	ld	-4 (ix),a
	ld	a,-11 (ix)
	ld	-3 (ix),a
00119$:
;os_msed.c:450: i = bi_cheats(buff, menu + 1);
	ld	hl,#0x0000
	add	hl,sp
	ex	de,hl
	ld	hl,#0x0002
	add	hl,de
	ld	-2 (ix),l
	ld	-1 (ix),h
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	bc
	push	de
	push	hl
	ld	l,-12 (ix)
	ld	h,-11 (ix)
	push	hl
	call	_bi_cheats
	pop	af
	pop	af
	pop	de
	pop	bc
	ld	-9 (ix),l
;os_msed.c:451: if (cheat_tam > buff[1]) {
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	inc	hl
	ld	a,(hl)
	ld	-6 (ix),a
	ld	-5 (ix),#0x00
	ld	a,-6 (ix)
	ld	iy,#_cheat_tam
	sub	a, 0 (iy)
	ld	a,-5 (ix)
	ld	iy,#_cheat_tam
	sbc	a, 1 (iy)
	jr	NC,00111$
;os_msed.c:452: p[1] = ' ';
	ld	l,-8 (ix)
	ld	h,-7 (ix)
	inc	hl
	ld	(hl),#0x20
;os_msed.c:453: tit = "Sem espaco para mais";
	ld	bc,#__str_26
;os_msed.c:454: continue;
	jr	00119$
00111$:
;os_msed.c:456: menu[0] = tit;
	ld	l, e
	ld	h, d
	ld	(hl),c
	inc	hl
	ld	(hl),b
;os_msed.c:457: tit = "Cheats";
	ld	bc,#__str_24
;os_msed.c:458: if (!i) {
	ld	a,-9 (ix)
	or	a, a
	jr	NZ,00113$
;os_msed.c:459: menu[1] = "Nenhum para este jogo";
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(hl),#<(__str_27)
	inc	hl
	ld	(hl),#>(__str_27)
;os_msed.c:460: menu[2] = 0;
	ld	hl,#0x0004
	add	hl,de
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
00113$:
;os_msed.c:462: gCleanScreen();
	push	bc
	push	de
	call	_gCleanScreen
	pop	de
	pop	bc
;os_msed.c:463: sel = guiDrawMenu(menu, sel);
	ld	l,-10 (ix)
	ld	h,#0x00
	push	de
	pop	iy
	push	bc
	push	de
	push	hl
	push	iy
	call	_guiDrawMenu
	pop	af
	pop	af
	pop	de
	pop	bc
	ld	-10 (ix),l
;os_msed.c:464: gCleanScreen();
	push	bc
	push	de
	call	_gCleanScreen
	pop	de
	pop	bc
;os_msed.c:465: if (sel == 0xff || !i)return 0;
	ld	a,-10 (ix)
	inc	a
	jr	Z,00114$
	ld	a,-9 (ix)
	or	a, a
	jr	NZ,00115$
00114$:
	ld	l,#0x00
	jr	00120$
00115$:
;os_msed.c:466: p = menu[sel + 1];
	ld	l,-10 (ix)
	inc	l
	ld	h,#0x00
	add	hl, hl
	add	hl,de
	ld	a,(hl)
	ld	-8 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-7 (ix),a
;os_msed.c:467: p[1] ^= ' ' ^ 'x';
	ld	l,-8 (ix)
	ld	h,-7 (ix)
	inc	hl
	ld	a,(hl)
	xor	a, #0x58
	ld	(hl),a
	jp	00119$
00120$:
	ld	sp,ix
	pop	ix
	ret
_osCheats_end::
__str_24:
	.ascii "Cheats"
	.db 0x00
__str_25:
	.ascii "/SAVE/cheats-jogos.dat"
	.db 0x00
__str_26:
	.ascii "Sem espaco para mais"
	.db 0x00
__str_27:
	.ascii "Nenhum para este jogo"
	.db 0x00
;os_msed.c:472: u8 osFicha(FatFullRecord *rec) {
;	---------------------------------
; Function osFicha
; ---------------------------------
_osFicha_start::
_osFicha:
;os_msed.c:474: est_ficha = 0;
	ld	hl,#_est_ficha + 0
	ld	(hl), #0x00
	ld	hl,#_est_ficha + 1
	ld	(hl), #0x00
;os_msed.c:475: if (!(os_cfg & CFG_SEM_EST))osBusca(FICHA_ARQUIVO);
	ld	hl,#_os_cfg+0
	bit	1, (hl)
	jr	NZ,00102$
	ld	hl,#__str_28
	push	hl
	call	_osBusca
	pop	af
00102$:
;os_msed.c:476: bi_ficha_perfil();
	call	_bi_ficha_perfil
;os_msed.c:477: return osOpenRom(rec);
	pop	bc
	pop	hl
	push	hl
	push	bc
	push	hl
	call	_osOpenRom
	pop	af
	ret
_osFicha_end::
__str_28:
	.ascii "/SAVE/save-states.dat"
	.db 0x00
;os_msed.c:481: u8 osOpenRom(FatFullRecord *rec) {
;	---------------------------------
; Function osOpenRom
; ---------------------------------
_osOpenRom_start::
_osOpenRom:
;os_msed.c:483: u8 resp = fat_open_file(rec, 0);
	ld	hl,#0x0000
	push	hl
	ld	hl, #4
	add	hl, sp
	ld	c, (hl)
	inc	hl
	ld	b, (hl)
	push	bc
	call	_fat_open_file
	pop	af
	pop	af
	ld	d,l
;os_msed.c:484: if (resp)return resp;
	ld	a,d
	or	a, a
	jr	Z,00102$
	ld	l,d
	ret
00102$:
;os_msed.c:485: if ((file.sec_available & 1) != 0)resp = fat_skip_sectors(1);
	ld	hl, (#_file + 12)
	bit	0, l
	jr	Z,00104$
	ld	hl,#0x0001
	push	hl
	call	_fat_skip_sectors
	pop	af
	ld	d,l
00104$:
;os_msed.c:486: return resp;
	ld	l,d
	ret
_osOpenRom_end::
;os_msed.c:489: u8 osExitBrowser() {
;	---------------------------------
; Function osExitBrowser
; ---------------------------------
_osExitBrowser_start::
_osExitBrowser:
;os_msed.c:490: osMainMenu();
	call	_osMainMenu
;os_msed.c:491: return 0;
	ld	l,#0x00
	ret
_osExitBrowser_end::
;os_msed.c:494: u16 osGetDate() {
;	---------------------------------
; Function osGetDate
; ---------------------------------
_osGetDate_start::
_osGetDate:
;os_msed.c:495: return 0;
	ld	hl,#0x0000
	ret
_osGetDate_end::
;os_msed.c:498: u16 osGetTime() {
;	---------------------------------
; Function osGetTime
; ---------------------------------
_osGetTime_start::
_osGetTime:
;os_msed.c:499: return 0;
	ld	hl,#0x0000
	ret
_osGetTime_end::
;os_msed.c:521: void osAbout() {
;	---------------------------------
; Function osAbout
; ---------------------------------
_osAbout_start::
_osAbout:
;os_msed.c:523: u8 *str = (u8 *) sobre_str;
	ld	bc,#_sobre_str
;os_msed.c:524: u8 x = 6;
;os_msed.c:525: u8 y = 3;
	ld	de,#0x0603
;os_msed.c:527: if (!bi_is_gg_cart()) {
	push	bc
	push	de
	call	_bi_is_gg_cart
	ld	a,l
	pop	de
	pop	bc
	or	a, a
	jr	NZ,00102$
;os_msed.c:528: str += sizeof (SOBRE_GG);
	ld	hl,#0x002A
	add	hl,bc
	ld	c,l
	ld	b,h
;os_msed.c:529: x = 1;
;os_msed.c:530: y = 6;
	ld	de,#0x0106
00102$:
;os_msed.c:533: gCleanScreen();
	push	bc
	push	de
	call	_gCleanScreen
	pop	de
	pop	bc
00108$:
;os_msed.c:534: for (; y < 20; y++) {
;os_msed.c:535: gSetPal(y < 5 || y == 6 || y == 11 ? 4 : 0); //titulos
	ld	a,e
	cp	a,#0x14
	jr	NC,00106$
	cp	a,#0x05
	jr	C,00115$
	sub	a, #0x06
	jr	Z,00115$
	ld	a,e
	sub	a, #0x0B
	jr	NZ,00112$
00115$:
	ld	l,#0x04
	jr	00113$
00112$:
	ld	l,#0x00
00113$:
	ld	h,#0x00
	push	bc
	push	de
	push	hl
	call	_gSetPal
	pop	af
	pop	de
	pop	bc
;os_msed.c:536: gDrawString(str, x, y);
	push	bc
	push	de
	ld	a,e
	push	af
	inc	sp
	push	de
	inc	sp
	push	bc
	call	_gDrawString
	pop	af
	pop	af
	pop	de
	pop	bc
;os_msed.c:537: while (*str++);
00103$:
	ld	a,(bc)
	inc	bc
	or	a, a
	jr	NZ,00103$
;os_msed.c:534: for (; y < 20; y++) {
	inc	e
	jr	00108$
00106$:
;os_msed.c:540: gDrawString("VS: 2.4", 2, 23);
	ld	de,#__str_30
	ld	hl,#0x1702
	push	hl
	push	de
	call	_gDrawString
	pop	af
	pop	af
;os_msed.c:542: gRepaint();
	call	_gRepaint
;os_msed.c:544: sysJoyWait();
	jp	_sysJoyWait
_osAbout_end::
_sobre_str:
	.ascii "EverDrive GG"
	.db 0x00
	.ascii "Developed by:"
	.db 0x00
	.ascii "I. Golubovskiy"
	.db 0x00
	.ascii "Suporte:"
	.db 0x00
	.ascii "Instagram"
	.ascii ": @tavinho.games"
	.db 0x00
	.ascii "Youtube: @tavinho-games"
	.db 0x00
	.ascii "GitHub: Guga-Tavinh"
	.ascii "o"
	.db 0x00
	.db 0x00
	.ascii "Controles:"
	.db 0x00
	.ascii "Esq/Dir - Alternar pagina"
	.db 0x00
	.ascii "1 - Menu de arquivos"
	.db 0x00
	.ascii "2 - Voltar"
	.db 0x00
	.ascii "2 na raiz - Menu principal"
	.db 0x00
	.ascii "Cima + 1 + 2 - Pause"
	.db 0x00
	.ascii "Cima + 1 + 2 (5seg) - Reiniciar"
	.db 0x00
	.ascii "Baixo + 1 + 2 - Save State"
	.db 0x00
	.ascii "E"
	.ascii "squerda + 1 + 2 - Load State"
	.db 0x00
__str_30:
	.ascii "VS: 2.4"
	.db 0x00
;os_msed.c:558: u8 osStartGame() {
;	---------------------------------
; Function osStartGame
; ---------------------------------
_osStartGame_start::
_osStartGame:
;os_msed.c:561: g_set_vdp_reg(1, 0);
	ld	hl,#0x0001
	push	hl
	call	_g_set_vdp_reg
	pop	af
;os_msed.c:563: if ((rom_inf->run_cfg & CFG_SMS_MODE)) {
	ld	hl,(_rom_inf)
	ld	de, #0x0200
	add	hl, de
	bit	6,(hl)
	jr	Z,00102$
;os_msed.c:564: REG_CFG |= CFG_SMS_MODE;
	ld	a,(#0xFFF8)
	set	6, a
	ld	(#0xFFF8),a
00102$:
;os_msed.c:567: if (bi_is_gg_cart()) {
	call	_bi_is_gg_cart
	ld	a,l
	or	a, a
	jr	Z,00104$
;os_msed.c:568: gSetSGpal();
	call	_gSetSGpal
00104$:
;os_msed.c:573: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:574: cfg = CFG_ROM_WE_OFF | rom_inf->run_cfg;
	ld	hl,(_rom_inf)
	ld	de, #0x0200
	add	hl, de
	ld	a,(hl)
	set	5, a
	ld	l,a
;os_msed.c:575: bi_set_rom_bank(1);
	push	hl
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	pop	hl
;os_msed.c:579: bi_start_game(cfg);
	ld	h,#0x00
	push	hl
	call	_bi_start_game
	pop	af
;os_msed.c:580: return 0;
	ld	l,#0x00
	ret
_osStartGame_end::
;os_msed.c:583: void osSetRomCfg(u8 *name) {
;	---------------------------------
; Function osSetRomCfg
; ---------------------------------
_osSetRomCfg_start::
_osSetRomCfg:
	push	af
	push	af
;os_msed.c:586: volatile u8 codemasters = 1;
	ld	iy,#3
	add	iy,sp
	ld	0 (iy),#0x01
;os_msed.c:591: run_cfg = 0;
	ld	d,#0x00
;os_msed.c:593: *(u8 *) 0xffff = 1;
	ld	hl,#0xFFFF
	ld	(hl),#0x01
;os_msed.c:594: bi_set_rom_bank(1);
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	pop	de
;os_msed.c:595: norm_size = *((u8 *) 0xbfff);
	ld	a,(#0xBFFF)
	inc	sp
	push	af
	inc	sp
;os_msed.c:596: norm_size &= 0xf;
	ld	iy,#0
	add	iy,sp
	ld	a,0 (iy)
	and	a, #0x0F
	inc	sp
	push	af
	inc	sp
;os_msed.c:600: if (norm_size == 0x0c)norm_size = 2;
	ld	a,0 (iy)
	sub	a, #0x0C
	jr	NZ,00114$
	ld	0 (iy),#0x02
	jr	00115$
00114$:
;os_msed.c:602: if (norm_size == 0x0e)norm_size = 4;
	ld	iy,#0
	add	iy,sp
	ld	a,0 (iy)
	sub	a, #0x0E
	jr	NZ,00111$
	ld	0 (iy),#0x04
	jr	00115$
00111$:
;os_msed.c:604: if (norm_size == 0x0f)norm_size = 8;
	ld	iy,#0
	add	iy,sp
	ld	a,0 (iy)
	sub	a, #0x0F
	jr	NZ,00108$
	ld	0 (iy),#0x08
	jr	00115$
00108$:
;os_msed.c:606: if (norm_size == 0x00)norm_size = 16;
	ld	iy,#0
	add	iy,sp
	ld	a,0 (iy)
	or	a, a
	jr	NZ,00105$
	ld	0 (iy),#0x10
	jr	00115$
00105$:
;os_msed.c:608: if (norm_size == 0x01)norm_size = 32;
	ld	iy,#0
	add	iy,sp
	ld	a,0 (iy)
	dec	a
	jr	NZ,00102$
	ld	0 (iy),#0x20
	jr	00115$
00102$:
;os_msed.c:610: norm_size = 64;
	ld	iy,#0
	add	iy,sp
	ld	0 (iy),#0x40
00115$:
;os_msed.c:612: if (norm_size != *((u8 *) 0xbfe0) && norm_size != 2)codemasters = 0;
	ld	hl,#0xBFE0
	ld	e,(hl)
	ld	iy,#0
	add	iy,sp
	ld	a,0 (iy)
	sub	a, e
	jr	Z,00117$
	ld	a,0 (iy)
	sub	a, #0x02
	jr	Z,00117$
	ld	iy,#3
	add	iy,sp
	ld	0 (iy),#0x00
00117$:
;os_msed.c:614: if (*rom_ptr++ == 0)codemasters = 0;
	ld	a,(#0xBFE9)
	or	a, a
	jr	NZ,00144$
	ld	iy,#3
	add	iy,sp
	ld	0 (iy),#0x00
;os_msed.c:615: for (i = 0; i < 6; i++) {
00144$:
	ld	e,#0x00
	ld	hl,#0xBFEA
00131$:
;os_msed.c:616: if (*rom_ptr++ != 0)codemasters = 0;
	ld	a,(hl)
	inc	hl
	or	a, a
	jr	Z,00132$
	ld	iy,#3
	add	iy,sp
	ld	0 (iy),#0x00
00132$:
;os_msed.c:615: for (i = 0; i < 6; i++) {
	inc	e
	ld	a,e
	sub	a, #0x06
	jr	C,00131$
;os_msed.c:612: if (norm_size != *((u8 *) 0xbfe0) && norm_size != 2)codemasters = 0;
	ld	hl,#0xBFE0
	ld	h,(hl)
;os_msed.c:619: if (*((u8 *) 0xbfe0) < 8 || *((u8 *) 0xbfe0) > 32)codemasters = 0;
	ld	a,h
	sub	a, #0x08
	jr	C,00124$
	ld	a,#0x20
	sub	a, h
	jr	NC,00125$
00124$:
	ld	iy,#3
	add	iy,sp
	ld	0 (iy),#0x00
00125$:
;os_msed.c:622: if (str_extension(".gg", name) == 0) {
	push	de
	ld	hl, #8
	add	hl, sp
	ld	c, (hl)
	inc	hl
	ld	b, (hl)
	push	bc
	ld	hl,#__str_32
	push	hl
	call	_str_extension
	pop	af
	pop	af
	ld	a,l
	pop	de
	or	a, a
	jr	NZ,00128$
;os_msed.c:623: run_cfg |= CFG_SMS_MODE;
	ld	d,#0x40
00128$:
;os_msed.c:627: if (codemasters) {
	ld	hl, #3+0
	add	hl, sp
	ld	a, (hl)
	or	a, a
	jr	Z,00130$
;os_msed.c:628: run_cfg |= CFG_CDM_MAP;
	set	3, d
00130$:
;os_msed.c:631: bi_set_ram_bank(1);
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
	pop	de
;os_msed.c:632: rom_inf->run_cfg = run_cfg;
	ld	hl,(_rom_inf)
	ld	bc,#0x0200
	add	hl,bc
	ld	(hl),d
;os_msed.c:633: bi_set_rom_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	pop	af
	pop	af
	ret
_osSetRomCfg_end::
__str_32:
	.ascii ".gg"
	.db 0x00
;os_msed.c:648: u8 osSelectGame(FatFullRecord *rec) {
;	---------------------------------
; Function osSelectGame
; ---------------------------------
_osSelectGame_start::
_osSelectGame:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	dec	sp
;os_msed.c:655: if (rec->size > 0x100000)return ERR_ROM_SIZE;
	ld	a,4 (ix)
	ld	-2 (ix),a
	ld	a,5 (ix)
	ld	-1 (ix),a
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	de, #0x00E0
	add	hl, de
	ld	d,(hl)
	inc	hl
	ld	e,(hl)
	inc	hl
	ld	b,(hl)
	inc	hl
	ld	h,(hl)
	xor	a, a
	cp	a, d
	sbc	a, e
	ld	a,#0x10
	sbc	a, b
	ld	a,#0x00
	sbc	a, h
	jr	NC,00102$
	ld	l,#0x30
	jp	00143$
00102$:
;os_msed.c:657: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:658: gSetXY(1, 1);
	ld	hl,#0x0101
	push	hl
	call	_gSetXY
;os_msed.c:659: gSetPal(0);
	ld	hl, #0x0000
	ex	(sp),hl
	call	_gSetPal
;os_msed.c:660: gConsPrint("");
	ld	hl, #__str_33
	ex	(sp),hl
	call	_gConsPrint
;os_msed.c:661: gConsPrint("");
	ld	hl, #__str_33
	ex	(sp),hl
	call	_gConsPrint
	pop	af
;os_msed.c:662: if (bi_is_gg_cart()) {
	call	_bi_is_gg_cart
	ld	a,l
	or	a, a
	jr	Z,00104$
;os_msed.c:663: gConsPrint("!!NAO DESLIGUE!!");
	ld	hl,#__str_34
	push	hl
	call	_gConsPrint
;os_msed.c:664: gSetPal(0);
	ld	hl, #0x0000
	ex	(sp),hl
	call	_gSetPal
;os_msed.c:665: gConsPrint("-------------------");
	ld	hl, #__str_35
	ex	(sp),hl
	call	_gConsPrint
	pop	af
	jr	00105$
00104$:
;os_msed.c:667: gConsPrint("!NAO DESLIGUE O CONSOLE!");
	ld	hl,#__str_36
	push	hl
	call	_gConsPrint
;os_msed.c:668: gSetPal(0);
	ld	hl, #0x0000
	ex	(sp),hl
	call	_gSetPal
;os_msed.c:669: gConsPrint("----------------------------");
	ld	hl, #__str_37
	ex	(sp),hl
	call	_gConsPrint
	pop	af
00105$:
;os_msed.c:671: gRepaint();
	call	_gRepaint
;os_msed.c:675: resp = osSaveSram();
	call	_osSaveSram
;os_msed.c:676: if (resp)return resp;
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00107$
	ld	l,-5 (ix)
	jp	00143$
00107$:
;os_msed.c:678: resp = osOpenRom(rec);
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_osOpenRom
	pop	af
;os_msed.c:679: if (resp)return resp;
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00109$
	ld	l,-5 (ix)
	jp	00143$
00109$:
;os_msed.c:682: pause_pos = 0;
	ld	iy,#_pause_pos
	ld	0 (iy),#0x00
	ld	iy,#_pause_pos
	ld	1 (iy),#0x00
;os_msed.c:683: if ((cheat_fim || os_cfg != (CFG_MARCA | CFG_SEM_PAUSE | CFG_SEM_EST)) && !str_extension(".gg", rec->name)) {
	ld	a,(#_cheat_fim + 0)
	or	a, a
	jr	NZ,00128$
	ld	a,(#_os_cfg + 0)
	sub	a, #0xA3
	jp	Z,00126$
00128$:
	ld	hl,#__str_38
	ld	c,-2 (ix)
	ld	b,-1 (ix)
	push	bc
	push	hl
	call	_str_extension
	pop	af
	pop	af
	ld	a,l
	or	a, a
	jp	NZ,00126$
;os_msed.c:684: pause_fim = PAUSE_SECTORS;
	ld	hl,#_pause_fim + 0
	ld	(hl), #0x40
;os_msed.c:685: resp = osPauseFind(rec, PASSE_ACHA);
	xor	a, a
	push	af
	inc	sp
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_osPauseFind
	pop	af
	inc	sp
;os_msed.c:686: if (resp)return resp;
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00111$
	ld	l,-5 (ix)
	jp	00143$
00111$:
;os_msed.c:687: resp = osFicha(rec);
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_osFicha
	pop	af
;os_msed.c:688: if (!resp && cheat_tam)resp = osPauseFind(rec, PASSE_ACHA2); //o hook ficou maior
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	NZ,00113$
	ld	a,(#_cheat_tam + 1)
	ld	hl,#_cheat_tam + 0
	or	a,(hl)
	jr	Z,00113$
	ld	a,#0x01
	push	af
	inc	sp
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_osPauseFind
	pop	af
	inc	sp
	ld	-5 (ix),l
00113$:
;os_msed.c:689: if (resp)return resp;
	ld	a,-5 (ix)
	or	a, a
	jr	Z,00116$
	ld	l,-5 (ix)
	jp	00143$
00116$:
;os_msed.c:690: if (os_cfg & CFG_SEM_EST)est_miracle = 0; //sem save state o jogo nao recebe remendo
	ld	hl,#_os_cfg+0
	bit	1, (hl)
	jr	Z,00118$
	ld	hl,#_est_miracle + 0
	ld	(hl), #0x00
00118$:
;os_msed.c:691: if ((os_cfg & CFG_SEM_PAUSE) && !pause_menu && !cheat_tam)pause_pos = 0; //esse hook so tem o pause
	ld	hl,#_os_cfg+0
	bit	0, (hl)
	jr	Z,00120$
	ld	a,(#_pause_menu + 0)
	or	a, a
	jr	NZ,00120$
	ld	a,(#_cheat_tam + 1)
	ld	hl,#_cheat_tam + 0
	or	a,(hl)
	jr	NZ,00120$
	ld	hl,#_pause_pos + 0
	ld	(hl), #0x00
	ld	hl,#_pause_pos + 1
	ld	(hl), #0x00
00120$:
;os_msed.c:692: if (cheat_fim > pause_fim)pause_fim = cheat_fim;
	ld	hl,#_pause_fim
	ld	a,(hl)
	ld	iy,#_cheat_fim
	sub	a, 0 (iy)
	jr	NC,00126$
	ld	a,(#_cheat_fim + 0)
	ld	iy,#_pause_fim
	ld	0 (iy),a
00126$:
;os_msed.c:695: err_len = file.sec_available / 128;
	ld	hl, (#(_file + 0x000c) + 0)
	ld	e, l
	ld	d, h
	ld	b,#0x07
00219$:
	srl	d
	rr	e
	djnz	00219$
;os_msed.c:696: if ((file.sec_available & 127) != 0)err_len++;
	ld	a,l
	and	a, #0x7F
	jr	Z,00130$
	inc	e
00130$:
;os_msed.c:698: gConsPrint("Apagando...");
	ld	hl,#__str_39
	push	de
	push	hl
	call	_gConsPrint
	pop	af
	call	_gRepaint
	pop	de
;os_msed.c:700: bi_flash_erase(0, err_len);
	ld	d,#0x00
	push	de
	ld	hl,#0x0000
	push	hl
	ld	hl,#0x0000
	push	hl
	call	_bi_flash_erase
	pop	af
	pop	af
;os_msed.c:702: gConsPrint("Escrevendo.");
	ld	hl, #__str_40
	ex	(sp),hl
	call	_gConsPrint
	pop	af
;os_msed.c:703: gRepaint();
	call	_gRepaint
;os_msed.c:704: addr = 0;
	ld	-4 (ix),#0x00
	ld	-3 (ix),#0x00
;os_msed.c:705: if (pause_pos || cheat_fim) {
	ld	a,(#_pause_pos + 1)
	ld	iy,#_pause_pos
	or	a,0 (iy)
	jr	NZ,00133$
	ld	a,(#_cheat_fim + 0)
	or	a, a
	jr	Z,00138$
00133$:
;os_msed.c:706: resp = osPausePass(PASSE_GRAVA);
	ld	a,#0x03
	push	af
	inc	sp
	call	_osPausePass
	inc	sp
;os_msed.c:707: if (resp)return resp;
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00132$
	ld	l,-5 (ix)
	jp	00143$
00132$:
;os_msed.c:708: addr = pause_fim;
	ld	a,(#_pause_fim + 0)
	ld	-4 (ix),a
	ld	-3 (ix),#0x00
;os_msed.c:711: while (file.sec_available) {
00138$:
	ld	hl, (#(_file + 0x000c) + 0)
	ld	a,h
	or	a,l
	jr	Z,00140$
;os_msed.c:712: slen = file.sec_available > 128 ? 128 : file.sec_available;
	ld	a,#0x80
	cp	a, l
	ld	a,#0x00
	sbc	a, h
	jr	NC,00145$
	ld	hl,#0x0080
00145$:
;os_msed.c:713: resp = fat_read((u8*) & addr, slen, ROM);
	ld	e,l
	ld	d,#0x00
	ld	hl,#0x0001
	add	hl,sp
	ld	c, l
	ld	b, h
	xor	a, a
	push	af
	inc	sp
	push	de
	push	bc
	call	_fat_read
	pop	af
	pop	af
	inc	sp
;os_msed.c:714: if (resp)return resp;
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00137$
	ld	l,-5 (ix)
	jr	00143$
00137$:
;os_msed.c:715: gAppendChar((u8) '.');
	ld	a,#0x2E
	push	af
	inc	sp
	call	_gAppendChar
	inc	sp
;os_msed.c:716: gRepaint();
	call	_gRepaint
	jr	00138$
00140$:
;os_msed.c:719: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:720: str_copy(rec->name, rom_inf->file_name);
	ld	hl,(_rom_inf)
	push	hl
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_str_copy
	pop	af
;os_msed.c:721: bi_set_rom_bank(1);
	ld	h,#0x01
	ex	(sp),hl
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
;os_msed.c:722: resp = osLoadSram();
	call	_osLoadSram
;os_msed.c:723: if (resp)return resp;
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00142$
	ld	l,-5 (ix)
	jr	00143$
00142$:
;os_msed.c:725: osSetRomCfg(rec->name);
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_osSetRomCfg
	pop	af
;os_msed.c:730: gRepaint();
	call	_gRepaint
;os_msed.c:733: return 0;
	ld	l,#0x00
00143$:
	ld	sp,ix
	pop	ix
	ret
_osSelectGame_end::
__str_33:
	.db 0x00
__str_34:
	.ascii "!!NAO DESLIGUE!!"
	.db 0x00
__str_35:
	.ascii "-------------------"
	.db 0x00
__str_36:
	.ascii "!NAO DESLIGUE O CONSOLE!"
	.db 0x00
__str_37:
	.ascii "----------------------------"
	.db 0x00
__str_38:
	.ascii ".gg"
	.db 0x00
__str_39:
	.ascii "Apagando..."
	.db 0x00
__str_40:
	.ascii "Escrevendo."
	.db 0x00
;os_msed.c:736: u8 _osSaveSram(FatFullRecord *rec) {
;	---------------------------------
; Function _osSaveSram
; ---------------------------------
__osSaveSram_start::
__osSaveSram:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
;os_msed.c:742: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:743: if (rom_inf->file_name[0] == 0)return 0;
	ld	hl,(_rom_inf)
	ld	a,(hl)
	or	a,a
	jr	NZ,00102$
	ld	l,a
	jp	00118$
00102$:
;os_msed.c:745: bi_set_ram_bank(0);
	xor	a, a
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:746: for (i = 0; i < OS_SAVE_FILE_SIZE; i++) {
	ld	de,#0x0000
	ld	hl,#0x8000
00116$:
;os_msed.c:747: if (*sram_ptr++ != OS_EMPTY_RAM_BYTE)break;
	ld	a,(hl)
	inc	hl
	or	a, a
	jr	NZ,00105$
;os_msed.c:746: for (i = 0; i < OS_SAVE_FILE_SIZE; i++) {
	inc	de
	ld	a,d
	and	a, #0xC0
	jr	Z,00116$
00105$:
;os_msed.c:751: if (i == OS_SAVE_FILE_SIZE)return 0;
	ld	a,e
	or	a, a
	jr	NZ,00107$
	ld	a,d
	sub	a,#0x40
	jr	NZ,00107$
	ld	l,a
	jp	00118$
00107$:
;os_msed.c:753: gConsPrint("Salvando dados da RAM...");
	ld	hl,#__str_41
	push	hl
	call	_gConsPrint
	pop	af
;os_msed.c:754: gRepaint();
	call	_gRepaint
;os_msed.c:756: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:743: if (rom_inf->file_name[0] == 0)return 0;
	ld	de,(_rom_inf)
;os_msed.c:757: fat_make_sync_name(SAVE_DIR, rom_inf->file_name, "srm", rom_inf->sync_name);
	ld	hl,#0x0100
	add	hl,de
	ld	c,l
	ld	b,h
	ld	hl,#__str_42
	push	bc
	ld	bc,#__str_43
	push	bc
	push	de
	push	hl
	call	_fat_make_sync_name
	pop	af
	pop	af
	pop	af
	pop	af
;os_msed.c:760: resp = fat_open_file_by_name(rom_inf->sync_name, rec, OS_SAVE_FILE_SIZE / 512);
	ld	hl,(_rom_inf)
	ld	bc,#0x0100
	add	hl,bc
	ld	bc,#0x0020
	push	bc
	ld	c,4 (ix)
	ld	b,5 (ix)
	push	bc
	push	hl
	call	_fat_open_file_by_name
	pop	af
	pop	af
	pop	af
	ld	-2 (ix),l
	ld	-1 (ix),#0x00
;os_msed.c:762: if (resp == FAT_ERR_PATH_NOT_EXIST) {
	ld	a,-2 (ix)
	sub	a, #0xFA
	jr	NZ,00111$
	ld	a,-1 (ix)
	or	a, a
	jr	NZ,00111$
;os_msed.c:763: resp = fat_make_dir(rec, SAVE_DIR);
	ld	hl,#__str_42
	push	hl
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_fat_make_dir
	pop	af
	pop	af
	ld	-2 (ix),l
;os_msed.c:764: if (resp)return resp;
	ld	-1 (ix), #0x00
	ld	a, #0x00
	or	a,-2 (ix)
	jr	Z,00109$
	ld	l,-2 (ix)
	jr	00118$
00109$:
;os_msed.c:765: resp = fat_open_file_by_name(rom_inf->sync_name, rec, OS_SAVE_FILE_SIZE / 512);
	ld	hl,(_rom_inf)
	ld	bc,#0x0100
	add	hl,bc
	ld	bc,#0x0020
	push	bc
	ld	c,4 (ix)
	ld	b,5 (ix)
	push	bc
	push	hl
	call	_fat_open_file_by_name
	pop	af
	pop	af
	pop	af
	ld	-2 (ix),l
	ld	-1 (ix),#0x00
00111$:
;os_msed.c:767: if (resp)return resp;
	ld	a,-1 (ix)
	or	a,-2 (ix)
	jr	Z,00113$
	ld	l,-2 (ix)
	jr	00118$
00113$:
;os_msed.c:770: bi_set_ram_bank(0);
	xor	a, a
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:771: resp = fat_write_file(sram_ptr, OS_SAVE_FILE_SIZE / 512);
	ld	hl,#0x0020
	push	hl
	ld	hl,#0x8000
	push	hl
	call	_fat_write_file
	pop	af
	pop	af
	ld	-2 (ix),l
;os_msed.c:772: if (resp)return resp;
	ld	-1 (ix), #0x00
	ld	a, #0x00
	or	a,-2 (ix)
	jr	Z,00115$
	ld	l,-2 (ix)
	jr	00118$
00115$:
;os_msed.c:775: return 0;
	ld	l,#0x00
00118$:
	pop	af
	pop	ix
	ret
__osSaveSram_end::
__str_41:
	.ascii "Salvando dados da RAM..."
	.db 0x00
__str_42:
	.ascii "/SAVE"
	.db 0x00
__str_43:
	.ascii "srm"
	.db 0x00
;os_msed.c:778: u8 osSaveSram() {
;	---------------------------------
; Function osSaveSram
; ---------------------------------
_osSaveSram_start::
_osSaveSram:
;os_msed.c:781: FatFullRecord *rec = (FatFullRecord *) osMallocRam(sizeof (FatFullRecord));
	ld	hl,#0x00E5
	push	hl
	call	_osMallocRam
;os_msed.c:782: resp = _osSaveSram(rec);
	ex	(sp),hl
	call	__osSaveSram
;os_msed.c:783: osReleaseRam(sizeof (FatFullRecord));
	ex	(sp),hl
	ld	bc,#0x00E5
	push	bc
	call	_osReleaseRam
	ld	h,#0x01
	ex	(sp),hl
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	pop	hl
;os_msed.c:786: return resp;
	ret
_osSaveSram_end::
;os_msed.c:789: u8 _osLoadSram(FatFullRecord *rec) {
;	---------------------------------
; Function _osLoadSram
; ---------------------------------
__osLoadSram_start::
__osLoadSram:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
;os_msed.c:794: osCLeanGameSram();
	push	de
	call	_osCLeanGameSram
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
	pop	de
;os_msed.c:798: fat_make_sync_name(SAVE_DIR, rom_inf->file_name, "srm", rom_inf->sync_name);
	ld	bc,(_rom_inf)
	ld	iy,#0x0100
	add	iy, bc
	push	de
	push	iy
	ld	hl,#__str_45
	push	hl
	push	bc
	ld	hl,#__str_44
	push	hl
	call	_fat_make_sync_name
	pop	af
	pop	af
	pop	af
	pop	af
	pop	de
;os_msed.c:801: resp = fat_open_file_by_name(rom_inf->sync_name, rec, 0);
	ld	hl,(_rom_inf)
	ld	bc,#0x0100
	add	hl,bc
	push	de
	ld	bc,#0x0000
	push	bc
	ld	c,4 (ix)
	ld	b,5 (ix)
	push	bc
	push	hl
	call	_fat_open_file_by_name
	pop	af
	pop	af
	pop	af
	pop	de
	ld	e,l
	ld	d,#0x00
;os_msed.c:802: if (resp == FAT_ERR_NOT_EXIST)return 0;
	ld	a,e
	sub	a,#0xF0
	jr	NZ,00102$
	or	a,d
	jr	NZ,00102$
	ld	l,a
	jr	00109$
00102$:
;os_msed.c:803: if (resp)return resp;
	ld	a,d
	or	a,e
	jr	Z,00104$
	ld	l,e
	jr	00109$
00104$:
;os_msed.c:805: gConsPrint("Load save RAM...");
	ld	hl,#__str_46
	push	de
	push	hl
	call	_gConsPrint
	pop	af
	call	_gRepaint
	pop	de
;os_msed.c:808: size = OS_SAVE_FILE_SIZE / 512;
	ld	-4 (ix),#0x20
	xor	a, a
	ld	-3 (ix),a
	ld	-2 (ix),a
	ld	-1 (ix),a
;os_msed.c:809: if (size > file.sec_available)size = file.sec_available;
	ld	hl, (#_file + 12)
	ld	bc,#0x0000
	ld	a,l
	sub	a, #0x20
	ld	a,h
	sbc	a, #0x00
	ld	a,b
	sbc	a, #0x00
	ld	a,c
	sbc	a, #0x00
	jr	NC,00106$
	ld	-4 (ix),l
	ld	-3 (ix),h
	ld	-2 (ix),b
	ld	-1 (ix),c
00106$:
;os_msed.c:811: bi_set_ram_bank(0);
	push	de
	xor	a, a
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
	pop	de
;os_msed.c:812: resp = fat_read((void *) 0x8000, size, RAM);
	pop	bc
	push	bc
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	push	bc
	ld	hl,#0x8000
	push	hl
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	de
	ld	e,l
;os_msed.c:813: if (resp)return resp;
	ld	a, #0x00
	or	a,e
	jr	Z,00108$
	ld	l,e
	jr	00109$
00108$:
;os_msed.c:815: return 0;
	ld	l,#0x00
00109$:
	ld	sp,ix
	pop	ix
	ret
__osLoadSram_end::
__str_44:
	.ascii "/SAVE"
	.db 0x00
__str_45:
	.ascii "srm"
	.db 0x00
__str_46:
	.ascii "Load save RAM..."
	.db 0x00
;os_msed.c:818: u8 osLoadSram() {
;	---------------------------------
; Function osLoadSram
; ---------------------------------
_osLoadSram_start::
_osLoadSram:
;os_msed.c:821: FatFullRecord *rec = (FatFullRecord *) osMallocRam(sizeof (FatFullRecord));
	ld	hl,#0x00E5
	push	hl
	call	_osMallocRam
;os_msed.c:822: resp = _osLoadSram(rec);
	ex	(sp),hl
	call	__osLoadSram
;os_msed.c:823: osReleaseRam(sizeof (FatFullRecord));
	ex	(sp),hl
	ld	bc,#0x00E5
	push	bc
	call	_osReleaseRam
	ld	h,#0x01
	ex	(sp),hl
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	pop	hl
;os_msed.c:825: return resp;
	ret
_osLoadSram_end::
;os_msed.c:828: void osCLeanGameSram() {
;	---------------------------------
; Function osCLeanGameSram
; ---------------------------------
_osCLeanGameSram_start::
_osCLeanGameSram:
;os_msed.c:833: bi_set_ram_bank(0);
	xor	a, a
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:834: for (i = 0; i < OS_SAVE_FILE_SIZE; i++)*sram_ptr++ = OS_EMPTY_RAM_BYTE;
	ld	de,#0x8000
	ld	bc,#0x4000
00104$:
	xor	a, a
	ld	(de),a
	inc	de
	dec	bc
	ld	a,b
	or	a,c
	jr	NZ,00104$
;os_msed.c:835: bi_set_rom_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	ret
_osCLeanGameSram_end::
;os_msed.c:838: u8 osSaveRamMenu(FatFullRecord *rec) {
;	---------------------------------
; Function osSaveRamMenu
; ---------------------------------
_osSaveRamMenu_start::
_osSaveRamMenu:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-10
	add	hl,sp
	ld	sp,hl
;os_msed.c:841: const u8 * sram_menu_str[] = {
	ld	hl,#0x0000
	add	hl,sp
	ld	c,l
	ld	b,h
	ld	(hl),#<(__str_47)
	inc	hl
	ld	(hl),#>(__str_47)
	push	bc
	pop	iy
	inc	iy
	inc	iy
	ld	0 (iy),#<(__str_48)
	ld	1 (iy),#>(__str_48)
	ld	iy,#0x0004
	add	iy, bc
	ld	0 (iy),#<(__str_49)
	ld	1 (iy),#>(__str_49)
	ld	iy,#0x0006
	add	iy, bc
	ld	0 (iy),#<(__str_50)
	ld	1 (iy),#>(__str_50)
	ld	hl,#0x0008
	add	hl,bc
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
;os_msed.c:844: resp = guiDrawMenu(sram_menu_str, 0);
	push	de
	ld	hl,#0x0000
	push	hl
	push	bc
	call	_guiDrawMenu
	pop	af
	pop	af
	pop	de
	ld	d,l
;os_msed.c:846: if (resp == 0) {
	ld	a,d
;os_msed.c:847: return 0;
	or	a,a
	jr	NZ,00107$
	ld	l,a
	jr	00109$
00107$:
;os_msed.c:848: } else if (resp == 1) {
	ld	a,d
	dec	a
	jr	NZ,00104$
;os_msed.c:849: resp = osFileToSram(rec);
	push	de
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_osFileToSram
	pop	af
	pop	de
;os_msed.c:850: return resp;
	jr	00109$
00104$:
;os_msed.c:851: } else if (resp == 2) {
	ld	a,d
	sub	a, #0x02
	jr	NZ,00108$
;os_msed.c:852: resp = osSramToFile(rec);
	push	de
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_osSramToFile
	pop	af
	pop	de
;os_msed.c:853: return resp;
	jr	00109$
00108$:
;os_msed.c:855: return 0;
	ld	l,#0x00
00109$:
	ld	sp,ix
	pop	ix
	ret
_osSaveRamMenu_end::
__str_47:
	.ascii "File Menu"
	.db 0x00
__str_48:
	.ascii "Cancel"
	.db 0x00
__str_49:
	.ascii "Copy File To SRAM"
	.db 0x00
__str_50:
	.ascii "Copy SRAM To File"
	.db 0x00
;os_msed.c:858: u8 osFileToSram(FatFullRecord *rec) {
;	---------------------------------
; Function osFileToSram
; ---------------------------------
_osFileToSram_start::
_osFileToSram:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
;os_msed.c:863: resp = fat_open_file(rec, 0);
	push	de
	ld	hl,#0x0000
	push	hl
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_fat_open_file
	pop	af
	pop	af
	pop	de
	ld	e,l
	ld	d,#0x00
;os_msed.c:864: if (resp)return resp;
	ld	a,d
	or	a,e
	jr	Z,00102$
	ld	l,e
	jp	00109$
00102$:
;os_msed.c:866: len = rec->size / 512;
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	bc, #0x00E0
	add	hl, bc
	ld	a,(hl)
	ld	-4 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-3 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-2 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-1 (ix),a
	push	af
	ld	c,-4 (ix)
	ld	b,-3 (ix)
	ld	h,-2 (ix)
	ld	l,-1 (ix)
	pop	af
	ld	a,#0x09
00123$:
	srl	l
	rr	h
	rr	b
	rr	c
	dec	a
	jr	NZ,00123$
;os_msed.c:867: if (rec->size % 512 != 0)len++;
	ld	a,-4 (ix)
	or	a, a
	jr	NZ,00125$
	bit	0, -3 (ix)
	jr	Z,00104$
00125$:
	inc	bc
00104$:
;os_msed.c:868: if (len > OS_SAVE_FILE_SIZE / 512)len = OS_SAVE_FILE_SIZE / 512;
	ld	a,#0x20
	cp	a, c
	ld	a,#0x00
	sbc	a, b
	jr	NC,00106$
	ld	bc,#0x0020
00106$:
;os_msed.c:870: bi_set_ram_bank(0);
	push	bc
	push	de
	xor	a, a
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
	pop	de
	pop	bc
;os_msed.c:871: resp = fat_read((u8 *) 0x8000, len, RAM);
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	push	bc
	ld	hl,#0x8000
	push	hl
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	de
	ld	e,l
	ld	d,#0x00
;os_msed.c:872: bi_set_rom_bank(1);
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
	pop	de
;os_msed.c:873: if (resp)return resp;
	ld	a,d
	or	a,e
	jr	Z,00108$
	ld	l,e
	jr	00109$
00108$:
;os_msed.c:875: return 0;
	ld	l,#0x00
00109$:
	ld	sp,ix
	pop	ix
	ret
_osFileToSram_end::
;os_msed.c:878: u8 osSramToFile(FatFullRecord *rec) {
;	---------------------------------
; Function osSramToFile
; ---------------------------------
_osSramToFile_start::
_osSramToFile:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	push	af
;os_msed.c:884: if (rec->size < OS_SAVE_FILE_SIZE) {
	ld	e,4 (ix)
	ld	d,5 (ix)
	ld	l, e
	ld	h, d
	ld	bc, #0x00E0
	add	hl, bc
	ld	a,(hl)
	ld	-4 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-3 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-2 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-1 (ix),a
	ld	a,-3 (ix)
	and	a, #0xC0
	jr	NZ,00104$
	ld	a,-2 (ix)
	or	a, a
	jr	NZ,00104$
	ld	a,-1 (ix)
	or	a, a
	jr	NZ,00104$
;os_msed.c:885: len = rec->size / 512;
	push	af
	ld	c,-4 (ix)
	ld	b,-3 (ix)
	ld	h,-2 (ix)
	ld	l,-1 (ix)
	pop	af
	ld	a,#0x09
00126$:
	srl	l
	rr	h
	rr	b
	rr	c
	dec	a
	jr	NZ,00126$
;os_msed.c:886: if (rec->size % 512 != 0)len++;
	ld	a,-4 (ix)
	or	a, a
	jr	NZ,00128$
	bit	0, -3 (ix)
	jr	Z,00105$
00128$:
	inc	bc
	jr	00105$
00104$:
;os_msed.c:888: len = OS_SAVE_FILE_SIZE / 512;
	ld	bc,#0x0020
00105$:
;os_msed.c:891: resp = fat_open_file(rec, len);
	push	bc
	push	bc
	push	de
	call	_fat_open_file
	pop	af
	pop	af
	pop	bc
	ld	-6 (ix),l
;os_msed.c:892: if (resp)return resp;
	ld	-5 (ix), #0x00
	ld	a, #0x00
	or	a,-6 (ix)
	jr	Z,00107$
	ld	l,-6 (ix)
	jr	00110$
00107$:
;os_msed.c:894: bi_set_ram_bank(0);
	push	bc
	xor	a, a
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
	ld	hl,#0x8000
	push	hl
	call	_fat_write_file
	pop	af
	pop	af
	ld	-6 (ix),l
	ld	-5 (ix),#0x00
;os_msed.c:896: bi_set_rom_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
;os_msed.c:897: if (resp)return resp;
	ld	a,-5 (ix)
	or	a,-6 (ix)
	jr	Z,00109$
	ld	l,-6 (ix)
	jr	00110$
00109$:
;os_msed.c:899: return 0;
	ld	l,#0x00
00110$:
	ld	sp,ix
	pop	ix
	ret
_osSramToFile_end::
;os_msed.c:902: u8 osUpdateMenu(FatFullRecord *rec) {
;	---------------------------------
; Function osUpdateMenu
; ---------------------------------
_osUpdateMenu_start::
_osUpdateMenu:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	push	af
	push	af
;os_msed.c:905: const u8 * menu_str[] = {
	ld	hl,#0x0000
	add	hl,sp
	ld	e,l
	ld	d,h
	ld	(hl),#<(__str_51)
	inc	hl
	ld	(hl),#>(__str_51)
	ld	l, e
	ld	h, d
	inc	hl
	inc	hl
	ld	bc,#__str_52
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0004
	add	hl,de
	ld	bc,#__str_53
	ld	(hl),c
	inc	hl
	ld	(hl),b
	ld	hl,#0x0006
	add	hl,de
	xor	a, a
	ld	(hl), a
	inc	hl
	ld	(hl), a
;os_msed.c:908: resp = guiDrawMenu(menu_str, 0);
	ld	hl,#0x0000
	push	hl
	push	de
	call	_guiDrawMenu
	pop	af
	pop	af
;os_msed.c:910: if (resp == 1)return osUpdate(rec);
	dec	l
	jr	NZ,00102$
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_osUpdate
	pop	af
	jr	00103$
00102$:
;os_msed.c:912: return 0;
	ld	l,#0x00
00103$:
	ld	sp,ix
	pop	ix
	ret
_osUpdateMenu_end::
__str_51:
	.ascii "Menu de arquivos"
	.db 0x00
__str_52:
	.ascii "Cancelar"
	.db 0x00
__str_53:
	.ascii "Atualizar firmware"
	.db 0x00
;os_msed.c:915: u8 osUpdate(FatFullRecord *rec) {
;	---------------------------------
; Function osUpdate
; ---------------------------------
_osUpdate_start::
_osUpdate:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	dec	sp
;os_msed.c:922: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:923: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
;os_msed.c:924: gDrawStringCx("!NAO DESLIGUE O CONSOLE!", 11);
	ld	de,#__str_54
	ld	a,#0x0B
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;os_msed.c:925: gRepaint();
	call	_gRepaint
;os_msed.c:927: if (rec->size != 0x8000)return ERR_OS_SIZE;
	ld	c,4 (ix)
	ld	b,5 (ix)
	ld	l, c
	ld	h, b
	ld	de, #0x00E0
	add	hl, de
	ld	d,(hl)
	inc	hl
	ld	e,(hl)
	inc	hl
	inc	hl
	ld	a,(hl)
	dec	hl
	ld	h,(hl)
	ld	l,a
	ld	a,d
	or	a, a
	jr	NZ,00133$
	ld	a,e
	sub	a,#0x80
	jr	NZ,00133$
	or	a,h
	jr	NZ,00133$
	or	a,l
	jr	Z,00102$
00133$:
	ld	l,#0x37
	jp	00113$
00102$:
;os_msed.c:929: resp = fat_open_file(rec, 0);
	push	bc
	ld	hl,#0x0000
	push	hl
	push	bc
	call	_fat_open_file
	pop	af
	pop	af
	pop	bc
;os_msed.c:930: if (resp)return resp;
	ld	-1 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00104$
	ld	l,-1 (ix)
	jp	00113$
00104$:
;os_msed.c:932: buff = osMallocRam(512);
	push	bc
	ld	hl,#0x0200
	push	hl
	call	_osMallocRam
	pop	af
	pop	bc
	ex	de,hl
;os_msed.c:933: resp = fat_read(buff, 1, RAM);
	push	bc
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	ld	hl,#0x0001
	push	hl
	push	de
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	de
	pop	bc
	ld	-1 (ix),l
;os_msed.c:934: edos = str_cmp_len(&buff[0x80], "EDOS", 4);
	ld	hl,#0x0080
	add	hl,de
	ex	de,hl
	push	bc
	ld	a,#0x04
	push	af
	inc	sp
	ld	hl,#__str_55
	push	hl
	push	de
	call	_str_cmp_len
	pop	af
	pop	af
	inc	sp
	pop	bc
;os_msed.c:935: osReleaseRam(512);
	push	hl
	push	bc
	ld	de,#0x0200
	push	de
	call	_osReleaseRam
	pop	af
	pop	bc
	pop	hl
;os_msed.c:936: if (resp)return resp;
	ld	a,-1 (ix)
	or	a, a
	jr	Z,00106$
	ld	l,-1 (ix)
	jr	00113$
00106$:
;os_msed.c:937: if (!edos)return ERR_OS_FILE;
	ld	a,l
	or	a, a
	jr	NZ,00108$
	ld	l,#0x38
	jr	00113$
00108$:
;os_msed.c:939: resp = fat_open_file(rec, 0);
	ld	hl,#0x0000
	push	hl
	push	bc
	call	_fat_open_file
	pop	af
	pop	af
;os_msed.c:940: if (resp)return resp;
	ld	-1 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00110$
	ld	l,-1 (ix)
	jr	00113$
00110$:
;os_msed.c:942: bi_flash_erase(0x10000, 1);
	ld	hl,#0x0001
	push	hl
	ld	hl,#0x0001
	push	hl
	ld	hl,#0x0000
	push	hl
	call	_bi_flash_erase
	pop	af
	pop	af
	pop	af
;os_msed.c:944: addr = 128;
	ld	hl,#0x0080
	ex	(sp), hl
;os_msed.c:945: resp = fat_read((u8*) & addr, 64, ROM);
	ld	hl,#0x0000
	add	hl,sp
	ex	de,hl
	xor	a, a
	push	af
	inc	sp
	ld	hl,#0x0040
	push	hl
	push	de
	call	_fat_read
	pop	af
	pop	af
	inc	sp
;os_msed.c:946: if (resp)return resp;
	ld	-1 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00112$
	ld	l,-1 (ix)
	jr	00113$
00112$:
;os_msed.c:948: bi_install_os();
	call	_bi_install_os
;os_msed.c:951: return 0;
	ld	l,#0x00
00113$:
	ld	sp,ix
	pop	ix
	ret
_osUpdate_end::
__str_54:
	.ascii "!NAO DESLIGUE O CONSOLE!"
	.db 0x00
__str_55:
	.ascii "EDOS"
	.db 0x00
;os_msed.c:954: void osSelectGameUsb() {
;	---------------------------------
; Function osSelectGameUsb
; ---------------------------------
_osSelectGameUsb_start::
_osSelectGameUsb:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	dec	sp
;os_msed.c:959: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
;os_msed.c:960: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:961: gSetXY(0, 2);
	ld	hl,#0x0200
	push	hl
	call	_gSetXY
;os_msed.c:962: gConsPrint("USB loading...");
	ld	hl, #__str_56
	ex	(sp),hl
	call	_gConsPrint
	pop	af
;os_msed.c:963: gRepaint();
	call	_gRepaint
;os_msed.c:964: wr_len = bi_usb_rd_byte();
	call	_bi_usb_rd_byte
;os_msed.c:965: if (wr_len > 16 || wr_len == 0)return;
	ld	a,#0x10
	sub	a, l
	jp	C,00107$
	ld	a,l
	or	a, a
	jp	Z,00107$
;os_msed.c:970: gConsPrint("Flash Erase...");
	ld	de,#__str_57
	push	hl
	push	de
	call	_gConsPrint
	pop	af
	call	_gRepaint
	pop	hl
;os_msed.c:973: bi_flash_erase(0, wr_len);
	ld	e,l
	ld	d,#0x00
	push	hl
	push	de
	ld	hl,#0x0000
	push	hl
	ld	hl,#0x0000
	push	hl
	call	_bi_flash_erase
	pop	af
	pop	af
	ld	h,#0x6B
	ex	(sp),hl
	inc	sp
	call	_bi_usb_wr_byte
	inc	sp
	pop	hl
;os_msed.c:976: gConsPrint("Copy ROM.");
	ld	de,#__str_58
	push	hl
	push	de
	call	_gConsPrint
	pop	af
	call	_gRepaint
	pop	hl
;os_msed.c:979: addr = 0;
	ld	-3 (ix),#0x00
	ld	-2 (ix),#0x00
;os_msed.c:980: while (wr_len) {
	ld	-1 (ix),l
00104$:
	ld	a,-1 (ix)
	or	a, a
	jr	Z,00106$
;os_msed.c:982: bi_usb_to_rom(&addr, 64);
	ld	hl,#0x0000
	add	hl,sp
	ld	bc,#0x0040
	push	bc
	push	hl
	call	_bi_usb_to_rom
	pop	af
;os_msed.c:983: bi_usb_wr_byte((u8) 'k');
	ld	h,#0x6B
	ex	(sp),hl
	inc	sp
	call	_bi_usb_wr_byte
	inc	sp
;os_msed.c:984: addr += 64;
	ld	a,-3 (ix)
	add	a, #0x40
	ld	-3 (ix),a
	ld	a,-2 (ix)
	adc	a, #0x00
	ld	-2 (ix),a
;os_msed.c:985: bi_usb_to_rom(&addr, 64);
	ld	hl,#0x0000
	add	hl,sp
	ld	bc,#0x0040
	push	bc
	push	hl
	call	_bi_usb_to_rom
	pop	af
;os_msed.c:986: bi_usb_wr_byte((u8) 'k');
	ld	h,#0x6B
	ex	(sp),hl
	inc	sp
	call	_bi_usb_wr_byte
	inc	sp
;os_msed.c:987: addr += 64;
	ld	a,-3 (ix)
	add	a, #0x40
	ld	-3 (ix),a
	ld	a,-2 (ix)
	adc	a, #0x00
	ld	-2 (ix),a
;os_msed.c:989: wr_len--;
	dec	-1 (ix)
;os_msed.c:990: gAppendChar((u8) '.');
	ld	a,#0x2E
	push	af
	inc	sp
	call	_gAppendChar
	inc	sp
;os_msed.c:991: gRepaint();
	call	_gRepaint
	jr	00104$
00106$:
;os_msed.c:994: bi_set_ram_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_ram_bank
	inc	sp
;os_msed.c:995: str_copy("usb-game-savedata.sms", rom_inf->file_name);
	ld	hl,(_rom_inf)
	ld	de,#__str_59
	push	hl
	push	de
	call	_str_copy
	pop	af
	pop	af
;os_msed.c:996: rom_inf->run_cfg = 0;
	ld	hl,(_rom_inf)
	ld	bc,#0x0200
	add	hl,bc
	ld	(hl),#0x00
;os_msed.c:997: bi_set_rom_bank(1);
	ld	a,#0x01
	push	af
	inc	sp
	call	_bi_set_rom_bank
	inc	sp
;os_msed.c:998: osLoadSram();
	call	_osLoadSram
00107$:
	ld	sp,ix
	pop	ix
	ret
_osSelectGameUsb_end::
__str_56:
	.ascii "USB loading..."
	.db 0x00
__str_57:
	.ascii "Flash Erase..."
	.db 0x00
__str_58:
	.ascii "Copy ROM."
	.db 0x00
__str_59:
	.ascii "usb-game-savedata.sms"
	.db 0x00
;os_msed.c:1021: void osUpdateUsb() {
;	---------------------------------
; Function osUpdateUsb
; ---------------------------------
_osUpdateUsb_start::
_osUpdateUsb:
	push	af
;os_msed.c:1024: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
;os_msed.c:1025: gCleanScreen();
	call	_gCleanScreen
;os_msed.c:1026: gSetXY(0, 2);
	ld	hl,#0x0200
	push	hl
	call	_gSetXY
;os_msed.c:1027: gConsPrint("USB loading...");
	ld	hl, #__str_60
	ex	(sp),hl
	call	_gConsPrint
	pop	af
;os_msed.c:1028: gRepaint();
	call	_gRepaint
;os_msed.c:1031: bi_flash_erase(0x10000, 1);
	ld	hl,#0x0001
	push	hl
	ld	hl,#0x0001
	push	hl
	ld	hl,#0x0000
	push	hl
	call	_bi_flash_erase
	pop	af
	pop	af
;os_msed.c:1032: bi_usb_wr_byte((u8) 'k');
	ld	h,#0x6B
	ex	(sp),hl
	inc	sp
	call	_bi_usb_wr_byte
	inc	sp
;os_msed.c:1033: addr = 128;
	ld	hl,#0x0080
	ex	(sp), hl
;os_msed.c:1034: bi_usb_to_rom(&addr, 64);
	ld	hl,#0x0000
	add	hl,sp
	ld	bc,#0x0040
	push	bc
	push	hl
	call	_bi_usb_to_rom
	pop	af
;os_msed.c:1035: bi_usb_wr_byte((u8) 'k');
	ld	h,#0x6B
	ex	(sp),hl
	inc	sp
	call	_bi_usb_wr_byte
	inc	sp
;os_msed.c:1036: bi_install_os();
	call	_bi_install_os
	pop	af
	ret
_osUpdateUsb_end::
__str_60:
	.ascii "USB loading..."
	.db 0x00
	.area _CODE
	.area _INITIALIZER
	.area _CABS (ABS)
