;--------------------------------------------------------
; File Created by SDCC : free open source ANSI-C Compiler
; Version 3.3.0 #8604 (May 11 2013) (MINGW64)
; This file was generated Mon Dec 28 01:15:48 2026
;--------------------------------------------------------
	.module browser
	.optsdcc -mz80
	
;--------------------------------------------------------
; Public variables in this module
;--------------------------------------------------------
	.globl _browser
	.globl _guiGetMaxRows
	.globl _guiDrawBrowser
	.globl _sysJoyWait
	.globl _osExitBrowser
	.globl _osMainMenu
	.globl _osStartGame
	.globl _osFileMenu
	.globl _fat_get_full_record
	.globl _fat_load_dir
	.globl _sel_stack
	.globl _br_rec
;--------------------------------------------------------
; special function registers
;--------------------------------------------------------
;--------------------------------------------------------
; ram data
;--------------------------------------------------------
	.area _DATA
_br_rec::
	.ds 229
_sel_stack::
	.ds 64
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
;browser.c:13: u8 browser() {
;	---------------------------------
; Function browser
; ---------------------------------
_browser_start::
_browser:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-26
	add	hl,sp
	ld	sp,hl
;browser.c:26: selector = 0;
	ld	-20 (ix),#0x00
	ld	-19 (ix),#0x00
;browser.c:27: rows = guiGetMaxRows();
	call	_guiGetMaxRows
	ld	-25 (ix),l
;browser.c:28: full_repaint = 2;
	ld	-26 (ix),#0x02
;browser.c:29: current_dir = 0;
	xor	a, a
	ld	-11 (ix),a
	ld	-10 (ix),a
	ld	-9 (ix),a
	ld	-8 (ix),a
;browser.c:30: sel_stack_ptr = 0;
	ld	-24 (ix),#0x00
	ld	-23 (ix),#0x00
00163$:
;browser.c:34: if (full_repaint == 2) {
	ld	a,-26 (ix)
	sub	a, #0x02
	jr	NZ,00104$
;browser.c:35: resp = fat_load_dir(current_dir);
	ld	l,-9 (ix)
	ld	h,-8 (ix)
	push	hl
	ld	l,-11 (ix)
	ld	h,-10 (ix)
	push	hl
	call	_fat_load_dir
	pop	af
	pop	af
;browser.c:36: if (resp)return resp;
	ld	-18 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00104$
	ld	l,-18 (ix)
	jp	00164$
00104$:
;browser.c:39: resp = guiDrawBrowser(full_repaint, selector);
	ld	l,-20 (ix)
	ld	h,-19 (ix)
	push	hl
	ld	a,-26 (ix)
	push	af
	inc	sp
	call	_guiDrawBrowser
	pop	af
	inc	sp
;browser.c:40: if (resp)return resp;
	ld	-18 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00106$
	ld	l,-18 (ix)
	jp	00164$
00106$:
;browser.c:41: full_repaint = 0;
	ld	-26 (ix),#0x00
;browser.c:42: sysJoyWait();
	call	_sysJoyWait
;browser.c:44: if ((joy & JOY_U) == JOY_U) {
	ld	a,(#_joy + 0)
	and	a, #0x01
	ld	d,a
	ld	e,#0x00
;browser.c:45: page = selector / rows * rows;
	ld	a,-25 (ix)
	ld	-4 (ix),a
	ld	-3 (ix),#0x00
;browser.c:47: sub_sel = sub_sel == 0 ? rows - 1 : sub_sel - 1;
	ld	a,-25 (ix)
	ld	-13 (ix),a
	ld	-12 (ix),#0x00
;browser.c:49: if (selector >= fat_dir_size && fat_dir_size > 0)selector = fat_dir_size - 1;
	ld	a,(#_fat_dir_size + 0)
	add	a,#0xFF
	ld	-2 (ix),a
	ld	a,(#_fat_dir_size + 1)
	adc	a,#0xFF
	ld	-1 (ix),a
;browser.c:45: page = selector / rows * rows;
	push	de
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	ld	l,-20 (ix)
	ld	h,-19 (ix)
	push	hl
	call	__divuint_rrx_s
	pop	af
	pop	af
	ld	c,-4 (ix)
	ld	b,-3 (ix)
	push	bc
	push	hl
;browser.c:44: if ((joy & JOY_U) == JOY_U) {
	call	__mulint_rrx_s
	pop	af
	pop	af
	ld	-6 (ix),h
	ld	-7 (ix),l
	pop	de
	dec	d
	jp	NZ,00111$
	ld	a,e
	or	a, a
	jp	NZ,00111$
;browser.c:45: page = selector / rows * rows;
	ld	a,-7 (ix)
	ld	-17 (ix),a
	ld	a,-6 (ix)
	ld	-16 (ix),a
;browser.c:46: sub_sel = selector - page;
	ld	a,-20 (ix)
	sub	a, -17 (ix)
	ld	h,a
	ld	a,-19 (ix)
	sbc	a, -16 (ix)
	ld	-22 (ix), h
;browser.c:47: sub_sel = sub_sel == 0 ? rows - 1 : sub_sel - 1;
	ld	-21 (ix), a
	or	a, -22 (ix)
	sub	a,#0x01
	ld	a,#0x00
	rla
	ld	-5 (ix), a
	or	a, a
	jr	Z,00166$
	ld	a,-13 (ix)
	add	a,#0xFF
	ld	-15 (ix),a
	ld	a,-12 (ix)
	adc	a,#0xFF
	ld	-14 (ix),a
	jr	00167$
00166$:
	ld	a,-22 (ix)
	add	a,#0xFF
	ld	-15 (ix),a
	ld	a,-21 (ix)
	adc	a,#0xFF
	ld	-14 (ix),a
00167$:
	ld	a,-15 (ix)
	ld	-22 (ix),a
	ld	a,-14 (ix)
	ld	-21 (ix),a
;browser.c:48: selector = page + sub_sel;
	ld	a,-17 (ix)
	add	a, -22 (ix)
	ld	h,a
	ld	a,-16 (ix)
	adc	a, -21 (ix)
	ld	-20 (ix), h
	ld	-19 (ix), a
;browser.c:49: if (selector >= fat_dir_size && fat_dir_size > 0)selector = fat_dir_size - 1;
	ld	hl,#_fat_dir_size
	ld	a,-20 (ix)
	sub	a, (hl)
	ld	a,-19 (ix)
	inc	hl
	sbc	a, (hl)
	jp	C,00163$
	ld	a,(#_fat_dir_size + 1)
	ld	hl,#_fat_dir_size + 0
	or	a,(hl)
	jp	Z,00163$
	ld	a,-2 (ix)
	ld	-20 (ix),a
	ld	a,-1 (ix)
	ld	-19 (ix),a
;browser.c:50: continue;
	jp	00163$
00111$:
;browser.c:53: if ((joy & JOY_D) == JOY_D) {
	ld	a,(#_joy + 0)
	and	a, #0x02
	ld	h,a
	ld	l,#0x00
	ld	a,h
	sub	a,#0x02
	jp	NZ,00117$
	or	a,l
	jr	NZ,00117$
;browser.c:54: page = selector / rows * rows;
	ld	a,-7 (ix)
	ld	-17 (ix),a
	ld	a,-6 (ix)
	ld	-16 (ix),a
;browser.c:55: sub_sel = selector - page;
	ld	a,-20 (ix)
	sub	a, -17 (ix)
	ld	-15 (ix),a
	ld	a,-19 (ix)
	sbc	a, -16 (ix)
	ld	-14 (ix),a
	ld	a,-15 (ix)
	ld	-22 (ix),a
	ld	a,-14 (ix)
	ld	-21 (ix),a
;browser.c:56: sub_sel++;
	inc	-22 (ix)
	jr	NZ,00273$
	inc	-21 (ix)
00273$:
;browser.c:57: if (sub_sel >= rows)sub_sel = 0;
	ld	a,-22 (ix)
	sub	a, -4 (ix)
	ld	a,-21 (ix)
	sbc	a, -3 (ix)
	jr	C,00113$
	ld	-22 (ix),#0x00
	ld	-21 (ix),#0x00
00113$:
;browser.c:58: selector = page + sub_sel;
	ld	a,-17 (ix)
	add	a, -22 (ix)
	ld	h,a
	ld	a,-16 (ix)
	adc	a, -21 (ix)
	ld	-20 (ix), h
	ld	-19 (ix), a
;browser.c:59: if (selector >= fat_dir_size)selector = page;
	ld	hl,#_fat_dir_size
	ld	a,-20 (ix)
	sub	a, (hl)
	ld	a,-19 (ix)
	inc	hl
	sbc	a, (hl)
	jp	C,00163$
	ld	a,-17 (ix)
	ld	-20 (ix),a
	ld	a,-16 (ix)
	ld	-19 (ix),a
;browser.c:60: continue;
	jp	00163$
00117$:
;browser.c:63: if ((joy & JOY_R) == JOY_R) {
	ld	a,(#_joy + 0)
	and	a, #0x08
	ld	d,a
	ld	e,#0x00
;browser.c:64: if (fat_dir_size <= rows)continue;
	ld	a,-4 (ix)
	ld	iy,#_fat_dir_size
	sub	a, 0 (iy)
	ld	a,-3 (ix)
	ld	iy,#_fat_dir_size
	sbc	a, 1 (iy)
	ld	a,#0x00
	rla
	ld	-15 (ix),a
;browser.c:67: page += rows;
;browser.c:63: if ((joy & JOY_R) == JOY_R) {
	ld	a,d
	sub	a,#0x08
	jp	NZ,00125$
	or	a,e
	jp	NZ,00125$
;browser.c:64: if (fat_dir_size <= rows)continue;
	ld	a,-15 (ix)
	or	a, a
	jp	Z,00163$
;browser.c:65: page = selector / rows * rows;
	ld	a,-7 (ix)
	ld	-17 (ix),a
	ld	a,-6 (ix)
	ld	-16 (ix),a
;browser.c:66: sub_sel = selector - page;
	ld	a,-20 (ix)
	sub	a, -17 (ix)
	ld	h,a
	ld	a,-19 (ix)
	sbc	a, -16 (ix)
	ld	-22 (ix), h
	ld	-21 (ix), a
;browser.c:67: page += rows;
	ld	a,-17 (ix)
	add	a, -13 (ix)
	ld	-17 (ix),a
	ld	a,-16 (ix)
	adc	a, -12 (ix)
	ld	-16 (ix),a
;browser.c:68: if (page >= fat_dir_size)page = 0;
	ld	hl,#_fat_dir_size
	ld	a,-17 (ix)
	sub	a, (hl)
	ld	a,-16 (ix)
	inc	hl
	sbc	a, (hl)
	jr	C,00121$
	ld	-17 (ix),#0x00
	ld	-16 (ix),#0x00
00121$:
;browser.c:69: selector = page + sub_sel;
	ld	a,-17 (ix)
	add	a, -22 (ix)
	ld	h,a
	ld	a,-16 (ix)
	adc	a, -21 (ix)
	ld	-20 (ix), h
	ld	-19 (ix), a
;browser.c:70: if (selector >= fat_dir_size)selector = fat_dir_size - 1;
	ld	hl,#_fat_dir_size
	ld	a,-20 (ix)
	sub	a, (hl)
	ld	a,-19 (ix)
	inc	hl
	sbc	a, (hl)
	jr	C,00123$
	ld	a,-2 (ix)
	ld	-20 (ix),a
	ld	a,-1 (ix)
	ld	-19 (ix),a
00123$:
;browser.c:71: full_repaint = 1;
	ld	-26 (ix),#0x01
00125$:
;browser.c:77: if ((joy & JOY_L) == JOY_L) {
	ld	a,(#_joy + 0)
	and	a, #0x04
	ld	h,a
	ld	l,#0x00
	ld	a,h
	sub	a,#0x04
	jp	NZ,00134$
	or	a,l
	jp	NZ,00134$
;browser.c:78: if (fat_dir_size <= rows)continue;
	ld	a,-15 (ix)
	or	a, a
	jp	Z,00163$
;browser.c:79: page = selector / rows * rows;
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	ld	l,-20 (ix)
	ld	h,-19 (ix)
	push	hl
	call	__divuint_rrx_s
	pop	af
	pop	af
	ld	c,-4 (ix)
	ld	b,-3 (ix)
	push	bc
	push	hl
	call	__mulint_rrx_s
	pop	af
	pop	af
	ld	-17 (ix),l
	ld	-16 (ix),h
;browser.c:80: sub_sel = selector - page;
	ld	a,-20 (ix)
	sub	a, -17 (ix)
	ld	h,a
	ld	a,-19 (ix)
	sbc	a, -16 (ix)
	ld	-22 (ix), h
	ld	-21 (ix), a
;browser.c:81: if (selector < rows) {
	ld	a,-20 (ix)
	sub	a, -4 (ix)
	ld	a,-19 (ix)
	sbc	a, -3 (ix)
	jr	NC,00131$
;browser.c:82: selector = fat_dir_size / rows * rows + sub_sel;
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	ld	hl,(_fat_dir_size)
	push	hl
	call	__divuint_rrx_s
	pop	af
	pop	af
	ld	-14 (ix),h
	ld	-15 (ix),l
	ld	l,-4 (ix)
	ld	h,-3 (ix)
	push	hl
	ld	l,-15 (ix)
	ld	h,-14 (ix)
	push	hl
	call	__mulint_rrx_s
	pop	af
	pop	af
	ld	-14 (ix),h
	ld	-15 (ix),l
	ld	a,-22 (ix)
	add	a, -15 (ix)
	ld	-15 (ix),a
	ld	a,-21 (ix)
	adc	a, -14 (ix)
	ld	-14 (ix),a
	ld	a,-15 (ix)
	ld	-20 (ix),a
	ld	a,-14 (ix)
	ld	-19 (ix),a
;browser.c:83: if (selector >= fat_dir_size) selector = fat_dir_size - 1;
	ld	hl,#_fat_dir_size
	ld	a,-20 (ix)
	sub	a, (hl)
	ld	a,-19 (ix)
	inc	hl
	sbc	a, (hl)
	jr	C,00132$
	ld	a,-2 (ix)
	ld	-20 (ix),a
	ld	a,-1 (ix)
	ld	-19 (ix),a
	jr	00132$
00131$:
;browser.c:85: selector -= rows;
	ld	a,-20 (ix)
	sub	a, -13 (ix)
	ld	-20 (ix),a
	ld	a,-19 (ix)
	sbc	a, -12 (ix)
	ld	-19 (ix),a
00132$:
;browser.c:87: full_repaint = 1;
	ld	-26 (ix),#0x01
00134$:
;browser.c:92: if ((joy & JOY_B) == JOY_B && fat_dir_size != 0) {
	ld	a,(#_joy + 0)
	and	a, #0x10
	ld	h,a
	ld	l,#0x00
	ld	a,h
	sub	a,#0x10
	jp	NZ,00145$
	or	a,l
	jp	NZ,00145$
	ld	a,(#_fat_dir_size + 1)
	ld	hl,#_fat_dir_size + 0
	or	a,(hl)
	jp	Z,00145$
;browser.c:93: resp = fat_get_full_record(fat_dir[selector], &br_rec);
	ld	de,#_br_rec
	ld	c,-20 (ix)
	ld	b,-19 (ix)
	sla	c
	rl	b
	sla	c
	rl	b
	ld	iy,(_fat_dir)
	add	iy, bc
	ld	l,0 (iy)
	ld	h,1 (iy)
	ld	c,2 (iy)
	ld	b,3 (iy)
	push	de
	push	bc
	push	hl
	call	_fat_get_full_record
	pop	af
	pop	af
	pop	af
;browser.c:94: if (resp)return resp;
	ld	-18 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00136$
	ld	l,-18 (ix)
	jp	00164$
00136$:
;browser.c:96: if (br_rec.is_dir) {
	ld	a,(#_br_rec + 228)
	ld	-15 (ix), a
	or	a, a
	jr	Z,00142$
;browser.c:97: if (sel_stack_ptr >= MAX_SEL_STACK_DEEP)continue;
	ld	a,-24 (ix)
	sub	a, #0x20
	ld	a,-23 (ix)
	sbc	a, #0x00
	jp	NC,00163$
;browser.c:98: current_dir = br_rec.data_clsut;
	ld	de, #_br_rec + 220
	ld	hl, #0x000F
	add	hl, sp
	ex	de, hl
	ld	bc, #0x0004
	ldir
;browser.c:99: full_repaint = 2;
	ld	-26 (ix),#0x02
;browser.c:100: sel_stack[sel_stack_ptr++] = selector;
	ld	a,-24 (ix)
	ld	-15 (ix),a
	ld	a,-23 (ix)
	ld	-14 (ix),a
	inc	-24 (ix)
	jr	NZ,00282$
	inc	-23 (ix)
00282$:
	sla	-15 (ix)
	rl	-14 (ix)
	ld	a,#<(_sel_stack)
	add	a, -15 (ix)
	ld	-15 (ix),a
	ld	a,#>(_sel_stack)
	adc	a, -14 (ix)
	ld	-14 (ix),a
	ld	l,-15 (ix)
	ld	h,-14 (ix)
	ld	a,-20 (ix)
	ld	(hl),a
	inc	hl
	ld	a,-19 (ix)
	ld	(hl),a
;browser.c:101: selector = 0;
	ld	-20 (ix),#0x00
	ld	-19 (ix),#0x00
	jp	00163$
00142$:
;browser.c:103: full_repaint = 2;
	ld	-26 (ix),#0x02
;browser.c:104: resp = osFileMenu(&br_rec);
	ld	hl,#_br_rec
	push	hl
	call	_osFileMenu
	pop	af
;browser.c:105: if (resp)return resp;
	ld	-18 (ix), l
	ld	a, l
	or	a, a
	jp	Z,00163$
	ld	l,-18 (ix)
	jp	00164$
;browser.c:108: continue;
00145$:
;browser.c:111: if ((joy & JOY_A) == JOY_A && sel_stack_ptr == 0) {
	ld	a,(#_joy + 0)
	and	a, #0x20
	ld	h,a
	ld	l,#0x00
	ld	a,h
	sub	a,#0x20
	jr	NZ,00150$
	or	a,l
	jr	NZ,00150$
	ld	a,-23 (ix)
	or	a,-24 (ix)
	jr	NZ,00150$
;browser.c:112: full_repaint = 2;
	ld	-26 (ix),#0x02
;browser.c:113: resp = osExitBrowser();
	call	_osExitBrowser
;browser.c:114: if (resp)return resp;
	ld	-18 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00150$
	ld	l,-18 (ix)
	jp	00164$
00150$:
;browser.c:117: if ((joy & JOY_A) == JOY_A && sel_stack_ptr != 0) {
	ld	iy,#_joy
	ld	a,0 (iy)
	and	a, #0x20
	ld	h,a
	ld	l,#0x00
	ld	a,h
	sub	a,#0x20
	jr	NZ,00153$
	or	a,l
	jr	NZ,00153$
	ld	a,-23 (ix)
	or	a,-24 (ix)
	jr	Z,00153$
;browser.c:119: current_dir = fat_sub_dir_clust;
	ld	hl, #15
	add	hl, sp
	ex	de, hl
	ld	hl, #_fat_sub_dir_clust
	ld	bc, #4
	ldir
;browser.c:120: full_repaint = 2;
	ld	-26 (ix),#0x02
;browser.c:121: selector = sel_stack[--sel_stack_ptr];
	ld	l,-24 (ix)
	ld	h,-23 (ix)
	dec	hl
	ld	-24 (ix),l
	ld	-23 (ix),h
	pop	bc
	pop	hl
	push	hl
	push	bc
	add	hl, hl
	ld	de,#_sel_stack
	add	hl,de
	ld	a,(hl)
	ld	-20 (ix),a
	inc	hl
	ld	a,(hl)
	ld	-19 (ix),a
;browser.c:122: continue;
	jp	00163$
00153$:
;browser.c:129: if ((joy & JOY_SEL) == JOY_SEL) {
	ld	hl,#_joy + 0
	ld	h, (hl)
	res	0, h
	ld	l,#0x00
	ld	a,h
	sub	a,#0xFE
	jr	NZ,00158$
	or	a,l
	jr	NZ,00158$
;browser.c:130: resp = osMainMenu();
	call	_osMainMenu
;browser.c:131: if (resp)return resp;
	ld	-18 (ix), l
	ld	a, l
	or	a, a
	jr	Z,00156$
	ld	l,-18 (ix)
	jr	00164$
00156$:
;browser.c:132: full_repaint = 2;
	ld	-26 (ix),#0x02
;browser.c:133: continue;
	jp	00163$
00158$:
;browser.c:138: if ((joy & JOY_STA) == JOY_STA) {
	ld	hl,#_joy + 0
	ld	h, (hl)
	ld	l,#0x00
	inc	h
	jp	NZ,00163$
	ld	a,l
	or	a, a
	jp	NZ,00163$
;browser.c:139: resp = osStartGame();
	call	_osStartGame
;browser.c:140: return resp;
	ld	-18 (ix), l
00164$:
	ld	sp,ix
	pop	ix
	ret
_browser_end::
	.area _CODE
	.area _INITIALIZER
	.area _CABS (ABS)
