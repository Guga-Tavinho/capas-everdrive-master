;--------------------------------------------------------
; File Created by SDCC : free open source ANSI-C Compiler
; Version 3.3.0 #8604 (May 11 2013) (MINGW64)
; This file was generated Mon Dec 28 01:16:13 2026
;--------------------------------------------------------
	.module sys_sms
	.optsdcc -mz80
	
;--------------------------------------------------------
; Public variables in this module
;--------------------------------------------------------
	.globl _sys_joy_read
	.globl _g_vdp_init
	.globl _g_set_vdp_reg
	.globl _g_vram_wr
	.globl _g_set_pal
	.globl _bi_is_gg_cart
	.globl _str_eq_ncase
	.globl _str_extension
	.globl _str_length
	.globl _sysMemSet
	.globl _gDrawStringMl
	.globl _gAppendNum
	.globl _gAppendHex8
	.globl _gDrawStringCx
	.globl _gDrawString
	.globl _gRepaint
	.globl _gVsync
	.globl _osReleaseRam
	.globl _osMallocRam
	.globl _osUsbListener
	.globl _fat_read
	.globl _fat_open_file
	.globl _fat_get_full_record
	.globl _cover_miss
	.globl _cover_loaded_h
	.globl _cover_loaded_w
	.globl _cover_name
	.globl _gfx_buff
	.globl _g_cons_border
	.globl _g_current_pal
	.globl _g_ptr
	.globl _SYS_BR_ROWS
	.globl _pal_sg
	.globl _pal_gg
	.globl _pal_sms
	.globl _sysInit
	.globl _gSetSGpal
	.globl _sysJoyWait
	.globl _sysJoyRead
	.globl _gSetFont
	.globl _gCleanScreen
	.globl _gFillRect
	.globl _gAppendString
	.globl _gConsPrint
	.globl _gSetXY
	.globl _gMoveXY
	.globl _gAppendChar
	.globl _guiPrintError
	.globl _guiDrawBrowser
	.globl _guiDrawCover
	.globl _guiMakeCoverName
	.globl _guiFindCover
	.globl _guiLoadCover
	.globl _guiClearCover
	.globl _guiPutCoverMap
	.globl _guiResetCoverCache
	.globl _guiGetCoverMiss
	.globl _guiSetCoverMiss
	.globl _guiDrawMenu
	.globl _guiDrawForm
	.globl _guiGetMaxRows
	.globl _gScreenW
	.globl _gScreenH
	.globl _gSetPal
	.globl _gAppendStringMl
;--------------------------------------------------------
; special function registers
;--------------------------------------------------------
;--------------------------------------------------------
; ram data
;--------------------------------------------------------
	.area _DATA
_SYS_BR_ROWS::
	.ds 1
_g_ptr::
	.ds 2
_g_current_pal::
	.ds 2
_g_cons_border::
	.ds 1
_gfx_buff::
	.ds 1792
_cover_name::
	.ds 212
_cover_loaded_w::
	.ds 1
_cover_loaded_h::
	.ds 1
_cover_miss::
	.ds 64
_sysJoyRead_joy_ctr_1_91:
	.ds 1
_guiDrawBrowser_old_selector_1_119:
	.ds 2
_guiDrawCover_old_selector_1_131:
	.ds 2
_guiDrawCover_old_valid_1_131:
	.ds 1
