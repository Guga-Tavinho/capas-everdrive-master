;--------------------------------------------------------
; File Created by SDCC : free open source ANSI-C Compiler
; Version 3.3.0 #8604 (May 11 2013) (MINGW64)
; This file was generated Mon Dec 28 01:15:03 2026
;--------------------------------------------------------
	.module sys
	.optsdcc -mz80
	
;--------------------------------------------------------
; Public variables in this module
;--------------------------------------------------------
	.globl _gScreenW
	.globl _gAppendStringMl
	.globl _gSetXY
	.globl _gAppendString
	.globl _gDrawString
	.globl _gDrawStringCx
	.globl _gAppendNum
	.globl _gAppendHex8
	.globl _gAppendHex16
	.globl _gAppendHex16SW
	.globl _gAppendHex32
	.globl _gDrawStringMl
;--------------------------------------------------------
; special function registers
;--------------------------------------------------------
;--------------------------------------------------------
; ram data
;--------------------------------------------------------
	.area _DATA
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
;sys.c:4: void gDrawString(u8 *str, u8 x, u8 y) {
;	---------------------------------
; Function gDrawString
; ---------------------------------
_gDrawString_start::
_gDrawString:
;sys.c:6: gSetXY(x, y);
	ld	hl, #5+0
	add	hl, sp
	ld	a, (hl)
	push	af
	inc	sp
	ld	hl, #5+0
	add	hl, sp
	ld	a, (hl)
	push	af
	inc	sp
	call	_gSetXY
	pop	af
;sys.c:7: gAppendString(str);
	pop	bc
	pop	hl
	push	hl
	push	bc
	push	hl
	call	_gAppendString
	pop	af
	ret
_gDrawString_end::
;sys.c:10: void gDrawStringCx(u8 *str, u8 y) {
;	---------------------------------
; Function gDrawStringCx
; ---------------------------------
_gDrawStringCx_start::
_gDrawStringCx:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys.c:13: while (str[x] != 0)x++;
	ld	bc,#0x0000
00101$:
	ld	l,4 (ix)
	ld	h,5 (ix)
	add	hl,bc
	ld	a,(hl)
	or	a, a
	jr	Z,00103$
	inc	bc
	jr	00101$
00103$:
;sys.c:14: x = (gScreenW() - x) / 2;
	push	bc
	call	_gScreenW
	pop	bc
	ld	h,#0x00
	cp	a, a
	sbc	hl, bc
	srl	h
	rr	l
;sys.c:15: gDrawString(str, x, y);
	ld	d,l
	ld	a,6 (ix)
	push	af
	inc	sp
	push	de
	inc	sp
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_gDrawString
	pop	af
	pop	af
	pop	ix
	ret
_gDrawStringCx_end::
;sys.c:18: void gAppendNum(u32 num) {
;	---------------------------------
; Function gAppendNum
; ---------------------------------
_gAppendNum_start::
_gAppendNum:
	push	ix
	ld	ix,#0
	add	ix,sp
	ld	hl,#-11
	add	hl,sp
	ld	sp,hl
;sys.c:22: u8 *str = (u8 *) & buff[10];
	ld	hl,#0x0000 + 0x000A
	add	hl,sp
;sys.c:25: *str = 0;
	ld	(hl),#0x00
;sys.c:26: if (num == 0)*--str = '0';
	ld	a,7 (ix)
	or	a, 6 (ix)
	or	a, 5 (ix)
	or	a,4 (ix)
	jr	NZ,00111$
	dec	hl
	ld	(hl),#0x30
;sys.c:27: for (i = 0; num != 0; i++) {
00111$:
	ld	c, l
	ld	b, h
00105$:
	ld	a,4 (ix)
	or	a, 5 (ix)
	or	a, 6 (ix)
	or	a, 7 (ix)
	jr	Z,00103$
;sys.c:28: *--str = num % 10 + '0';
	dec	bc
	push	bc
	ld	hl,#0x0000
	push	hl
	ld	hl,#0x000A
	push	hl
	ld	l,6 (ix)
	ld	h,7 (ix)
	push	hl
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	__modulong_rrx_s
	pop	af
	pop	af
	pop	af
	pop	af
	pop	bc
	ld	a,l
	add	a, #0x30
	ld	(bc),a
;sys.c:29: num /= 10;
	push	bc
	ld	hl,#0x0000
	push	hl
	ld	hl,#0x000A
	push	hl
	ld	l,6 (ix)
	ld	h,7 (ix)
	push	hl
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	__divulong_rrx_s
	pop	af
	pop	af
	pop	af
	pop	af
	pop	bc
	ld	4 (ix),l
	ld	5 (ix),h
	ld	6 (ix),e
	ld	7 (ix),d
;sys.c:27: for (i = 0; num != 0; i++) {
	jr	00105$
00103$:
;sys.c:32: gAppendString(str);
	push	bc
	call	_gAppendString
	ld	sp,ix
	pop	ix
	ret
_gAppendNum_end::
;sys.c:36: void gAppendHex8(u8 num) {
;	---------------------------------
; Function gAppendHex8
; ---------------------------------
_gAppendHex8_start::
_gAppendHex8:
	push	ix
	ld	ix,#0
	add	ix,sp
	push	af
	push	af
	push	af
	push	af
;sys.c:40: buff[2] = 0;
	ld	hl,#0x0000
	add	hl,sp
	ld	c,l
	ld	b,h
	inc	hl
	inc	hl
	ld	(hl),#0x00
;sys.c:42: val = num >> 4;
	ld	a,4 (ix)
	rlca
	rlca
	rlca
	rlca
	and	a,#0x0F
	ld	d,a
;sys.c:43: if (val > 9)val += 7;
	ld	a,#0x09
	sub	a, d
	jr	NC,00102$
	ld	a,d
	add	a, #0x07
	ld	d,a
00102$:
;sys.c:44: buff[0] = val + '0';
	ld	a,d
	add	a, #0x30
	ld	(bc),a
;sys.c:45: val = num & 0x0f;
	ld	a,4 (ix)
	and	a, #0x0F
	ld	d,a
;sys.c:46: if (val > 9)val += 7;
	ld	a,#0x09
	sub	a, d
	jr	NC,00104$
	ld	a,d
	add	a, #0x07
	ld	d,a
00104$:
;sys.c:47: buff[1] = val + '0';
	ld	l, c
	ld	h, b
	inc	hl
	ld	a,d
	add	a, #0x30
	ld	(hl),a
;sys.c:49: gAppendString(buff);
	push	de
	push	bc
	call	_gAppendString
	pop	af
	pop	de
	ld	sp,ix
	pop	ix
	ret
_gAppendHex8_end::
;sys.c:52: void gAppendHex16(u16 num) {
;	---------------------------------
; Function gAppendHex16
; ---------------------------------
_gAppendHex16_start::
_gAppendHex16:
;sys.c:54: gAppendHex8(num >> 8);
	ld	iy,#2
	add	iy,sp
	ld	h,1 (iy)
	ld	l,#0x00
	push	hl
	inc	sp
	call	_gAppendHex8
	inc	sp
;sys.c:55: gAppendHex8(num & 0xff);
	ld	iy,#2
	add	iy,sp
	ld	h,0 (iy)
	ld	l,#0x00
	push	hl
	inc	sp
	call	_gAppendHex8
	inc	sp
	ret
_gAppendHex16_end::
;sys.c:58: void gAppendHex16SW(u16 num) {
;	---------------------------------
; Function gAppendHex16SW
; ---------------------------------
_gAppendHex16SW_start::
_gAppendHex16SW:
;sys.c:60: gAppendHex8(num & 0xff);
	ld	iy,#2
	add	iy,sp
	ld	h,0 (iy)
	ld	l,#0x00
	push	hl
	inc	sp
	call	_gAppendHex8
	inc	sp
;sys.c:61: gAppendHex8(num >> 8);
	ld	iy,#2
	add	iy,sp
	ld	h,1 (iy)
	ld	l,#0x00
	push	hl
	inc	sp
	call	_gAppendHex8
	inc	sp
	ret
_gAppendHex16SW_end::
;sys.c:64: void gAppendHex32(u32 num) {
;	---------------------------------
; Function gAppendHex32
; ---------------------------------
_gAppendHex32_start::
_gAppendHex32:
	push	ix
	ld	ix,#0
	add	ix,sp
;sys.c:66: gAppendHex16(num >> 16);
	push	af
	ld	l,4 (ix)
	ld	h,5 (ix)
	ld	d,6 (ix)
	ld	e,7 (ix)
	pop	af
	ld	b,#0x10
00103$:
	srl	e
	rr	d
	rr	h
	rr	l
	djnz	00103$
	push	hl
	call	_gAppendHex16
	pop	af
;sys.c:67: gAppendHex16(num & 0xffff);
	ld	l,4 (ix)
	ld	h,5 (ix)
	push	hl
	call	_gAppendHex16
	pop	af
	pop	ix
	ret
_gAppendHex32_end::
;sys.c:70: void gDrawStringMl(u8 *str, u8 x, u8 y, u16 len) {
;	---------------------------------
; Function gDrawStringMl
; ---------------------------------
_gDrawStringMl_start::
_gDrawStringMl:
;sys.c:72: gSetXY(x, y);
	ld	hl, #5+0
	add	hl, sp
	ld	a, (hl)
	push	af
	inc	sp
	ld	hl, #5+0
	add	hl, sp
	ld	a, (hl)
	push	af
	inc	sp
	call	_gSetXY
	pop	af
;sys.c:73: gAppendStringMl(str, len);
	ld	hl, #6
	add	hl, sp
	ld	c, (hl)
	inc	hl
	ld	b, (hl)
	push	bc
	ld	hl, #4
	add	hl, sp
	ld	c, (hl)
	inc	hl
	ld	b, (hl)
	push	bc
	call	_gAppendStringMl
	pop	af
	pop	af
	ret
_gDrawStringMl_end::
	.area _CODE
	.area _INITIALIZER
	.area _CABS (ABS)