_guiDrawCover_old_found_1_131:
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
;sys_sms.c:146: void sysInit() {
;	---------------------------------
; Function sysInit
; ---------------------------------
_sysInit_start::
_sysInit:
;sys_sms.c:148: g_current_pal = 0;
	ld	hl,#_g_current_pal + 0
	ld	(hl), #0x00
	ld	hl,#_g_current_pal + 1
	ld	(hl), #0x00
;sys_sms.c:149: g_vdp_init();
	call	_g_vdp_init
;sys_sms.c:152: if (bi_is_gg_cart()) {
	call	_bi_is_gg_cart
	ld	a,l
	or	a, a
	jr	Z,00102$
;sys_sms.c:153: SYS_BR_ROWS = 13;
	ld	hl,#_SYS_BR_ROWS + 0
	ld	(hl), #0x0D
;sys_sms.c:154: g_cons_border = 6;
	ld	hl,#_g_cons_border + 0
	ld	(hl), #0x06
;sys_sms.c:155: g_set_pal(pal_gg, 0, 64);
	ld	de,#_pal_gg
	ld	hl,#0x4000
	push	hl
	push	de
	call	_g_set_pal
	pop	af
	pop	af
	jr	00103$
00102$:
;sys_sms.c:157: g_cons_border = 2;
	ld	hl,#_g_cons_border + 0
	ld	(hl), #0x02
;sys_sms.c:158: SYS_BR_ROWS = 18;
	ld	hl,#_SYS_BR_ROWS + 0
	ld	(hl), #0x12
;sys_sms.c:159: g_set_pal(pal_sms, 0, 32);
	ld	de,#_pal_sms
	ld	hl,#0x2000
	push	hl
	push	de
	call	_g_set_pal
	pop	af
	pop	af
00103$:
;sys_sms.c:162: gCleanScreen();
	call	_gCleanScreen
;sys_sms.c:163: gRepaint();
	call	_gRepaint
;sys_sms.c:165: g_set_vdp_reg(VDP_REG_SPRITE_PAT, 0);
	ld	hl,#0x0006
	push	hl
	call	_g_set_vdp_reg
;sys_sms.c:166: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl, #0x4001
	ex	(sp),hl
	call	_g_set_vdp_reg
	pop	af
	ret
_sysInit_end::
_pal_sms:
	.db #0x00	; 0
	.db #0x3F	; 63
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x15	; 21
	.db #0x00	; 0
	.db #0x0A	; 10
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x15	; 21
	.db #0x3F	; 63
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x0A	; 10
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
_pal_gg:
	.dw #0x0000
	.dw #0x0FFF
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0666
	.dw #0x0000
	.dw #0x00CC
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0666
	.dw #0x0FFF
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x00CC
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
	.dw #0x0000
_pal_sg:
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x00	; 0
	.db #0x08	; 8
	.db #0x0C	; 12
	.db #0x20	; 32
	.db #0x30	; 48	'0'
	.db #0x02	; 2
	.db #0x3C	; 60
	.db #0x02	; 2
	.db #0x03	; 3
	.db #0x0A	; 10
	.db #0x0F	; 15
	.db #0x08	; 8
	.db #0x33	; 51	'3'
	.db #0x2A	; 42
	.db #0x3F	; 63
;sys_sms.c:170: void gSetSGpal() {
;	---------------------------------
; Function gSetSGpal
; ---------------------------------
_gSetSGpal_start::
_gSetSGpal:
;sys_sms.c:172: g_set_pal(pal_sg, 0, 64);
	ld	de,#_pal_sg
	ld	hl,#0x4000
	push	hl
	push	de
	call	_g_set_pal
	pop	af
	pop	af
	ret
_gSetSGpal_end::
;sys_sms.c:175: void sysJoyWait() {
;	---------------------------------
; Function sysJoyWait
; ---------------------------------
_sysJoyWait_start::
_sysJoyWait:
;sys_sms.c:177: while (sysJoyRead() != 0);
00101$:
	call	_sysJoyRead
	ld	a,h
	or	a,l
	jr	NZ,00101$
;sys_sms.c:178: while (sysJoyRead() == 0);
00104$:
	call	_sysJoyRead
	ld	a,h
	or	a,l
	jr	Z,00104$
	ret
_sysJoyWait_end::
;sys_sms.c:184: u16 sysJoyRead() {
;	---------------------------------
; Function sysJoyRead
; ---------------------------------
_sysJoyRead_start::
_sysJoyRead:
;sys_sms.c:194: osUsbListener();
	call	_osUsbListener
;sys_sms.c:195: if (joy_ctr < JOY_DELAY - 2)gVsync();
	ld	a,(#_sysJoyRead_joy_ctr_1_91 + 0)
	sub	a, #0x0E
	jr	NC,00102$
	call	_gVsync
00102$:
;sys_sms.c:198: joy = sys_joy_read();
	call	_sys_joy_read
	ld	iy,#_joy
	ld	0 (iy),l
	ld	hl,#_joy + 1
	ld	(hl), #0x00
;sys_sms.c:201: if (joy != 0 && (joy & (JOY_L | JOY_R | JOY_U | JOY_D)) != 0) {
	ld	a,(#_joy + 1)
	ld	hl,#_joy + 0
	or	a,(hl)
	jr	Z,00104$
	ld	a,(#_joy + 0)
	and	a, #0x0F
	jr	Z,00104$
;sys_sms.c:202: joy_ctr++;
	ld	hl, #_sysJoyRead_joy_ctr_1_91+0
	inc	(hl)
	jr	00105$
00104$:
;sys_sms.c:204: joy_ctr = 0;
	ld	hl,#_sysJoyRead_joy_ctr_1_91 + 0
	ld	(hl), #0x00
00105$:
;sys_sms.c:206: if (joy_ctr > JOY_DELAY) {
	ld	a,#0x10
	ld	iy,#_sysJoyRead_joy_ctr_1_91
	sub	a, 0 (iy)
	jr	NC,00108$
;sys_sms.c:207: joy_ctr -= 2;
	ld	hl, #_sysJoyRead_joy_ctr_1_91+0
	dec	(hl)
	ld	hl, #_sysJoyRead_joy_ctr_1_91+0
	dec	(hl)
;sys_sms.c:208: joy = 0;
	ld	hl,#_joy + 0
	ld	(hl), #0x00
	ld	hl,#_joy + 1
	ld	(hl), #0x00
00108$:
;sys_sms.c:215: return joy;
	ld	hl,(_joy)
	ret
_sysJoyRead_end::
;sys_sms.c:218: void gSetFont(u8 *ptr) {
;	---------------------------------
; Function gSetFont
; ---------------------------------
_gSetFont_start::
_gSetFont:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-70
	add	hl,sp
	ld	sp,hl
;sys_sms.c:225: g_set_vdp_reg(VDP_REG_MODE2, 0);
	ld	hl,#0x0001
	push	hl
	call	_g_set_vdp_reg
	pop	af
;sys_sms.c:227: for (i = 0; i < 64; i++)buff[i] = 0;
	ld	hl,#0x0002
	add	hl,sp
	ex	de,hl
	ld	bc,#0x0000
00104$:
	ld	l, e
	ld	h, d
	add	hl,bc
	ld	(hl),#0x00
	inc	bc
	ld	a,c
	sub	a, #0x40
	ld	a,b
	sbc	a, #0x00
	jr	C,00104$
;sys_sms.c:228: g_vram_wr(buff, 0, 64);
	ld	l, e
	ld	h, d
	push	de
	ld	bc,#0x0040
	push	bc
	ld	bc,#0x0000
	push	bc
	push	hl
	call	_g_vram_wr
	pop	af
	pop	af
	pop	af
	pop	de
;sys_sms.c:231: ptr2 = ptr;
	ld	l,4 (ix)
	ld	h,5 (ix)
;sys_sms.c:232: for (i = 0; i < 4096; i += 64) {
	ld	-4 (ix),e
	ld	-3 (ix),d
	ld	-70 (ix),#0x00
	ld	-69 (ix),#0x00
;sys_sms.c:233: for (u = 0; u < 64; u += 4) {
00114$:
	push	hl
	pop	iy
	ld	b,#0x00
00106$:
;sys_sms.c:234: buff[u] = *ptr2++;
	ld	a,b
	add	a, e
	ld	-2 (ix),a
	ld	a,#0x00
	adc	a, d
	ld	-1 (ix),a
	ld	a, 0 (iy)
	inc	iy
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(hl),a
;sys_sms.c:235: buff[u + 3] = 0;
	ld	h,b
	inc	h
	inc	h
	inc	h
	ld	l,h
	ld	h,#0x00
	add	hl,de
	ld	(hl),#0x00
;sys_sms.c:236: buff[u + 1] = 0;
	ld	h,b
	inc	h
	ld	l,h
	ld	h,#0x00
	add	hl,de
	ld	(hl),#0x00
;sys_sms.c:233: for (u = 0; u < 64; u += 4) {
	inc	b
	inc	b
	inc	b
	inc	b
	ld	a,b
	sub	a, #0x40
	jr	C,00106$
;sys_sms.c:238: g_vram_wr(buff, i + 1024, 64);
	push	iy
	pop	hl
	ld	iy,#0x0400
	pop	bc
	push	bc
	add	iy, bc
	ld	a,-4 (ix)
	ld	-2 (ix),a
	ld	a,-3 (ix)
	ld	-1 (ix),a
	push	hl
	push	de
	ld	bc,#0x0040
	push	bc
	push	iy
	ld	c,-2 (ix)
	ld	b,-1 (ix)
	push	bc
	call	_g_vram_wr
	pop	af
	pop	af
	pop	af
	pop	de
	pop	hl
;sys_sms.c:232: for (i = 0; i < 4096; i += 64) {
	ld	a,-70 (ix)
	add	a, #0x40
	ld	-70 (ix),a
	ld	a,-69 (ix)
	adc	a, #0x00
	ld	-69 (ix), a
	and	a, #0xF0
	jr	Z,00114$
;sys_sms.c:241: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl,#0x4001
	push	hl
	call	_g_set_vdp_reg
	ld	sp,ix
	pop	ix
	ret
_gSetFont_end::
;sys_sms.c:245: void gCleanScreen() {
;	---------------------------------
; Function gCleanScreen
; ---------------------------------
_gCleanScreen_start::
_gCleanScreen:
;sys_sms.c:247: sysMemSet(gfx_buff, 0, G_SCREEN_W * G_SCREEN_H * 2);
	ld	de,#_gfx_buff
	ld	hl,#0x0700
	push	hl
	xor	a, a
	push	af
	inc	sp
	push	de
	call	_sysMemSet
	pop	af
	pop	af
	inc	sp
	ret
_gCleanScreen_end::
;sys_sms.c:250: void gFillRect(u16 data, u8 x, u8 y, u8 w, u8 h) {
;	---------------------------------
; Function gFillRect
; ---------------------------------
_gFillRect_start::
_gFillRect:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
;sys_sms.c:257: gSetXY(x, y);
	ld	h,7 (ix)
	ld	l,6 (ix)
	push	hl
	call	_gSetXY
	pop	af
;sys_sms.c:259: for (yy = 0; yy < h; yy++) {
	ld	e,#0x00
00107$:
	ld	a,e
	sub	a, 9 (ix)
	jr	NC,00109$
;sys_sms.c:260: ptr = (u16 *) & gfx_buff[g_ptr];
	ld	hl,(_g_ptr)
	add	hl, hl
	ld	bc,#_gfx_buff
	add	hl,bc
	ld	c, l
	ld	b, h
;sys_sms.c:261: for (xx = 0; xx < w; xx++) {
	ld	d,#0x00
00104$:
	ld	a,d
	sub	a, 8 (ix)
	jr	NC,00101$
;sys_sms.c:262: *ptr++ = data | g_current_pal;
	ld	a,4 (ix)
	ld	hl,#_g_current_pal + 0
	or	a,(hl)
	ld	-2 (ix),a
	ld	a,5 (ix)
	ld	hl,#_g_current_pal + 1
	or	a,(hl)
	ld	-1 (ix),a
	ld	l, c
	ld	h, b
	ld	a,-2 (ix)
	ld	(hl),a
	inc	hl
	ld	a,-1 (ix)
	ld	(hl),a
	inc	bc
	inc	bc
;sys_sms.c:261: for (xx = 0; xx < w; xx++) {
	inc	d
	jr	00104$
00101$:
;sys_sms.c:264: g_ptr += G_SCREEN_W;
	ld	hl,#_g_ptr
	ld	a,(hl)
	add	a, #0x20
	ld	(hl),a
	inc	hl
	ld	a,(hl)
	adc	a, #0x00
	ld	(hl),a
;sys_sms.c:259: for (yy = 0; yy < h; yy++) {
	inc	e
	jr	00107$
00109$:
	pop	af
	pop	ix
	ret
_gFillRect_end::
;sys_sms.c:268: void gAppendString(u8 *str) {
;	---------------------------------
; Function gAppendString
; ---------------------------------
_gAppendString_start::
_gAppendString:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	dec	sp
;sys_sms.c:270: u16 *ptr = (u16 *) & gfx_buff[g_ptr];
	ld	hl,(_g_ptr)
	add	hl, hl
	ld	de,#_gfx_buff
	add	hl,de
	ex	de,hl
;sys_sms.c:273: while (*str != 0) {
	ld	c,4 (ix)
	ld	b,5 (ix)
	ld	-3 (ix),#0x00
00101$:
	ld	a,(bc)
	or	a, a
	jr	Z,00103$
;sys_sms.c:274: *ptr++ = *str++ | g_current_pal;
	inc	bc
	ld	-2 (ix),a
	ld	-1 (ix),#0x00
	ld	a,-2 (ix)
	ld	hl,#_g_current_pal + 0
	or	a,(hl)
	ld	-2 (ix),a
	ld	a,-1 (ix)
	ld	hl,#_g_current_pal + 1
	or	a,(hl)
	ld	-1 (ix),a
	ld	l, e
	ld	h, d
	ld	a,-2 (ix)
	ld	(hl),a
	inc	hl
	ld	a,-1 (ix)
	ld	(hl),a
	inc	de
	inc	de
;sys_sms.c:275: str_len++;
	inc	-3 (ix)
	jr	00101$
00103$:
;sys_sms.c:277: g_ptr += str_len;
	ld	d,-3 (ix)
	ld	e,#0x00
	ld	hl,#_g_ptr
	ld	a,(hl)
	add	a, d
	ld	(hl),a
	inc	hl
	ld	a,(hl)
	adc	a, e
	ld	(hl),a
	ld	sp,ix
	pop	ix
	ret
_gAppendString_end::
;sys_sms.c:280: void gConsPrint(u8 *str) {
;	---------------------------------
; Function gConsPrint
; ---------------------------------
_gConsPrint_start::
_gConsPrint:
;sys_sms.c:282: g_ptr = g_ptr / G_SCREEN_W * G_SCREEN_W + G_SCREEN_W;
	ld	hl,(_g_ptr)
	ld	b,#0x05
00103$:
	srl	h
	rr	l
	djnz	00103$
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	ld	de, #0x0020
	add	hl, de
	ld	(_g_ptr),hl
;sys_sms.c:283: g_ptr += g_cons_border;
	ld	hl,#_g_cons_border + 0
	ld	d, (hl)
	ld	e,#0x00
	ld	hl,#_g_ptr
	ld	a,(hl)
	add	a, d
	ld	(hl),a
	inc	hl
	ld	a,(hl)
	adc	a, e
	ld	(hl),a
;sys_sms.c:284: gAppendString(str);
	pop	bc
	pop	hl
	push	hl
	push	bc
	push	hl
	call	_gAppendString
	pop	af
	ret
_gConsPrint_end::
;sys_sms.c:287: void gSetXY(u8 x, u8 y) {
;	---------------------------------
; Function gSetXY
; ---------------------------------
_gSetXY_start::
_gSetXY:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys_sms.c:289: g_ptr = x + y * G_SCREEN_W;
	ld	d,4 (ix)
	ld	e,#0x00
	ld	l,5 (ix)
	ld	h,#0x00
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	ld	b,l
	ld	c,h
	ld	a,d
	ld	hl,#_g_ptr
	add	a, b
	ld	(hl),a
	ld	a,e
	adc	a, c
	inc	hl
	ld	(hl),a
	pop	ix
	ret
_gSetXY_end::
;sys_sms.c:292: void gMoveXY(s8 x, s8 y) {
;	---------------------------------
; Function gMoveXY
; ---------------------------------
_gMoveXY_start::
_gMoveXY:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys_sms.c:294: g_ptr += x + y * G_SCREEN_W;
	ld	e,4 (ix)
	ld	a,4 (ix)
	rla
	sbc	a, a
	ld	d,a
	ld	l,5 (ix)
	ld	a,5 (ix)
	rla
	sbc	a, a
	ld	h,a
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl,de
	ld	d,l
	ld	e,h
	ld	hl,#_g_ptr
	ld	a,(hl)
	add	a, d
	ld	(hl),a
	inc	hl
	ld	a,(hl)
	adc	a, e
	ld	(hl),a
	pop	ix
	ret
_gMoveXY_end::
;sys_sms.c:297: void gAppendChar(u8 str) {
;	---------------------------------
; Function gAppendChar
; ---------------------------------
_gAppendChar_start::
_gAppendChar:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys_sms.c:299: gfx_buff[g_ptr++] = str | (g_current_pal << 8);
	ld	de,(_g_ptr)
	ld	hl, #_g_ptr+0
	inc	(hl)
	jr	NZ,00103$
	ld	hl, #_g_ptr+1
	inc	(hl)
00103$:
	ex	de,hl
	add	hl, hl
	ld	de,#_gfx_buff
	add	hl,de
	ld	iy,#_g_current_pal
	ld	e,0 (iy)
	ld	d,#0x00
	ld	b,4 (ix)
	ld	c,#0x00
	ld	a,d
	or	a, b
	ld	d,a
	ld	a,e
	or	a, c
	ld	e,a
	ld	(hl),d
	inc	hl
	ld	(hl),e
	pop	ix
	ret
_gAppendChar_end::
;sys_sms.c:314: void guiPrintError(u8 code) {
;	---------------------------------
; Function guiPrintError
; ---------------------------------
_guiPrintError_start::
_guiPrintError:
;sys_sms.c:316: gCleanScreen();
	call	_gCleanScreen
;sys_sms.c:317: gDrawStringCx("ERROR: 0x00", 10);
	ld	de,#__str_0
	ld	a,#0x0A
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
;sys_sms.c:318: gMoveXY(-2, 0);
	inc	sp
	ld	hl,#0x00FE
	ex	(sp),hl
	call	_gMoveXY
	pop	af
;sys_sms.c:319: gAppendHex8(code);
	ld	hl, #2+0
	add	hl, sp
	ld	a, (hl)
	push	af
	inc	sp
	call	_gAppendHex8
	inc	sp
;sys_sms.c:320: if (code == FAT_ERR_FAT16) {
	ld	hl, #2+0
	add	hl, sp
	ld	a, (hl)
	sub	a, #0xFB
	jr	NZ,00102$
;sys_sms.c:321: gDrawStringCx("FAT16 is not supported", 12);
	ld	de,#__str_1
	ld	a,#0x0C
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;sys_sms.c:322: gDrawStringCx("Please use FAT32", 14);
	ld	de,#__str_2
	ld	a,#0x0E
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
00102$:
;sys_sms.c:325: gRepaint();
	call	_gRepaint
;sys_sms.c:326: sysJoyWait();
	jp	_sysJoyWait
_guiPrintError_end::
__str_0:
	.ascii "ERROR: 0x00"
	.db 0x00
__str_1:
	.ascii "FAT16 is not supported"
	.db 0x00
__str_2:
	.ascii "Please use FAT32"
	.db 0x00
;sys_sms.c:329: u8 guiDrawBrowser(u8 full_repaint, u16 selector) {
;	---------------------------------
; Function guiDrawBrowser
; ---------------------------------
_guiDrawBrowser_start::
_guiDrawBrowser:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-29
	add	hl,sp
	ld	sp,hl
;sys_sms.c:332: u8 gg_cart = bi_is_gg_cart();
	call	_bi_is_gg_cart
	ld	e,l
;sys_sms.c:334: u16 page = selector / SYS_BR_ROWS * SYS_BR_ROWS;
	ld	hl,#_SYS_BR_ROWS + 0
	ld	c, (hl)
	ld	b,#0x00
	push	bc
	push	de
	push	bc
	ld	l,5 (ix)
	ld	h,6 (ix)
	push	hl
	call	__divuint_rrx_s
	pop	af
	pop	af
	pop	de
	pop	bc
	push	de
	push	bc
	push	hl
	call	__mulint_rrx_s
	pop	af
	pop	af
	pop	de
	ld	-24 (ix),l
	ld	-23 (ix),h
;sys_sms.c:337: u8 y = gg_cart ? 3 : 1;
	ld	a,e
	or	a, a
	jr	Z,00137$
	ld	a,#0x03
	jr	00138$
00137$:
	ld	a,#0x01
00138$:
	ld	-25 (ix),a
;sys_sms.c:338: u8 x = gg_cart ? 6 : 1;
	ld	a,e
	or	a, a
	jr	Z,00139$
	ld	a,#0x06
	jr	00140$
00139$:
	ld	a,#0x01
00140$:
	ld	-28 (ix),a
;sys_sms.c:339: u8 ful_name_y = y + SYS_BR_ROWS + 3;
	ld	a,-25 (ix)
	ld	hl,#_SYS_BR_ROWS
	add	a, (hl)
	add	a, #0x03
	ld	-26 (ix),a
;sys_sms.c:340: u8 scr_w = gScreenW();
	push	de
	call	_gScreenW
	pop	de
	ld	d,l
;sys_sms.c:341: u8 max_name_len = gg_cart ? 20 : COVER_X - x - 1;
	ld	a,e
	or	a, a
	jr	Z,00141$
	ld	a,#0x14
	jr	00142$
00141$:
	ld	a,#0x11
	sub	a, -28 (ix)
00142$:
	ld	-27 (ix),a
;sys_sms.c:344: rec = osMallocRam(sizeof (FatFullRecord));
	push	de
	ld	hl,#0x00E5
	push	hl
	call	_osMallocRam
	pop	af
	pop	de
	ld	-19 (ix),l
	ld	-18 (ix),h
;sys_sms.c:347: if (full_repaint) {
	ld	a,4 (ix)
	or	a, a
	jr	Z,00102$
;sys_sms.c:348: gCleanScreen();
	push	de
	call	_gCleanScreen
	pop	de
00102$:
;sys_sms.c:350: if (full_repaint == 2) {
	ld	a,4 (ix)
	sub	a, #0x02
	jr	NZ,00104$
;sys_sms.c:351: guiResetCoverCache();
	push	de
	call	_guiResetCoverCache
	pop	de
00104$:
;sys_sms.c:355: gSetPal(1);
	push	de
	ld	hl,#0x0001
	push	hl
	call	_gSetPal
	pop	af
	pop	de
;sys_sms.c:356: if (full_repaint) {
	ld	a,4 (ix)
	or	a, a
	jr	Z,00106$
;sys_sms.c:357: gFillRect(0, 0, y, scr_w, 1);
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	push	de
	inc	sp
	ld	a,-25 (ix)
	push	af
	inc	sp
	xor	a, a
	push	af
	inc	sp
	ld	hl,#0x0000
	push	hl
	call	_gFillRect
	pop	af
	pop	af
	pop	af
	pop	de
00106$:
;sys_sms.c:360: gFillRect(0, 0, ful_name_y, scr_w, 2);
	ld	a,#0x02
	push	af
	inc	sp
	push	de
	inc	sp
	ld	a,-26 (ix)
	push	af
	inc	sp
	xor	a, a
	push	af
	inc	sp
	ld	hl,#0x0000
	push	hl
	call	_gFillRect
	pop	af
	pop	af
	pop	af
;sys_sms.c:363: gDrawString("Pagina ", x, y);
	ld	de,#__str_3
	ld	h,-25 (ix)
	ld	l,-28 (ix)
	push	hl
	push	de
	call	_gDrawString
	pop	af
	pop	af
;sys_sms.c:364: gAppendNum(page / SYS_BR_ROWS + 1);
	ld	iy,#_SYS_BR_ROWS
	ld	l,0 (iy)
	ld	h,#0x00
	push	hl
	ld	l,-24 (ix)
	ld	h,-23 (ix)
	push	hl
	call	__divuint_rrx_s
	pop	af
	pop	af
	ld	-4 (ix),h
	ld	-5 (ix),l
	inc	-5 (ix)
	jr	NZ,00216$
	inc	-4 (ix)
00216$:
	ld	a,-5 (ix)
	ld	-9 (ix),a
	ld	a,-4 (ix)
	ld	-8 (ix),a
	ld	-7 (ix),#0x00
	ld	-6 (ix),#0x00
	ld	l,-7 (ix)
	ld	h,-6 (ix)
	push	hl
	ld	l,-9 (ix)
	ld	h,-8 (ix)
	push	hl
	call	_gAppendNum
	pop	af
;sys_sms.c:365: gAppendString(" de ");
	ld	hl, #__str_4
	ex	(sp),hl
	call	_gAppendString
	pop	af
;sys_sms.c:366: i = fat_dir_size / SYS_BR_ROWS;
	ld	hl,#_SYS_BR_ROWS + 0
	ld	c, (hl)
	ld	b,#0x00
	push	bc
	push	bc
	ld	hl,(_fat_dir_size)
	push	hl
	call	__divuint_rrx_s
	pop	af
	pop	af
	pop	bc
;sys_sms.c:367: if (fat_dir_size % SYS_BR_ROWS != 0)i++;
	push	hl
	push	bc
	ld	hl,(_fat_dir_size)
	push	hl
	call	__moduint_rrx_s
	pop	af
	pop	af
	pop	de
	ld	a,h
	or	a,l
	jr	Z,00108$
	inc	de
00108$:
;sys_sms.c:368: gAppendNum(i);
	ld	hl,#0x0000
	push	hl
	push	de
	call	_gAppendNum
	pop	af
	pop	af
;sys_sms.c:369: y += 2;
	inc	-25 (ix)
	inc	-25 (ix)
;sys_sms.c:371: resp = 0;
	ld	-22 (ix),#0x00
;sys_sms.c:372: if (fat_dir_size == 0) {
	ld	a,(#_fat_dir_size + 1)
	ld	hl,#_fat_dir_size + 0
	or	a,(hl)
	jr	NZ,00110$
;sys_sms.c:373: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
;sys_sms.c:374: gDrawStringCx("There are no files", 11);
	ld	de,#__str_5
	ld	a,#0x0B
	push	af
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;sys_sms.c:375: guiClearCover();
	call	_guiClearCover
00110$:
;sys_sms.c:377: if (full_repaint && fat_dir_size > 4)gRepaint();
	ld	a,4 (ix)
	or	a, a
	jr	Z,00168$
	ld	a,#0x04
	ld	iy,#_fat_dir_size
	cp	a, 0 (iy)
	ld	a,#0x00
	ld	iy,#_fat_dir_size
	sbc	a, 1 (iy)
	jr	NC,00168$
	call	_gRepaint
;sys_sms.c:379: for (i = page; i < page + SYS_BR_ROWS && i < fat_dir_size; i++, y++) {
00168$:
	ld	a,-19 (ix)
	add	a, #0xE4
	ld	-9 (ix),a
	ld	a,-18 (ix)
	adc	a, #0x00
	ld	-8 (ix),a
	ld	a,-26 (ix)
	inc	a
	ld	-5 (ix),a
	ld	a,-9 (ix)
	ld	-11 (ix),a
	ld	a,-8 (ix)
	ld	-10 (ix),a
	ld	a,-28 (ix)
	add	a, #0x02
	ld	-1 (ix),a
	ld	a,-24 (ix)
	ld	-21 (ix),a
	ld	a,-23 (ix)
	ld	-20 (ix),a
	ld	a,-25 (ix)
	ld	-12 (ix),a
00134$:
	ld	iy,#_SYS_BR_ROWS
	ld	l,0 (iy)
	ld	h,#0x00
	ld	e,-24 (ix)
	ld	d,-23 (ix)
	add	hl,de
	ld	a,-21 (ix)
	sub	a, l
	ld	a,-20 (ix)
	sbc	a, h
	jp	NC,00131$
	ld	hl,#_fat_dir_size
	ld	a,-21 (ix)
	sub	a, (hl)
	ld	a,-20 (ix)
	inc	hl
	sbc	a, (hl)
	jp	NC,00131$
;sys_sms.c:381: if (i != selector && i != old_selector && !full_repaint)continue;
	ld	a,5 (ix)
	sub	a, -21 (ix)
	jr	NZ,00217$
	ld	a,6 (ix)
	sub	a, -20 (ix)
	jr	NZ,00217$
	ld	a,#0x01
	jr	00218$
00217$:
	xor	a,a
00218$:
	ld	-17 (ix), a
	or	a, a
	jr	NZ,00115$
	ld	a,(#_guiDrawBrowser_old_selector_1_119 + 0)
	sub	a, -21 (ix)
	jr	NZ,00219$
	ld	a,(#_guiDrawBrowser_old_selector_1_119 + 1)
	sub	a, -20 (ix)
	jr	Z,00115$
00219$:
	ld	a,4 (ix)
	or	a, a
	jp	Z,00130$
00115$:
;sys_sms.c:382: resp = fat_get_full_record(fat_dir[i], rec);
	ld	e,-21 (ix)
	ld	d,-20 (ix)
	sla	e
	rl	d
	sla	e
	rl	d
	ld	a,(#_fat_dir + 0)
	add	a, e
	ld	e,a
	ld	iy,#_fat_dir
	ld	a,1 (iy)
	adc	a, d
	ld	d,a
	ld	hl, #0x000D
	add	hl, sp
	ex	de, hl
	ld	bc, #0x0004
	ldir
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	ld	l,-14 (ix)
	ld	h,-13 (ix)
	push	hl
	ld	l,-16 (ix)
	ld	h,-15 (ix)
	push	hl
	call	_fat_get_full_record
	pop	af
	pop	af
	pop	af
;sys_sms.c:383: if (resp)break;
	ld	-22 (ix), l
	ld	a, l
	or	a, a
	jp	NZ,00131$
;sys_sms.c:390: gDrawStringMl(rec->name, x, ful_name_y, max_name_len);
	ld	a,-27 (ix)
	ld	-16 (ix),a
	ld	-15 (ix),#0x00
;sys_sms.c:386: if (selector == i) {
	ld	a,-17 (ix)
	or	a, a
	jr	Z,00123$
;sys_sms.c:388: pal = rec->is_dir ? 4 : 1;
	ld	l,-9 (ix)
	ld	h,-8 (ix)
	ld	a,(hl)
	or	a, a
	jr	Z,00143$
	ld	-29 (ix),#0x04
	jr	00144$
00143$:
	ld	-29 (ix),#0x01
00144$:
;sys_sms.c:389: gSetPal(pal);
	ld	l,-29 (ix)
	ld	h,#0x00
	push	hl
	call	_gSetPal
	pop	af
;sys_sms.c:390: gDrawStringMl(rec->name, x, ful_name_y, max_name_len);
	ld	l,-16 (ix)
	ld	h,-15 (ix)
	push	hl
	ld	h,-26 (ix)
	ld	l,-28 (ix)
	push	hl
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	call	_gDrawStringMl
	pop	af
	pop	af
	pop	af
;sys_sms.c:392: if (str_length(rec->name) > max_name_len) {
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	call	_str_length
	pop	af
	ld	a,-27 (ix)
	sub	a, l
	jr	NC,00121$
;sys_sms.c:393: gDrawStringMl(&rec->name[max_name_len], x, ful_name_y + 1, max_name_len);
	ld	a,-19 (ix)
	add	a, -27 (ix)
	ld	e,a
	ld	a,-18 (ix)
	adc	a, #0x00
	ld	d,a
	ld	l,-16 (ix)
	ld	h,-15 (ix)
	push	hl
	ld	h,-5 (ix)
	ld	l,-28 (ix)
	push	hl
	push	de
	call	_gDrawStringMl
	pop	af
	pop	af
	pop	af
00121$:
;sys_sms.c:395: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
	jr	00124$
00123$:
;sys_sms.c:398: pal = rec->is_dir ? 4 : 2;
	ld	l,-11 (ix)
	ld	h,-10 (ix)
	ld	a,(hl)
	or	a, a
	jr	Z,00145$
	ld	a,#0x04
	jr	00146$
00145$:
	ld	a,#0x02
00146$:
;sys_sms.c:399: gSetPal(pal);
	ld	-29 (ix), a
	ld	l, a
	ld	h,#0x00
	push	hl
	call	_gSetPal
	pop	af
00124$:
;sys_sms.c:402: gFillRect(0, x, y, max_name_len, 1);
	ld	a,#0x01
	push	af
	inc	sp
	ld	h,-27 (ix)
	ld	l,-12 (ix)
	push	hl
	ld	a,-28 (ix)
	push	af
	inc	sp
	ld	hl,#0x0000
	push	hl
	call	_gFillRect
	pop	af
	pop	af
	pop	af
;sys_sms.c:403: if (selector == i) {
	ld	a,-17 (ix)
	or	a, a
	jr	Z,00126$
;sys_sms.c:404: gDrawString(">", x, y);
	ld	de,#__str_6
	ld	h,-12 (ix)
	ld	l,-28 (ix)
	push	hl
	push	de
	call	_gDrawString
	pop	af
	pop	af
;sys_sms.c:405: gDrawStringMl(rec->name, x + 2, y, max_name_len - 2);
	ld	a,-27 (ix)
	ld	-3 (ix),a
	ld	-2 (ix),#0x00
	ld	l,-3 (ix)
	ld	h,-2 (ix)
	dec	hl
	dec	hl
	ld	-3 (ix),l
	ld	-2 (ix),h
	ld	l,-3 (ix)
	ld	h,-2 (ix)
	push	hl
	ld	h,-12 (ix)
	ld	l,-1 (ix)
	push	hl
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	call	_gDrawStringMl
	pop	af
	pop	af
	pop	af
	jr	00127$
00126$:
;sys_sms.c:407: gDrawStringMl(rec->name, x, y, max_name_len);
	ld	l,-16 (ix)
	ld	h,-15 (ix)
	push	hl
	ld	h,-12 (ix)
	ld	l,-28 (ix)
	push	hl
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	call	_gDrawStringMl
	pop	af
	pop	af
	pop	af
00127$:
;sys_sms.c:409: if (selector == i)guiDrawCover(rec, selector, full_repaint);
	ld	a,-17 (ix)
	or	a, a
	jr	Z,00130$
	ld	a,4 (ix)
	push	af
	inc	sp
	ld	l,5 (ix)
	ld	h,6 (ix)
	push	hl
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	call	_guiDrawCover
	pop	af
	pop	af
	inc	sp
00130$:
;sys_sms.c:379: for (i = page; i < page + SYS_BR_ROWS && i < fat_dir_size; i++, y++) {
	inc	-21 (ix)
	jr	NZ,00222$
	inc	-20 (ix)
00222$:
	inc	-12 (ix)
	jp	00134$
00131$:
;sys_sms.c:415: osReleaseRam(sizeof (FatFullRecord));
	ld	hl,#0x00E5
	push	hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:416: old_selector = selector;
	ld	l,5 (ix)
	ld	h,6 (ix)
	ld	(_guiDrawBrowser_old_selector_1_119),hl
;sys_sms.c:417: gRepaint();
	call	_gRepaint
;sys_sms.c:419: return resp;
	ld	l,-22 (ix)
	ld	sp,ix
	pop	ix
	ret
_guiDrawBrowser_end::
__str_3:
	.ascii "Pagina "
	.db 0x00
__str_4:
	.ascii " de "
	.db 0x00
__str_5:
	.ascii "There are no files"
	.db 0x00
__str_6:
	.ascii ">"
	.db 0x00
;sys_sms.c:422: void guiDrawCover(FatFullRecord *rec, u16 selector, u8 full_repaint) {
;	---------------------------------
; Function guiDrawCover
; ---------------------------------
_guiDrawCover_start::
_guiDrawCover:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	dec	sp
;sys_sms.c:429: if (bi_is_gg_cart())return;
	call	_bi_is_gg_cart
	ld	a,l
	or	a, a
	jp	NZ,00122$
;sys_sms.c:430: if (str_extension(".cov", rec->name)) {
	ld	a,4 (ix)
	ld	-4 (ix),a
	ld	a,5 (ix)
	ld	-3 (ix),a
	ld	hl,#__str_7
	ld	c,-4 (ix)
	ld	b,-3 (ix)
	push	bc
	push	hl
	call	_str_extension
	pop	af
	pop	af
;sys_sms.c:432: old_selector = selector;
	ld	a,6 (ix)
	ld	-2 (ix),a
	ld	a,7 (ix)
	ld	-1 (ix),a
;sys_sms.c:430: if (str_extension(".cov", rec->name)) {
	ld	a,l
	or	a, a
	jr	Z,00104$
;sys_sms.c:431: guiClearCover();
	call	_guiClearCover
;sys_sms.c:432: old_selector = selector;
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(_guiDrawCover_old_selector_1_131),hl
;sys_sms.c:433: old_found = 0;
	ld	hl,#_guiDrawCover_old_found_1_131 + 0
	ld	(hl), #0x00
;sys_sms.c:434: return;
	jp	00122$
00104$:
;sys_sms.c:436: if (rec->is_dir) {
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	ld	de, #0x00E4
	add	hl, de
	ld	a,(hl)
	or	a, a
	jr	Z,00106$
;sys_sms.c:437: guiClearCover();
	call	_guiClearCover
;sys_sms.c:438: old_selector = selector;
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(_guiDrawCover_old_selector_1_131),hl
;sys_sms.c:439: old_found = 0;
	ld	hl,#_guiDrawCover_old_found_1_131 + 0
	ld	(hl), #0x00
;sys_sms.c:440: return;
	jp	00122$
00106$:
;sys_sms.c:442: if (fat_cov_dir_size == 0) {
	ld	a,(#_fat_cov_dir_size + 1)
	ld	hl,#_fat_cov_dir_size + 0
	or	a,(hl)
	jr	NZ,00108$
;sys_sms.c:443: guiClearCover();
	call	_guiClearCover
;sys_sms.c:444: old_selector = selector;
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(_guiDrawCover_old_selector_1_131),hl
;sys_sms.c:445: old_found = 0;
	ld	hl,#_guiDrawCover_old_found_1_131 + 0
	ld	(hl), #0x00
;sys_sms.c:446: old_valid = 1;
	ld	hl,#_guiDrawCover_old_valid_1_131 + 0
	ld	(hl), #0x01
;sys_sms.c:447: return;
	jp	00122$
00108$:
;sys_sms.c:449: if (guiGetCoverMiss(selector)) {
	ld	l,6 (ix)
	ld	h,7 (ix)
	push	hl
	call	_guiGetCoverMiss
	pop	af
	ld	a,l
	or	a, a
	jr	Z,00110$
;sys_sms.c:450: guiClearCover();
	call	_guiClearCover
;sys_sms.c:451: old_selector = selector;
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(_guiDrawCover_old_selector_1_131),hl
;sys_sms.c:452: old_found = 0;
	ld	hl,#_guiDrawCover_old_found_1_131 + 0
	ld	(hl), #0x00
;sys_sms.c:453: old_valid = 1;
	ld	hl,#_guiDrawCover_old_valid_1_131 + 0
	ld	(hl), #0x01
;sys_sms.c:454: return;
	jp	00122$
00110$:
;sys_sms.c:456: if (old_valid && !full_repaint && selector == old_selector) {
	ld	a,(#_guiDrawCover_old_valid_1_131 + 0)
	or	a, a
	jr	Z,00114$
	ld	a,8 (ix)
	or	a, a
	jr	NZ,00114$
	ld	a,6 (ix)
	ld	iy,#_guiDrawCover_old_selector_1_131
	sub	a, 0 (iy)
	jr	NZ,00114$
	ld	a,7 (ix)
	ld	iy,#_guiDrawCover_old_selector_1_131
	sub	a, 1 (iy)
	jr	NZ,00114$
;sys_sms.c:457: if (old_found)guiPutCoverMap();
	ld	a,(#_guiDrawCover_old_found_1_131 + 0)
	or	a, a
	jr	Z,00122$
	call	_guiPutCoverMap
;sys_sms.c:458: return;
	jr	00122$
00114$:
;sys_sms.c:461: guiClearCover();
	call	_guiClearCover
;sys_sms.c:462: old_selector = selector;
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(_guiDrawCover_old_selector_1_131),hl
;sys_sms.c:463: old_valid = 1;
	ld	hl,#_guiDrawCover_old_valid_1_131 + 0
	ld	(hl), #0x01
;sys_sms.c:464: old_found = 0;
	ld	hl,#_guiDrawCover_old_found_1_131 + 0
	ld	(hl), #0x00
;sys_sms.c:466: guiMakeCoverName(rec->name, cover_name);
	ld	hl,#_cover_name
	push	hl
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	call	_guiMakeCoverName
	pop	af
	pop	af
;sys_sms.c:467: resp = guiFindCover(cover_name, rec);
	ld	hl,#_cover_name
	ld	c,4 (ix)
	ld	b,5 (ix)
	push	bc
	push	hl
	call	_guiFindCover
	pop	af
	pop	af
;sys_sms.c:468: if (!resp) {
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	NZ,00120$
;sys_sms.c:469: resp = guiLoadCover(rec);
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	call	_guiLoadCover
	pop	af
;sys_sms.c:470: if (!resp) {
	ld	-5 (ix), l
	ld	a, l
	or	a, a
	jr	NZ,00122$
;sys_sms.c:471: old_found = 1;
	ld	hl,#_guiDrawCover_old_found_1_131 + 0
	ld	(hl), #0x01
;sys_sms.c:472: guiPutCoverMap();
	call	_guiPutCoverMap
	jr	00122$
00120$:
;sys_sms.c:475: guiSetCoverMiss(selector);
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	call	_guiSetCoverMiss
	pop	af
00122$:
	ld	sp,ix
	pop	ix
	ret
_guiDrawCover_end::
__str_7:
	.ascii ".cov"
	.db 0x00
;sys_sms.c:479: void guiMakeCoverName(u8 *src, u8 *dst) {
;	---------------------------------
; Function guiMakeCoverName
; ---------------------------------
_guiMakeCoverName_start::
_guiMakeCoverName:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	dec	sp
;sys_sms.c:481: u8 *dot = 0;
	ld	de,#0x0000
;sys_sms.c:484: ptr = dst;
	ld	c,6 (ix)
	ld	b,7 (ix)
;sys_sms.c:485: while (*src != 0) {
	ld	a,4 (ix)
	ld	-2 (ix),a
	ld	a,5 (ix)
	ld	-1 (ix),a
00103$:
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	a,(hl)
	ld	-3 (ix), a
	or	a, a
	jr	Z,00105$
;sys_sms.c:486: if (*src == (u8) '.')dot = ptr;
	ld	a,-3 (ix)
	sub	a, #0x2E
	jr	NZ,00102$
	ld	e, c
	ld	d, b
00102$:
;sys_sms.c:487: *ptr++ = *src++;
	inc	-2 (ix)
	jr	NZ,00125$
	inc	-1 (ix)
00125$:
	ld	a,-3 (ix)
	ld	(bc),a
	inc	bc
	jr	00103$
00105$:
;sys_sms.c:490: if (dot == 0)dot = ptr;
	ld	a,d
	or	a,e
	jr	NZ,00107$
	ld	e, c
	ld	d, b
00107$:
;sys_sms.c:491: *dot++ = '.';
	ld	a,#0x2E
	ld	(de),a
	inc	de
;sys_sms.c:492: *dot++ = 'c';
	ld	a,#0x63
	ld	(de),a
	inc	de
;sys_sms.c:493: *dot++ = 'o';
	ld	a,#0x6F
	ld	(de),a
	inc	de
;sys_sms.c:494: *dot++ = 'v';
	ld	a,#0x76
	ld	(de),a
	inc	de
;sys_sms.c:495: *dot = 0;
	xor	a, a
	ld	(de),a
	ld	sp,ix
	pop	ix
	ret
_guiMakeCoverName_end::
;sys_sms.c:498: u8 guiFindCover(u8 *name, FatFullRecord *rec) {
;	---------------------------------
; Function guiFindCover
; ---------------------------------
_guiFindCover_start::
_guiFindCover:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
;sys_sms.c:503: for (i = 0; i < fat_cov_dir_size; i++) {
	ld	de,#0x0000
00107$:
	ld	hl,#_fat_cov_dir_size
	ld	a,e
	sub	a, (hl)
	ld	a,d
	inc	hl
	sbc	a, (hl)
	jr	NC,00105$
;sys_sms.c:504: resp = fat_get_full_record(fat_cov_dir[i], rec);
	ld	b,e
	ld	c,d
	sla	b
	rl	c
	sla	b
	rl	c
	ld	a,b
	ld	hl,#_fat_cov_dir
	add	a, (hl)
	ld	b,a
	ld	a,c
	inc	hl
	adc	a, (hl)
	ld	c,a
	push	de
	ld	e, b
	ld	d, c
	ld	hl, #0x0002
	add	hl, sp
	ex	de, hl
	ld	bc, #0x0004
	ldir
	ld	l,6 (ix)
	ld	h,7 (ix)
	push	hl
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	push	hl
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	call	_fat_get_full_record
	pop	af
	pop	af
	pop	af
	pop	de
;sys_sms.c:505: if (resp)return resp;
	ld	a,l
	or	a, a
	jr	NZ,00109$
;sys_sms.c:506: if (str_eq_ncase(name, rec->name))return 0;
	ld	l,6 (ix)
	ld	h,7 (ix)
	push	de
	push	hl
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_str_eq_ncase
	pop	af
	pop	af
	ld	a,l
	pop	de
	or	a, a
	jr	Z,00108$
	ld	l,#0x00
	jr	00109$
00108$:
;sys_sms.c:503: for (i = 0; i < fat_cov_dir_size; i++) {
	inc	de
	jr	00107$
00105$:
;sys_sms.c:509: return 1;
	ld	l,#0x01
00109$:
	ld	sp,ix
	pop	ix
	ret
_guiFindCover_end::
;sys_sms.c:512: u8 guiLoadCover(FatFullRecord *rec) {
;	---------------------------------
; Function guiLoadCover
; ---------------------------------
_guiLoadCover_start::
_guiLoadCover:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-12
	add	hl,sp
	ld	sp,hl
;sys_sms.c:523: buff = osMallocRam(512);
	ld	hl,#0x0200
	push	hl
	call	_osMallocRam
;sys_sms.c:524: resp = fat_open_file(rec, 0);
	ex	(sp),hl
	ld	hl,#0x0000
	push	hl
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_fat_open_file
	pop	af
	pop	af
	pop	bc
;sys_sms.c:525: if (resp) {
	ld	-8 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00102$
;sys_sms.c:526: osReleaseRam(512);
	ld	hl,#0x0200
	push	hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:527: return resp;
	ld	l,-8 (ix)
	jp	00141$
00102$:
;sys_sms.c:529: if (file.sec_available == 0) {
	ld	hl, (#(_file + 0x000c) + 0)
	ld	a,h
	or	a,l
	jr	NZ,00104$
;sys_sms.c:530: osReleaseRam(512);
	ld	hl,#0x0200
	push	hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:531: return 1;
	ld	l,#0x01
	jp	00141$
00104$:
;sys_sms.c:534: resp = fat_read(buff, 1, RAM);
	push	bc
	ld	a,#0x01
	push	af
	inc	sp
	ld	hl,#0x0001
	push	hl
	push	bc
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	bc
;sys_sms.c:535: if (resp) {
	ld	-8 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00106$
;sys_sms.c:536: osReleaseRam(512);
	ld	hl,#0x0200
	push	hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:537: return resp;
	ld	l,-8 (ix)
	jp	00141$
00106$:
;sys_sms.c:540: if (buff[0] != COVER_MAGIC_0)resp = 1;
	ld	a,(bc)
	sub	a, #0x43
	jr	Z,00108$
	ld	-8 (ix),#0x01
00108$:
;sys_sms.c:541: if (buff[1] != COVER_MAGIC_1)resp = 1;
	ld	l, c
	ld	h, b
	inc	hl
	ld	a,(hl)
	sub	a, #0x4F
	jr	Z,00110$
	ld	-8 (ix),#0x01
00110$:
;sys_sms.c:542: if (buff[2] != COVER_MAGIC_2)resp = 1;
	ld	l, c
	ld	h, b
	inc	hl
	inc	hl
	ld	a,(hl)
	sub	a, #0x56
	jr	Z,00112$
	ld	-8 (ix),#0x01
00112$:
;sys_sms.c:543: if (buff[3] != COVER_MAGIC_3)resp = 1;
	push	bc
	pop	iy
	ld	a,3 (iy)
	sub	a, #0x31
	jr	Z,00114$
	ld	-8 (ix),#0x01
00114$:
;sys_sms.c:544: if (buff[4] == 0 || buff[4] > COVER_MAX_W)resp = 1;
	push	bc
	pop	iy
	ld	a,4 (iy)
	ld	-5 (ix), a
	or	a, a
	jr	Z,00115$
	ld	a,#0x0E
	sub	a, -5 (ix)
	jr	NC,00116$
00115$:
	ld	-8 (ix),#0x01
00116$:
;sys_sms.c:545: if (buff[5] == 0 || buff[5] > COVER_MAX_H)resp = 1;
	ld	hl,#0x0005
	add	hl,bc
	ld	e,(hl)
	ld	a,e
	or	a, a
	jr	Z,00118$
	ld	a,#0x12
	sub	a, e
	jr	NC,00119$
00118$:
	ld	-8 (ix),#0x01
00119$:
;sys_sms.c:546: if (resp) {
	ld	a,-8 (ix)
	or	a, a
	jr	Z,00122$
;sys_sms.c:547: osReleaseRam(512);
	ld	hl,#0x0200
	push	hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:548: return resp;
	ld	l,-8 (ix)
	jp	00141$
00122$:
;sys_sms.c:551: cover_loaded_w = buff[4];
	ld	a,-5 (ix)
	ld	(#_cover_loaded_w + 0),a
;sys_sms.c:552: cover_loaded_h = buff[5];
	ld	hl,#_cover_loaded_h + 0
	ld	(hl), e
;sys_sms.c:553: tile_bytes = (u16) cover_loaded_w * cover_loaded_h * 32;
	ld	hl,#_cover_loaded_w + 0
	ld	e, (hl)
	ld	d,#0x00
	ld	iy,#_cover_loaded_h
	ld	l,0 (iy)
	ld	h,#0x00
	push	bc
	push	hl
	push	de
	call	__mulint_rrx_s
	pop	af
	pop	af
	pop	bc
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
	add	hl, hl
;sys_sms.c:554: bytes_left = tile_bytes;
	ld	-7 (ix),l
	ld	-6 (ix),h
;sys_sms.c:558: g_set_vdp_reg(VDP_REG_MODE2, 0);
	push	bc
	push	hl
	ld	hl,#0x0001
	push	hl
	call	_g_set_vdp_reg
	pop	af
	pop	de
	pop	bc
;sys_sms.c:560: chunk = 512 - src;
	ld	hl,#0x01F0
	ex	(sp), hl
;sys_sms.c:561: if (chunk > bytes_left)chunk = bytes_left;
	ld	a,e
	sub	a, #0xF0
	ld	a,d
	sbc	a, #0x01
	jr	NC,00124$
	inc	sp
	inc	sp
	push	de
00124$:
;sys_sms.c:562: g_vram_wr(&buff[src], dst, chunk);
	ld	iy,#0x0010
	add	iy, bc
	push	bc
	push	de
	ld	l,-12 (ix)
	ld	h,-11 (ix)
	push	hl
	ld	hl,#0x1400
	push	hl
	push	iy
	call	_g_vram_wr
	pop	af
	pop	af
	pop	af
	pop	de
	pop	bc
;sys_sms.c:563: bytes_left -= chunk;
	ld	a,e
	sub	a, -12 (ix)
	ld	e,a
	ld	a,d
	sbc	a, -11 (ix)
	ld	d,a
;sys_sms.c:564: dst += chunk;
	ld	a,-12 (ix)
	add	a, #0x00
	ld	-10 (ix),a
	ld	a,-11 (ix)
	adc	a, #0x14
	ld	-9 (ix),a
;sys_sms.c:566: while (bytes_left) {
00129$:
	ld	a,d
	or	a,e
	jp	Z,00131$
;sys_sms.c:567: if (file.sec_available == 0) {
	ld	hl, (#(_file + 0x000c) + 0)
	ld	a,h
	or	a,l
	jr	NZ,00126$
;sys_sms.c:568: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl,#0x4001
	push	hl
	call	_g_set_vdp_reg
;sys_sms.c:569: osReleaseRam(512);
	ld	hl, #0x0200
	ex	(sp),hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:570: return 1;
	ld	l,#0x01
	jp	00141$
00126$:
;sys_sms.c:572: resp = fat_read(buff, 1, RAM);
	push	bc
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	ld	hl,#0x0001
	push	hl
	push	bc
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	de
	pop	bc
;sys_sms.c:573: if (resp) {
	ld	-8 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00128$
;sys_sms.c:574: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl,#0x4001
	push	hl
	call	_g_set_vdp_reg
;sys_sms.c:575: osReleaseRam(512);
	ld	hl, #0x0200
	ex	(sp),hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:576: return resp;
	ld	l,-8 (ix)
	jp	00141$
00128$:
;sys_sms.c:578: chunk = bytes_left > 512 ? 512 : bytes_left;
	xor	a, a
	cp	a, e
	ld	a,#0x02
	sbc	a, d
	jr	NC,00143$
	ld	hl,#0x0200
	jr	00144$
00143$:
	ld	l, e
	ld	h, d
00144$:
	inc	sp
	inc	sp
	push	hl
;sys_sms.c:579: g_vram_wr(buff, dst, chunk);
	push	bc
	pop	iy
	push	bc
	push	de
	ld	l,-12 (ix)
	ld	h,-11 (ix)
	push	hl
	ld	l,-10 (ix)
	ld	h,-9 (ix)
	push	hl
	push	iy
	call	_g_vram_wr
	pop	af
	pop	af
	pop	af
	pop	de
	pop	bc
;sys_sms.c:580: bytes_left -= chunk;
	ld	a,e
	sub	a, -12 (ix)
	ld	e,a
	ld	a,d
	sbc	a, -11 (ix)
	ld	d,a
;sys_sms.c:581: dst += chunk;
	ld	a,-10 (ix)
	add	a, -12 (ix)
	ld	-10 (ix),a
	ld	a,-9 (ix)
	adc	a, -11 (ix)
	ld	-9 (ix),a
	jp	00129$
00131$:
;sys_sms.c:584: if (rec->size >= (u32) COVER_HDR_SIZE + tile_bytes + COVER_PAL_SIZE) {
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	de, #0x00E0
	add	hl, de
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
	ld	h,-7 (ix)
	ld	l,-6 (ix)
	ld	de,#0x0000
	ld	a,h
	add	a, #0x20
	ld	h,a
	ld	a,l
	adc	a, #0x00
	ld	l,a
	ld	a,d
	adc	a, #0x00
	ld	d,a
	ld	a,e
	adc	a, #0x00
	ld	e,a
	ld	a,-4 (ix)
	sub	a, h
	ld	a,-3 (ix)
	sbc	a, l
	ld	a,-2 (ix)
	sbc	a, d
	ld	a,-1 (ix)
	sbc	a, e
	jr	C,00139$
;sys_sms.c:585: pal_pos = (COVER_HDR_SIZE + tile_bytes) & 511;
	ld	a,-7 (ix)
	add	a, #0x10
	ld	d,a
	ld	a,-6 (ix)
	adc	a, #0x00
	and	a, #0x01
;sys_sms.c:586: if (pal_pos == 0) {
	ld	e,a
	or	a,d
	jr	NZ,00137$
;sys_sms.c:587: if (file.sec_available == 0) {
	ld	hl, (#(_file + 0x000c) + 0)
	ld	a,h
	or	a,l
	jr	NZ,00133$
;sys_sms.c:588: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl,#0x4001
	push	hl
	call	_g_set_vdp_reg
;sys_sms.c:589: osReleaseRam(512);
	ld	hl, #0x0200
	ex	(sp),hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:590: return 1;
	ld	l,#0x01
	jr	00141$
00133$:
;sys_sms.c:592: resp = fat_read(buff, 1, RAM);
	push	bc
	push	de
	ld	a,#0x01
	push	af
	inc	sp
	ld	hl,#0x0001
	push	hl
	push	bc
	call	_fat_read
	pop	af
	pop	af
	inc	sp
	pop	de
	pop	bc
;sys_sms.c:593: if (resp) {
	ld	-8 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00137$
;sys_sms.c:594: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl,#0x4001
	push	hl
	call	_g_set_vdp_reg
;sys_sms.c:595: osReleaseRam(512);
	ld	hl, #0x0200
	ex	(sp),hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:596: return resp;
	ld	l,-8 (ix)
	jr	00141$
00137$:
;sys_sms.c:599: g_set_pal(&buff[pal_pos], 0, COVER_PAL_SIZE);
	ld	l, d
	ld	h, e
	add	hl,bc
	ex	de,hl
	ld	hl,#0x1000
	push	hl
	push	de
	call	_g_set_pal
	pop	af
	pop	af
	jr	00140$
00139$:
;sys_sms.c:601: g_set_pal(pal_sms, 0, COVER_PAL_SIZE);
	ld	de,#_pal_sms
	ld	hl,#0x1000
	push	hl
	push	de
	call	_g_set_pal
	pop	af
	pop	af
00140$:
;sys_sms.c:604: g_set_vdp_reg(VDP_REG_MODE2, VDP_MOD2_BLK);
	ld	hl,#0x4001
	push	hl
	call	_g_set_vdp_reg
;sys_sms.c:605: osReleaseRam(512);
	ld	hl, #0x0200
	ex	(sp),hl
	call	_osReleaseRam
	pop	af
;sys_sms.c:606: return 0;
	ld	l,#0x00
00141$:
	ld	sp,ix
	pop	ix
	ret
_guiLoadCover_end::
;sys_sms.c:609: void guiClearCover() {
;	---------------------------------
; Function guiClearCover
; ---------------------------------
_guiClearCover_start::
_guiClearCover:
;sys_sms.c:611: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
;sys_sms.c:612: gFillRect(0, COVER_X, COVER_Y, COVER_MAX_W, COVER_MAX_H);
	ld	hl, #0x120E
	ex	(sp),hl
	ld	hl,#0x0312
	push	hl
	ld	hl,#0x0000
	push	hl
	call	_gFillRect
	pop	af
	pop	af
	pop	af
;sys_sms.c:613: cover_loaded_w = 0;
	ld	hl,#_cover_loaded_w + 0
	ld	(hl), #0x00
;sys_sms.c:614: cover_loaded_h = 0;
	ld	hl,#_cover_loaded_h + 0
	ld	(hl), #0x00
	ret
_guiClearCover_end::
;sys_sms.c:617: void guiPutCoverMap() {
;	---------------------------------
; Function guiPutCoverMap
; ---------------------------------
_guiPutCoverMap_start::
_guiPutCoverMap:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
;sys_sms.c:624: if (cover_loaded_w == 0 || cover_loaded_h == 0)return;
	ld	a,(#_cover_loaded_w + 0)
	or	a, a
	jp	Z,00112$
	ld	a,(#_cover_loaded_h + 0)
	or	a, a
	jr	Z,00112$
;sys_sms.c:626: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
;sys_sms.c:627: tile = COVER_TILE_BASE;
	ld	de,#0x00A0
;sys_sms.c:628: for (y = 0; y < cover_loaded_h; y++) {
	ld	-4 (ix),#0x00
00110$:
	ld	hl,#_cover_loaded_h
	ld	a,-4 (ix)
	sub	a, (hl)
	jr	NC,00112$
;sys_sms.c:629: gSetXY(COVER_X, COVER_Y + y);
	ld	a,-4 (ix)
	add	a, #0x03
	push	de
	ld	d,a
	ld	e,#0x12
	push	de
	call	_gSetXY
	pop	af
	pop	de
;sys_sms.c:630: ptr = (u16 *) & gfx_buff[g_ptr];
	ld	hl,(_g_ptr)
	add	hl, hl
	ld	bc,#_gfx_buff
	add	hl,bc
	ld	-2 (ix),l
	ld	-1 (ix),h
;sys_sms.c:631: for (x = 0; x < cover_loaded_w; x++) {
	ld	-3 (ix),#0x00
00107$:
	ld	hl,#_cover_loaded_w
	ld	a,-3 (ix)
	sub	a, (hl)
	jr	NC,00119$
;sys_sms.c:632: *ptr++ = tile++ | g_current_pal;
	ld	b,e
	ld	c,d
	inc	de
	ld	a,b
	ld	hl,#_g_current_pal + 0
	or	a,(hl)
	ld	b,a
	ld	a,c
	ld	hl,#_g_current_pal + 1
	or	a,(hl)
	ld	c,a
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	(hl),b
	inc	hl
	ld	(hl),c
	ld	a,-2 (ix)
	add	a, #0x02
	ld	-2 (ix),a
	ld	a,-1 (ix)
	adc	a, #0x00
	ld	-1 (ix),a
;sys_sms.c:631: for (x = 0; x < cover_loaded_w; x++) {
	inc	-3 (ix)
	jr	00107$
00119$:
;sys_sms.c:628: for (y = 0; y < cover_loaded_h; y++) {
	inc	-4 (ix)
	jr	00110$
00112$:
	ld	sp,ix
	pop	ix
	ret
_guiPutCoverMap_end::
;sys_sms.c:637: void guiResetCoverCache() {
;	---------------------------------
; Function guiResetCoverCache
; ---------------------------------
_guiResetCoverCache_start::
_guiResetCoverCache:
;sys_sms.c:639: sysMemSet(cover_miss, 0, (OS_MAX_DIR_SIZE + 7) / 8);
	ld	de,#_cover_miss
	ld	hl,#0x0040
	push	hl
	xor	a, a
	push	af
	inc	sp
	push	de
	call	_sysMemSet
	pop	af
	pop	af
	inc	sp
	ret
_guiResetCoverCache_end::
;sys_sms.c:642: u8 guiGetCoverMiss(u16 selector) {
;	---------------------------------
; Function guiGetCoverMiss
; ---------------------------------
_guiGetCoverMiss_start::
_guiGetCoverMiss:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys_sms.c:644: if (selector >= OS_MAX_DIR_SIZE)return 0;
	ld	a,5 (ix)
	and	a, #0xFE
	jr	Z,00102$
	ld	l,#0x00
	jr	00103$
00102$:
;sys_sms.c:645: return cover_miss[selector >> 3] & (1 << (selector & 7));
	ld	hl,#_cover_miss
	ld	e,4 (ix)
	ld	d,5 (ix)
	ld	b,#0x03
00109$:
	srl	d
	rr	e
	djnz	00109$
	add	hl,de
	ld	d,(hl)
	ld	a,4 (ix)
	and	a, #0x07
	ld	b,a
	push	af
	ld	hl,#0x0001
	pop	af
	inc	b
	jr	00111$
00110$:
	add	hl, hl
00111$:
	djnz	00110$
	ld	a,l
	and	a, d
	ld	l,a
00103$:
	pop	ix
	ret
_guiGetCoverMiss_end::
;sys_sms.c:648: void guiSetCoverMiss(u16 selector) {
;	---------------------------------
; Function guiSetCoverMiss
; ---------------------------------
_guiSetCoverMiss_start::
_guiSetCoverMiss:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys_sms.c:650: if (selector >= OS_MAX_DIR_SIZE)return;
	ld	a,5 (ix)
	and	a, #0xFE
	jr	NZ,00103$
;sys_sms.c:651: cover_miss[selector >> 3] |= 1 << (selector & 7);
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	b,#0x03
00109$:
	srl	h
	rr	l
	djnz	00109$
	ld	de,#_cover_miss
	add	hl,de
	ld	d,(hl)
	ld	a,4 (ix)
	and	a, #0x07
	ld	b,a
	push	af
	ld	e,#0x01
	ld	c,#0x00
	pop	af
	inc	b
	jr	00111$
00110$:
	sla	e
	rl	c
00111$:
	djnz	00110$
	ld	a,e
	or	a, d
	ld	(hl),a
00103$:
	pop	ix
	ret
_guiSetCoverMiss_end::
;sys_sms.c:654: u8 guiDrawMenu(u8 *str[], u16 def_select) {
;	---------------------------------
; Function guiDrawMenu
; ---------------------------------
_guiDrawMenu_start::
_guiDrawMenu:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-22
	add	hl,sp
	ld	sp,hl
;sys_sms.c:661: u16 selector = def_select;
	ld	a,6 (ix)
	ld	-22 (ix),a
	ld	a,7 (ix)
	ld	-21 (ix),a
;sys_sms.c:663: u8 passo = 2;
	ld	-20 (ix),#0x02
;sys_sms.c:665: while (str[items] != 0)items++;
	ld	bc,#0x0000
00101$:
	ld	l, c
	ld	h, b
	add	hl, hl
	ld	e,4 (ix)
	ld	d,5 (ix)
	add	hl,de
	ld	d,(hl)
	inc	hl
	ld	a, (hl)
	or	a,d
	jr	Z,00103$
	inc	bc
	jr	00101$
00103$:
;sys_sms.c:666: items--;
	ld	a,c
	add	a,#0xFF
	ld	-17 (ix),a
	ld	a,b
	adc	a,#0xFF
	ld	-16 (ix),a
;sys_sms.c:668: w = 0;
	ld	-13 (ix),#0x00
	ld	-12 (ix),#0x00
;sys_sms.c:669: for (i = 0; i < items + 1; i++) {
	ld	a,-17 (ix)
	add	a, #0x01
	ld	-7 (ix),a
	ld	a,-16 (ix)
	adc	a, #0x00
	ld	-6 (ix),a
	ld	-11 (ix),#0x00
	ld	-10 (ix),#0x00
00124$:
	ld	a,-11 (ix)
	sub	a, -7 (ix)
	ld	a,-10 (ix)
	sbc	a, -6 (ix)
	jr	NC,00106$
;sys_sms.c:671: h = str_length(str[i]);
	ld	a,-11 (ix)
	ld	-9 (ix),a
	ld	a,-10 (ix)
	ld	-8 (ix),a
	sla	-9 (ix)
	rl	-8 (ix)
	ld	a,4 (ix)
	add	a, -9 (ix)
	ld	-9 (ix),a
	ld	a,5 (ix)
	adc	a, -8 (ix)
	ld	-8 (ix),a
	ld	l,-9 (ix)
	ld	h,-8 (ix)
	ld	e,(hl)
	inc	hl
	ld	d,(hl)
	push	de
	call	_str_length
	pop	af
	ld	-19 (ix),l
	ld	-18 (ix),#0x00
;sys_sms.c:672: if (h > w)w = h;
	ld	a,-13 (ix)
	sub	a, -19 (ix)
	ld	a,-12 (ix)
	sbc	a, -18 (ix)
	jr	NC,00125$
	ld	a,-19 (ix)
	ld	-13 (ix),a
	ld	a,-18 (ix)
	ld	-12 (ix),a
00125$:
;sys_sms.c:669: for (i = 0; i < items + 1; i++) {
	inc	-11 (ix)
	jr	NZ,00124$
	inc	-10 (ix)
	jr	00124$
00106$:
;sys_sms.c:675: h = items;
	ld	a,-17 (ix)
	ld	-19 (ix),a
	ld	a,-16 (ix)
	ld	-18 (ix),a
;sys_sms.c:676: if (h > 9) {
	ld	a,#0x09
	cp	a, -17 (ix)
	ld	a,#0x00
	sbc	a, -16 (ix)
	jr	NC,00108$
;sys_sms.c:677: passo = 1; //lista grande: sem linha vazia entre os itens, cabem 18
	ld	-20 (ix),#0x01
	jr	00109$
00108$:
;sys_sms.c:679: h += h;
	ld	a,-17 (ix)
	ld	-19 (ix),a
	ld	a,-16 (ix)
	ld	-18 (ix),a
	sla	-19 (ix)
	rl	-18 (ix)
00109$:
;sys_sms.c:681: h++;
	inc	-19 (ix)
	jr	NZ,00192$
	inc	-18 (ix)
00192$:
;sys_sms.c:682: x = (gScreenW() - w) / 2;
	call	_gScreenW
	ld	h,#0x00
	ld	a,l
	sub	a, -13 (ix)
	ld	e,a
	ld	a,h
	sbc	a, -12 (ix)
	ld	d,a
	srl	d
	rr	e
;sys_sms.c:683: y = (gScreenH() - h) / 2 - 1;
	push	de
	call	_gScreenH
	pop	de
	ld	b,#0x00
	ld	a,l
	sub	a, -19 (ix)
	ld	h,a
	ld	a,b
	sbc	a, -18 (ix)
	ld	l,a
	srl	l
	rr	h
	ld	a,h
	add	a,#0xFF
	ld	-15 (ix),a
	ld	a,l
	adc	a,#0xFF
	ld	-14 (ix),a
;sys_sms.c:685: guiDrawForm(x, y, w, h);
	ld	l,-19 (ix)
	ld	h,-18 (ix)
	push	hl
	ld	l,-13 (ix)
	ld	h,-12 (ix)
	push	hl
	ld	l,-15 (ix)
	ld	h,-14 (ix)
	push	hl
	push	de
	call	_guiDrawForm
	pop	af
	pop	af
	pop	af
;sys_sms.c:688: gSetPal(3);
	ld	hl, #0x0003
	ex	(sp),hl
	call	_gSetPal
	pop	af
;sys_sms.c:689: gDrawStringCx(str[0], y - 1);
	ld	b,-15 (ix)
	dec	b
	ld	a,4 (ix)
	ld	-9 (ix),a
	ld	a,5 (ix)
	ld	-8 (ix),a
	ld	l,-9 (ix)
	ld	h,-8 (ix)
	ld	e,(hl)
	inc	hl
	ld	d,(hl)
	push	bc
	inc	sp
	push	de
	call	_gDrawStringCx
	pop	af
	inc	sp
;sys_sms.c:691: y += 2;
	ld	a,-15 (ix)
	add	a, #0x02
	ld	-15 (ix),a
	ld	a,-14 (ix)
	adc	a, #0x00
	ld	-14 (ix),a
	ld	a,-17 (ix)
	add	a,#0xFF
	ld	-7 (ix),a
	ld	a,-16 (ix)
	adc	a,#0xFF
	ld	-6 (ix),a
00129$:
;sys_sms.c:694: w = y;
	ld	a,-15 (ix)
	ld	-13 (ix),a
	ld	a,-14 (ix)
	ld	-12 (ix),a
;sys_sms.c:695: for (i = 0; i < items; i++) {
	ld	-11 (ix),#0x00
	ld	-10 (ix),#0x00
00127$:
	ld	a,-11 (ix)
	sub	a, -17 (ix)
	ld	a,-10 (ix)
	sbc	a, -16 (ix)
	jp	NC,00113$
;sys_sms.c:697: if (selector == i) {
	ld	a,-22 (ix)
	sub	a, -11 (ix)
	jr	NZ,00111$
	ld	a,-21 (ix)
	sub	a, -10 (ix)
	jr	NZ,00111$
;sys_sms.c:698: gSetPal(2);
	ld	hl,#0x0002
	push	hl
	call	_gSetPal
	pop	af
	jr	00112$
00111$:
;sys_sms.c:700: gSetPal(0);
	ld	hl,#0x0000
	push	hl
	call	_gSetPal
	pop	af
00112$:
;sys_sms.c:702: gDrawStringCx(str[i + 1], w);
	ld	a,-13 (ix)
	ld	-3 (ix),a
	ld	a,-11 (ix)
	add	a, #0x01
	ld	-2 (ix),a
	ld	a,-10 (ix)
	adc	a, #0x00
	ld	-1 (ix),a
	ld	a,-2 (ix)
	ld	-5 (ix),a
	ld	a,-1 (ix)
	ld	-4 (ix),a
	sla	-5 (ix)
	rl	-4 (ix)
	ld	a,-9 (ix)
	add	a, -5 (ix)
	ld	-5 (ix),a
	ld	a,-8 (ix)
	adc	a, -4 (ix)
	ld	-4 (ix),a
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	ld	a,(hl)
	ld	-5 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-4 (ix),a
	ld	a,-3 (ix)
	push	af
	inc	sp
	ld	l,-5 (ix)
	ld	h,-4 (ix)
	push	hl
	call	_gDrawStringCx
	pop	af
	inc	sp
;sys_sms.c:703: w += passo;
	ld	h,-20 (ix)
	ld	l,#0x00
	ld	a,-13 (ix)
	add	a, h
	ld	-13 (ix),a
	ld	a,-12 (ix)
	adc	a, l
	ld	-12 (ix),a
;sys_sms.c:695: for (i = 0; i < items; i++) {
	ld	h,-2 (ix)
	ld	l,-1 (ix)
	ld	-11 (ix),h
	ld	-10 (ix),l
	jp	00127$
00113$:
;sys_sms.c:706: gRepaint();
	call	_gRepaint
;sys_sms.c:708: sysJoyWait();
	call	_sysJoyWait
;sys_sms.c:710: if (joy & JOY_U) {
	ld	hl,#_joy+0
	bit	0, (hl)
	jr	Z,00115$
;sys_sms.c:711: selector = selector == 0 ? items - 1 : selector - 1;
	ld	a,-21 (ix)
	or	a, -22 (ix)
	sub	a,#0x01
	ld	a,#0x00
	rla
	or	a, a
	jr	Z,00133$
	ld	l,-7 (ix)
	ld	h,-6 (ix)
	jr	00134$
00133$:
	ld	l,-22 (ix)
	ld	h,-21 (ix)
	dec	hl
00134$:
	inc	sp
	inc	sp
	push	hl
00115$:
;sys_sms.c:714: if (joy & JOY_D) {
	ld	hl,#_joy+0
	bit	1, (hl)
	jr	Z,00117$
;sys_sms.c:715: selector = selector == items - 1 ? 0 : selector + 1;
	ld	a,-22 (ix)
	sub	a, -7 (ix)
	jr	NZ,00135$
	ld	a,-21 (ix)
	sub	a, -6 (ix)
	jr	NZ,00135$
	ld	hl,#0x0000
	jr	00136$
00135$:
	pop	hl
	push	hl
	inc	hl
00136$:
	inc	sp
	inc	sp
	push	hl
00117$:
;sys_sms.c:718: if ((joy & JOY_A)) {
	ld	hl,#_joy+0
	bit	5, (hl)
	jr	Z,00119$
;sys_sms.c:719: return 0xff;
	ld	l,#0xFF
	jr	00131$
00119$:
;sys_sms.c:722: if ((joy & JOY_B)) {
	ld	hl,#_joy+0
	bit	4, (hl)
	jp	Z,00129$
;sys_sms.c:723: return selector;
	ld	l,-22 (ix)
00131$:
	ld	sp,ix
	pop	ix
	ret
_guiDrawMenu_end::
;sys_sms.c:730: void guiDrawForm(u16 x, u16 y, u16 w, u16 h) {
;	---------------------------------
; Function guiDrawForm
; ---------------------------------
_guiDrawForm_start::
_guiDrawForm:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys_sms.c:732: gSetPal(1);
	ld	hl,#0x0001
	push	hl
	call	_gSetPal
	pop	af
;sys_sms.c:733: gFillRect(2, x - 1, y - 1, w + 2, h + 2);
	ld	h,10 (ix)
	inc	h
	inc	h
	ld	b,8 (ix)
	inc	b
	inc	b
	ld	e,6 (ix)
	ld	c,e
	dec	c
	ld	d,4 (ix)
	dec	d
	push	bc
	push	de
	push	hl
	inc	sp
	push	bc
	push	de
	inc	sp
	ld	hl,#0x0002
	push	hl
	call	_gFillRect
	pop	af
	pop	af
	pop	af
	pop	de
	pop	bc
;sys_sms.c:736: gFillRect('-', x - 1, y, w + 2, 1);
	ld	a,#0x01
	push	af
	inc	sp
	push	bc
	inc	sp
	ld	a,e
	push	af
	inc	sp
	push	de
	inc	sp
	ld	hl,#0x002D
	push	hl
	call	_gFillRect
	pop	af
	pop	af
	pop	af
	pop	ix
	ret
_guiDrawForm_end::
;sys_sms.c:741: u8 guiGetMaxRows() {
;	---------------------------------
; Function guiGetMaxRows
; ---------------------------------
_guiGetMaxRows_start::
_guiGetMaxRows:
;sys_sms.c:742: return SYS_BR_ROWS;
	ld	iy,#_SYS_BR_ROWS
	ld	l,0 (iy)
	ret
_guiGetMaxRows_end::
;sys_sms.c:752: u8 gScreenW() {
;	---------------------------------
; Function gScreenW
; ---------------------------------
_gScreenW_start::
_gScreenW:
;sys_sms.c:753: return G_SCREEN_W;
	ld	l,#0x20
	ret
_gScreenW_end::
;sys_sms.c:756: u8 gScreenH() {
;	---------------------------------
; Function gScreenH
; ---------------------------------
_gScreenH_start::
_gScreenH:
;sys_sms.c:757: return G_SCREEN_H;
	ld	l,#0x1C
	ret
_gScreenH_end::
;sys_sms.c:760: void gSetPal(u16 pal) {
;	---------------------------------
; Function gSetPal
; ---------------------------------
_gSetPal_start::
_gSetPal:
;sys_sms.c:762: if (pal == 2 || pal == 4) {
	ld	iy,#2
	add	iy,sp
	ld	a,0 (iy)
	sub	a, #0x02
	jr	NZ,00110$
	ld	a,1 (iy)
	or	a, a
	jr	Z,00101$
00110$:
	ld	a,0 (iy)
	sub	a, #0x04
	jr	NZ,00102$
	ld	a,1 (iy)
	or	a, a
	jr	NZ,00102$
00101$:
;sys_sms.c:763: g_current_pal = 1 << 11;
	ld	hl,#_g_current_pal + 0
	ld	(hl), #0x00
	ld	hl,#_g_current_pal + 1
	ld	(hl), #0x08
	ret
00102$:
;sys_sms.c:765: g_current_pal = 0;
	ld	hl,#_g_current_pal + 0
	ld	(hl), #0x00
	ld	hl,#_g_current_pal + 1
	ld	(hl), #0x00
	ret
_gSetPal_end::
;sys_sms.c:770: void gAppendStringMl(u8 *str, u16 len) {
;	---------------------------------
; Function gAppendStringMl
; ---------------------------------
_gAppendStringMl_start::
_gAppendStringMl:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	dec	sp
;sys_sms.c:773: u16 *ptr = (u16 *) & gfx_buff[g_ptr];
	ld	hl,(_g_ptr)
	add	hl, hl
	ld	de,#_gfx_buff
	add	hl,de
	ex	de,hl
;sys_sms.c:776: while (*str != 0 && len != 0) {
	ld	a,4 (ix)
	ld	-2 (ix),a
	ld	a,5 (ix)
	ld	-1 (ix),a
	ld	-5 (ix),#0x00
	ld	c,6 (ix)
	ld	b,7 (ix)
00102$:
	ld	l,-2 (ix)
	ld	h,-1 (ix)
	ld	l,(hl)
	ld	a,l
	or	a, a
	jr	Z,00104$
	ld	a,b
	or	a,c
	jr	Z,00104$
;sys_sms.c:777: *ptr++ = *str++ | g_current_pal;
	inc	-2 (ix)
	jr	NZ,00117$
	inc	-1 (ix)
00117$:
	ld	-4 (ix),l
	ld	-3 (ix),#0x00
	ld	a,-4 (ix)
	ld	hl,#_g_current_pal + 0
	or	a,(hl)
	ld	-4 (ix),a
	ld	a,-3 (ix)
	ld	hl,#_g_current_pal + 1
	or	a,(hl)
	ld	-3 (ix),a
	ld	l, e
	ld	h, d
	ld	a,-4 (ix)
	ld	(hl),a
	inc	hl
	ld	a,-3 (ix)
	ld	(hl),a
	inc	de
	inc	de
;sys_sms.c:778: str_len++;
	inc	-5 (ix)
;sys_sms.c:779: len--;
	dec	bc
	jr	00102$
00104$:
;sys_sms.c:781: g_ptr += str_len;
	ld	d,-5 (ix)
	ld	e,#0x00
	ld	hl,#_g_ptr
	ld	a,(hl)
	add	a, d
	ld	(hl),a
	inc	hl
	ld	a,(hl)
	adc	a, e
	ld	(hl),a
	ld	sp,ix
	pop	ix
	ret
_gAppendStringMl_end::
	.area _CODE
	.area _INITIALIZER
	.area _CABS (ABS)
