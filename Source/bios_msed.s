.area	_HEADER (ABS)
.org 	0
    jp	sms_rst

.org	0x08
    reti
.org	0x10
    reti
.org	0x18
    reti
.org	0x20
    reti
.org	0x28
    reti
.org	0x30
    reti
.org	0x38
    reti
.org	0x66
    reti

.org 0x80
.ascii "EDOS"

;jogos sem espaco pela regra geral, com um lugar conferido um a um para o hook de
;pause. fica aqui porque ate 0x200 sobra espaco. por jogo: assinatura do primeiro
;setor (2 bytes), byte em 0x39 e posicao (2 bytes, somada a 0x8000 = hook sem o jp
;final, que nunca roda se a interrupcao comeca com jp, e sem a volta ao menu, ou a
;0xc000 = congela, porque a pausa do proprio jogo so acaba com o botao do console).
;posicao 0 = nao mexer nesse jogo. igual a LISTA em tools/pause_patch.py
pause_lista:
    .db 0xc8, 0xdd, 0x1e, 0x40, 0x00 ;alien 3
    .db 0x4f, 0x52, 0x53, 0x44, 0x00 ;andre agassi tennis
    .db 0x5e, 0x2a, 0xf5, 0x20, 0x5f ;argos no juujiken
    .db 0x33, 0x47, 0xf0, 0x51, 0x80 ;ariel - the little mermaid
    .db 0xac, 0x0a, 0xdb, 0x08, 0x1d ;astro warrior
    .db 0xeb, 0x7a, 0x53, 0x4e, 0x80 ;basket ball nightmare
    .db 0x45, 0xf7, 0xf5, 0x00, 0x00 ;castle, the: limpa a ram ate 0xffff, o que tira o hook do lugar
    .db 0x81, 0x17, 0x2a, 0x18, 0x00 ;champions of europe
    .db 0x96, 0x41, 0x5a, 0x3b, 0xc0 ;championship golf
    .db 0xeb, 0xcf, 0xd7, 0x40, 0x00 ;cheese cat-astrophe starring speedy gonzales
    .db 0xa4, 0x20, 0xe5, 0xe0, 0xc0 ;chuck rock
    .db 0xd7, 0x0c, 0x35, 0x3b, 0xc0 ;chuck rock 2
    .db 0xf4, 0xff, 0xe0, 0x44, 0x00 ;dinobasher starring bignose the caveman
    .db 0x08, 0x6c, 0xdc, 0x40, 0x00 ;doki doki penguin land - uchuu daibouken
    .db 0x48, 0xc6, 0xdc, 0x40, 0x00 ;dragon - the bruce lee story
    .db 0xc2, 0xbf, 0xa8, 0xd0, 0x03 ;f1
    .db 0x2a, 0xdf, 0x3c, 0x20, 0x6a ;gauntlet
    .db 0x2d, 0x23, 0xdb, 0x10, 0x1d ;hang-on & astro warrior
    .db 0xba, 0x9a, 0xdb, 0x80, 0x7f ;hang-on
    .db 0x93, 0xde, 0xb1, 0x40, 0x00 ;home alone
    .db 0x0f, 0x5f, 0x3a, 0x78, 0x00 ;incredible hulk, the
    .db 0x9b, 0xd3, 0xdb, 0x1a, 0x00 ;indiana jones and the last crusade
    .db 0x8a, 0xe0, 0xdb, 0xe8, 0x00 ;james pond 2 - codename robocod
    .db 0xba, 0xbb, 0xf0, 0x22, 0x80 ;jurassic park
    .db 0xf9, 0xf5, 0xd1, 0xb0, 0x00 ;krusty's fun house
    .db 0x0f, 0x37, 0xd2, 0x20, 0x7a ;kung fu kid
    .db 0xa0, 0x51, 0x46, 0x20, 0x7a ;makai retsuden
    .db 0x27, 0xae, 0xdb, 0xe0, 0xc0 ;marble madness
    .db 0x3e, 0x66, 0xfe, 0x3f, 0x00 ;monaco gp
    .db 0x5f, 0x86, 0x43, 0x78, 0x00 ;mortal kombat
    .db 0x13, 0x3f, 0x15, 0x80, 0x00 ;mortal kombat 2
    .db 0x0c, 0xba, 0xdb, 0x20, 0x64 ;outrun 3d
    .db 0x80, 0x48, 0xdc, 0x40, 0x00 ;penguin land
    .db 0xbb, 0x00, 0xe5, 0x1f, 0x00 ;populous
    .db 0xfd, 0xe9, 0x18, 0x40, 0x00 ;running battle
    .db 0x1e, 0x22, 0xf5, 0x20, 0x5f ;rygar
    .db 0x11, 0xbf, 0xdb, 0x08, 0x1d ;sapo xule - s.o.s lagoa poluida
    .db 0x14, 0xf5, 0x73, 0x40, 0x00 ;sonic the hedgehog
    .db 0xdf, 0xcc, 0xdb, 0xa0, 0x00 ;super kick off
    .db 0x20, 0x0b, 0xf5, 0x20, 0x60 ;super tetris
    .db 0x4d, 0x65, 0xe5, 0xe0, 0x00 ;superman - the man of steel
    .db 0xcb, 0x04, 0xf5, 0x37, 0x01 ;the smurfs
    .db 0x71, 0xc7, 0xe1, 0xc0, 0xc3 ;trivial pursuit
    .db 0x62, 0x7a, 0xe5, 0xe0, 0x00 ;wwf wrestlemania - steel cage challenge
    .db 0x25, 0x52, 0xf5, 0x90, 0x00 ;world cup usa 94
    .db 0x03, 0xb9, 0x05, 0x20, 0x5c ;xenon 2
    .db 0x68, 0x9f, 0xc3, 0xd0, 0x7d ;zillion
    .db 0x6f, 0xf7, 0xc3, 0xd0, 0x7d ;zillion
    .db 0x62, 0x9b, 0xb5, 0x20, 0xf0 ;bank panic (sg-1000)
pause_lista_end:
.area	_CODE
.globl _os_ver
_os_ver:
.db 9




VDP_DAT = 0xBE
VDP_CNT = 0xBF

VDP_CRAM = 0b11000000

.globl	_main
.globl _cart_3e

sms_rst:
    di
    ld sp, #0xDFF0
    ld a, (0xc000)
    ld (_cart_3e), a
    jp _main

;ram regs. write only
REG_CFG = 0xfff8
REG_KEY = 0xfff9
REG_BNK_CFG0 = 0xfffa
REG_BNK_CFG1 = 0xfffb
REG_BNK_CFG2 = 0xfffc

REG_SPI = 0x7f00
REG_STATE = 0x7f01
REG_FIFO = 0x7f02
REG_FIRM = 0x7f03

ST_SPI_BUSY = 128
ST_ROM_BUSY = 64
ST_FIFO_RD_BUSY = 32
ST_FIFO_WR_BUSY = 16
ST_DEV_GG = 8

CFG_ROM_REGS_ON = 1
CFG_SPI_SS = 2
CFG_SPI_FULL_SPEED = 4
CFG_CDM_MAP = 8
CFG_AUTO_BUSY = 16
CFG_ROM_WE_OFF = 32
CFG_SMS_MODE = 64

BCFG_ROM_BANK = 2
BCFG_RAM_BANK = 4
BCFG_RAM_NROM = 8

.globl _bi_init
.globl _bi_spi_qq
.globl _bi_spi_q
.globl _bi_spi
.globl _bi_ss_on
.globl _bi_ss_off
.globl _bi_spi_speed_on
.globl _bi_spi_to_ram
.globl _bi_flash_erase
.globl _bi_usb_rd_busy
.globl _bi_usb_wr_busy
.globl _bi_usb_rd_byte
.globl _bi_usb_wr_byte
.globl _bi_spi_to_rom
.globl _bi_start_game
.globl _bi_set_ram_bank
.globl _bi_set_rom_bank
.globl _bi_ram_to_spi
.globl _bi_is_gg_cart
.globl _bi_install_os
.globl _bi_usb_to_rom
.globl _bi_pause_sector
.globl _pause_pos
.globl _pause_org
.globl _pause_len
.globl _pause_slot1
.globl _pause_ult
.globl _pause_hook
.globl _pause_tam
.globl _pause_menu
.globl _pause_tipo
.globl _pause_cdm
.globl _pause_sig
.globl _bi_pause_scan
.globl _bi_menu_grava
.globl _os_cfg
.globl _est_miracle
.globl _est_soma
.globl _est_ficha
.globl _pause_fim
.globl _cheat_tam
.globl _cheat_rom
.globl _cheat_fim
.globl __divulong
.globl __modulong
.globl __divulong_rrx_s
.globl __modulong_rrx_s

.globl _flash_erase_code
.globl _spi_to_rom_code
.globl _usb_to_rom_code

;o mesmo que o stubs.s da biblioteca do sdcc, so com o que a firmware usa. sem isto o
;linker traz junto mais de 1 KB de multiplicacao e divisao que ninguem chama
__divulong_rrx_s:
    jp __divulong
__modulong_rrx_s:
    jp __modulong

_bi_init:
    xor a, a
    ld (REG_KEY), a
    ld a, #0x52
    ld (REG_KEY), a
    ld a, #0x45
    ld (REG_KEY), a
    ld a, #0x4E
    ld (REG_KEY), a

    ld a, #CFG_ROM_REGS_ON
    ld (REG_CFG), a

    ld a, #BCFG_ROM_BANK
    ld (REG_BNK_CFG2), a
    
    ld hl, #bi_flash_erase_code
    ld de, #_flash_erase_code
    ld bc, #128
    ldir

    ld hl, #bi_spi_to_rom_code
    ld de, #_spi_to_rom_code
    ld bc, #128
    ldir

    ld hl, #bi_usb_to_rom_code
    ld de, #_usb_to_rom_code
    ld bc, #128
    ldir

    ret

_bi_spi_q:
_bi_spi:
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld a, 4(ix)
    ld (REG_SPI), a
1$:
    ld a, (REG_STATE)
    rlca
    jr c, 1$
    ld a, (REG_SPI)
    ld l, a

    pop ix
    ret

_bi_spi_qq:
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld a, 4(ix)
    ld (REG_SPI), a
1$:
    ;ld a, (REG_STATE)
    ;rlca
    ;jr c, 1$

    pop ix
    ret


_bi_ss_on:
    ld a, (REG_CFG)
    or a, #CFG_SPI_SS
    ld (REG_CFG), a
    ret

_bi_ss_off:
    ld a, (REG_CFG)
    and a, #~CFG_SPI_SS
    ld (REG_CFG), a
    ret

_bi_spi_speed_on:
    ld a, (REG_CFG)
    or a, #CFG_SPI_FULL_SPEED
    ld (REG_CFG), a
    ret

bi_spi_ff:
    ld a, #0xff
bi_spi_a:
    ld (REG_SPI), a
1$:
    ld a, (REG_STATE)
    rlca
    jr c, 1$
    ld a, (REG_SPI)
    ret



bi_spi_to_ram_256:
    ld de, #REG_SPI
1$:
    nop
    ld a, (de)
    ld (hl), a

    ld a, #0xff
    ld (de), a

    inc hl

    dec c
    jr nz, 1$
    ret

_bi_spi_to_ram:
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld l, 4(ix)
    ld h, 5(ix)
    ld b, 6(ix)
    ld c, #0  
1$:
    ld de, #0
11$:
    call bi_spi_ff
    cp #0xfe
    jr z, 3$
    dec d
    jr nz, 11$
    dec e
    jr nz, 11$
    jr err_fe
3$:
    ld a, #0xff
    ld (REG_SPI), a

    call bi_spi_to_ram_256
    call bi_spi_to_ram_256
       
    call bi_spi_ff
    ;call bi_spi_ff

    dec b
    jr nz, 1$

    ld l, #0

    pop ix
    ret
err_fe:
    ld a, #0xD3
    ld l, a
    pop ix
    ret





_bi_usb_rd_busy:
    ld a, (REG_STATE)
    and a, #ST_FIFO_RD_BUSY
    ld l, a
    ret

_bi_usb_wr_busy:
    ld a, (REG_STATE)
    and a, #ST_FIFO_WR_BUSY
    ld l, a
    ret

_bi_usb_rd_byte:
    ld a, (REG_STATE)
    and a, #ST_FIFO_RD_BUSY
    jr nz, _bi_usb_rd_byte
    ld a, (REG_FIFO)
    ld l, a
    ret


_bi_usb_wr_byte:
    ld a, (REG_STATE)
    and a, #ST_FIFO_WR_BUSY
    jr nz, _bi_usb_wr_byte
    
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld a, 4(ix)
    ld (REG_FIFO), a
    
    pop ix
    ret

;void bi_flash_erase(u32 base_addr, u16 len64k);
_bi_flash_erase:
    push ix
    ld	ix,#0
    add	ix,sp

    ld a, 6(ix)
    ;ld a, #16
    sla a
    sla a
    ld (0xffff), a
    ld b, 8(ix)

    jp _flash_erase_code
bi_flash_erase_code:
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0x80
    ld (0x8aaa), a
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a

    ld c, #4
1$:
    ld a, #0x30
    ld (0x8000), a
    ld (0xa000), a
    ld a, (0xffff)
    inc a
    ld (0xffff), a
    dec c
    jr nz, 1$
    ld c, #4
    dec b
    jr nz, 1$

2$:;wait ry
    ld a, (0x8000)
    ld b, a
    ld a, (0x8000)
    cp a, b
    jr nz, 2$

    pop ix
    ret

;u8 bi_spi_to_rom(void *addr, u16 slen);
_bi_spi_to_rom:
    push ix
    ld	ix,#0
    add	ix,sp

    ld l, 4(ix)
    ld h, 5(ix)
    ld b, 6(ix)

    ld a, (hl)
    
    srl a
    srl a
    srl a
    srl a
    srl a
    ld c, a
    inc hl
    ld a, (hl)
    
    sla a
    sla a
    sla a
    or a, c
    ;ld a, #0
    ld (0xffff), a
    dec hl
    
    ld a, (hl)
    and a, #31
    sla a
    add a, #0x80
    ld h, a
    ld l, #0

    ld de, #REG_SPI
1$:;copy block 512b
    call _spi_to_rom_code
    call bi_spi_ff
    call bi_spi_ff
    dec b
    jr nz, 1$

    ld l, #0
    pop ix

    ret


bi_spi_to_rom_code:
;unlock bypass
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0x20
    ld (0x8aaa), a
1$:;wait fe
    ld a, #0xff
    ld (de), a
2$:
    ld a, (REG_STATE)
    rlca
    jr c, 2$

;copy 512b
    ld a, (de)
    cp a, #0xfe
    jr nz, 1$
3$:
    ld a, #0xff
    ld (de), a

;may be dangerous if rom busy 
    
4$:
    ld a, (REG_STATE) 
    and a, #ST_ROM_BUSY | ST_SPI_BUSY
    jr nz, 4$
    
    ld a, #0xa0
    ld (hl), a
    
    ld a, (de)
    ld (hl), a
    inc l
    jr nz, 3$
    inc h

    ld a, h
    and a, #1
    jr nz, 3$

5$:;block 512b  end. wait ry
    ld a, (REG_STATE) 
    and a, #ST_ROM_BUSY
    jr nz, 5$

;unlock bypass reset
    ld a, #0x90
    ld (0x8000), a
    xor a, a
    ld (0x8000), a

    ld a, h
    cp a, #0xc0
    jr nz, 6$
;inc block 16k
    ld a, (0xffff)
    inc a
    ld (0xffff), a
    ld hl, #0x8000
6$:
    ret





_bi_set_ram_bank:
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld a, 4(ix)
    and a, #1
    sla a
    sla a
    or a, #BCFG_RAM_NROM
    ld (REG_BNK_CFG2), a

    pop ix
    ret


_bi_set_rom_bank:
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld a, 4(ix)
    and a, #1
    sla a
    ld (REG_BNK_CFG2), a

    pop ix
    ret

_bi_ram_to_spi:
    push ix
    ld	ix,#0
    add	ix,sp
    
    ld l, 4(ix)
    ld h, 5(ix)
    ld b, 6(ix)
    ld c, #0

1$:
    call bi_spi_ff
    call bi_spi_ff
    ld a, #0xfc
    call bi_spi_a
2$:
    ld a, (hl)
    call bi_spi_a
    inc hl
    ld a, (hl)
    call bi_spi_a
    inc hl
    dec c
    jr nz, 2$

    call bi_spi_ff
    call bi_spi_ff
    call bi_spi_ff

    and a, #0x1f
    cp a, #0x05
    jr nz, wr_err1

    ld de, #0
3$:
    call bi_spi_ff
    cp a, #0xff
    jr z, 4$
    inc d
    jr nz, 3$
    inc e
    jr nz, 3$
    jr wr_err2

4$:
    dec b
    jr nz, 1$


    ld a, #0xfd
    call bi_spi_a
    ld a, #0xff
    call bi_spi_a
    ld de, #0
5$:
    call bi_spi_ff
    and a, #1
    cp a, #0
    jr nz, 6$
    inc d
    jr nz, 5$
    inc e
    jr nz, 5$
    jr wr_err3

6$:
    
    ld l, #0
    pop ix
    ret

wr_err1:
    ld a, #0xd5
    jr wr_err
wr_err2:
    ld a, #0xd6
    jr wr_err
wr_err3:
    ld a, #0xd7
wr_err:
    ld l, a
    pop ix
    ret


_bi_is_gg_cart:
    ld a, (REG_STATE)
    and a, #ST_DEV_GG
    ld l, a
    ret


;7	Expansion slot enable	SMS2, GG, Genesis
;6	Cartridge slot enable	GG, Genesis
;5	Card slot enable	SMS2, GG, Genesis
;4	RAM enable	 
;3	BIOS ROM enable	Genesis
;2	I/O enable	GG, Genesis
;1	Unknown	 
;0	Unknown	 


_bi_start_game:
    ld hl, #2
    add hl, sp
    ld a, (hl)
    ld hl, #start_game_code
    ld de, #0xc000
    ld bc, #128
    ldir
    jp 0xc000
start_game_code:
    ex af, af'
    ld hl, #0xc100      ;a copia das cores e ajustes, dos remendos, tem de comecar em 0
    ld de, #0xc101
    ld bc, #0xdfef - 0xc100
    ld (hl), l
    ldir
    ex af, af'
    ld b, a
    xor a, a
    ld (0xfffd), a
    inc a
    ld (0xfffe), a
    ld a, #2
    ld (0xffff), a

    ld a, #BCFG_ROM_BANK
    ld (REG_BNK_CFG0), a
    ld (REG_BNK_CFG1), a
    ld (REG_BNK_CFG2), a

    ;ld a, (_r_start_cfg)
    ;ld a, #64 | 32
    ld a, b
    ld (REG_CFG), a
    xor a, a
    ld (REG_KEY), a
    ld sp, #0xDFF0
    
    ;ld a, (0xc800)
    ld a, #~(128 | 64 | 16 | 4)
    ld (0xc000), a
    ;out (0x3e), a

    ;ld a, #~(1 << 6 | 1<< 4 | 1 << 2)
    ;ld (0xc000), a
    ;ld a, #~(1 << 6 | 1<< 4 | 1 << 2)
    ;out (0x3e), a


    jp 0


_bi_install_os:
    ld hl, #install_os_code
    ld de, #0xc000
    ld bc, #256
    ldir
    jp 0xc000
install_os_code:
    xor a, a
    ld (REG_BNK_CFG2), a
    ld a, #4
    ld (0xffff), a

    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0x80
    ld (0x8aaa), a
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0x30
    ld (0x8000), a
1$:;wait erase
    ld a, (REG_STATE)
    and #ST_ROM_BUSY
    jr nz, 1$


2$:;prog block 16k
    ld hl, #0x8000
3$:;AAA AA 555 55 AAA A0 PA PD
    ld a, (REG_STATE)
    and #ST_ROM_BUSY
    jr nz, 3$
    
    ld a, #BCFG_ROM_BANK
    ld (REG_BNK_CFG2), a
    ld a, (hl)
    push af

    xor a, a
    ld (REG_BNK_CFG2), a
    
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0xA0
    ld (0x8aaa), a

    pop af
    ld (hl), a

    inc hl
    ld a, h
    cp a, #0xc0
    jr nz, 3$

    ld a, (0xffff)
    inc a
    ld (0xffff), a
    cp a, #6
    jr nz, 2$

4$:
    ld a, (REG_STATE)
    and #ST_ROM_BUSY
    jr nz, 4$

    ld a, #4
    ld (0xfffd), a
    ld a, #5
    ld (0xfffe), a


    xor a, a
    ld (REG_BNK_CFG0), a
    ld (REG_BNK_CFG1), a
    ld (REG_CFG), a
    ld (REG_KEY), a

    jp 0

;*******************************************************************************
_bi_usb_to_rom:
    push ix
    ld	ix,#0
    add	ix,sp

    ld l, 4(ix)
    ld h, 5(ix)
    ld b, 6(ix)

    ld a, (hl)
    
    srl a
    srl a
    srl a
    srl a
    srl a
    ld c, a
    inc hl
    ld a, (hl)
    
    sla a
    sla a
    sla a
    or a, c
    ;ld a, #0
    ld (0xffff), a
    dec hl
    
    ld a, (hl)
    and a, #31
    sla a
    add a, #0x80
    ld h, a
    ld l, #0

    ld de, #REG_FIFO
1$:;copy block 512b
    call _usb_to_rom_code
    dec b
    jr nz, 1$

    pop ix
    ret


bi_usb_to_rom_code:
;unlock bypass
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0x20
    ld (0x8aaa), a
1$:
    
4$:
    ld a, (REG_STATE) 
    and a, #ST_ROM_BUSY | ST_FIFO_RD_BUSY
    jr nz, 4$

    ld a, #0xa0
    ld (hl), a

    ld a, (de)
    ld (hl), a
    inc l
    jr nz, 1$
    inc h

    ld a, h
    and a, #1
    jr nz, 1$

5$:;block 512b  end. wait ry
    ld a, (REG_STATE) 
    and a, #ST_ROM_BUSY
    jr nz, 5$

;unlock bypass reset
    ld a, #0x90
    ld (0x8000), a
    xor a, a
    ld (0x8000), a

    ld a, h
    cp a, #0xc0
    jr nz, 6$
;inc block 16k
    ld a, (0xffff)
    inc a
    ld (0xffff), a
    ld hl, #0x8000
6$:
    ret

;*******************************************************************************
;u8 bi_pause_sector(u8 *buff, u8 sector, u8 write);
;pause pelo controle: cima+1+2 no controle 1 chama a rotina de pause do proprio
;jogo (0x66), ou congela o jogo se ele nao tem uma. segurando 5 segundos volta para
;o menu do everdrive. chamada para cada setor dos primeiros 32KB do jogo, em 2 passadas:
;
;write bit 1 = 0: procura espaco vazio (00 ou ff) para pause_hook e poe em _pause_pos:
;           no inicio (0x03-0xff), no fim do banco 0 (ate 0x3fff) ou antes do
;           cabecalho (ate 0x7fef), este so se o jogo nao troca esse banco.
;           retorna 1 quando nao precisa de mais setores.
;write bit 1 = 1: poe o hook no setor e grava na flash, ja apagada. retorna 0.
;           buff precisa ter 64 bytes livres depois dos 512: a gravacao roda
;           dali, porque a flash nao pode ser lida enquanto grava.
;
;_pause_menu = 1: usa pause_novo, que so chama menu_rom no ultimo banco da flash e por
;isso tem a volta ao menu. 0: os hooks antigos, que cabem inteiros no jogo mas so pausam.
PAUSE_KEYS = 0x31 ;cima, 1, 2
HOOK_SIZE = pause_hook_end - pause_hook
GELA_SIZE = pause_gela_end - pause_gela
NOVO_SIZE = pause_novo_end - pause_novo
LISTA_ITEM = 5

;void bi_pause_scan(u8 *buff, u8 sector);
;olha cada setor dos primeiros 32KB antes de bi_pause_sector. _pause_slot1 = o jogo
;troca o banco de 0x4000-0x7fff, _pause_cdm = usa o mapper da codemasters
_bi_pause_scan:
    push ix
    ld	ix,#0
    add	ix,sp
    ld e, 4(ix)
    ld d, 5(ix)         ;de = buff

    ld a, 6(ix)
    or a, a
    jr nz, 1$
    ld (_pause_slot1), a
    ld (_pause_cdm), a
    call pause_soma
1$:;procura ld (0xfffe), a / ld (0xfffe), hl. ld a, #1 antes nao conta: e o
;banco que ja esta la
    ld hl, #510         ;cortada entre dois setores: 22/32 fe no fim, ou 22/32 no fim e fe ff no inicio
    add hl, de
    ld a, (hl)
    and a, #0xef
    cp a, #0x22
    jr nz, 10$
    inc hl
    ld a, (hl)
    cp a, #0xfe
    jr z, 11$
10$:
    ld l, e
    ld h, d
    ld a, (hl)
    cp a, #0xfe
    jr nz, 12$
    inc hl
    ld a, (hl)
    inc a
    jr nz, 12$
    ld a, (_pause_ult)
    and a, #0xef
    cp a, #0x22
    jr nz, 12$
11$:
    ld a, #1
    ld (_pause_slot1), a
12$:
    ld hl, #511
    add hl, de
    ld a, (hl)
    ld (_pause_ult), a
    ld l, e
    ld h, d
    ld bc, #510
2$:
    ld a, (hl)
    inc hl
    and a, #0xef
    cp a, #0x22
    jr nz, 3$
    ld a, (hl)
    cp a, #0xfe
    jr nz, 3$
    inc hl
    ld a, (hl)
    dec hl
    inc a
    jr nz, 3$
    push hl
    dec hl
    dec hl
    ld a, (hl)
    dec hl
    ld l, (hl)
    dec a
    ld h, a
    ld a, l
    xor a, #0x3e
    or a, h
    pop hl
    jr z, 3$
    ld (_pause_slot1), a
3$:
    dec bc
    ld a, b
    or a, c
    jr nz, 2$


    ld a, 6(ix)         ;codemasters: a mesma regra de osSetRomCfg, sem conferir o tamanho
    cp a, #63
    jr nz, 5$
    ld hl, #0x1e0
    add hl, de
    ld a, (hl)
    sub a, #8
    cp a, #25
    jr nc, 5$
    ld bc, #9
    add hl, bc
    ld a, (hl)
    or a, a
    jr z, 5$
    ld b, #6
    xor a, a
4$:
    inc hl
    or a, (hl)
    djnz 4$
    or a, a
    jr nz, 5$
    inc a
    ld (_pause_cdm), a
5$:
    pop ix
    ret

_bi_pause_sector:
    push ix
    ld	ix,#0
    add	ix,sp
    ld e, 4(ix)
    ld d, 5(ix)         ;de = buff
    bit 1, 7(ix)
    jp nz, pause_write

    ld a, 6(ix)
    or a, a
    jr z, 4$
    ld hl, (_pause_pos) ;ja veio da lista: so confirma que o lugar esta vazio
    ld a, h
    or a, l
    jr z, 13$
    ld a, h
    srl a
    cp a, 6(ix)
    jp nz, pause_next
    ld a, h
    and a, #1
    ld h, a
    ld a, (_pause_len)
    dec a
    ld c, a
    ld b, #0
    add hl, bc
    call pause_is_free
    jp z, pause_found
    ld hl, #0
    ld (_pause_pos), hl
    jp pause_stop
13$:
    ld a, 6(ix)
    ld hl, #0x1ff       ;fim do banco 0
    cp a, #31
    jr z, 8$
    cp a, #63
    jp nz, pause_next
    ld l, #0xef         ;antes do cabecalho
    ld a, (_pause_slot1)
    or a, a
    jp nz, pause_stop
8$:
    call pause_is_free
    jp z, pause_found
    jp pause_next

4$:;setor 0
    ld hl, #0x66
    add hl, de
    ld a, #3
    ld (_pause_tipo), a
    ld a, (_pause_menu)
    or a, a
    ld a, (hl)
    push hl
    jr z, 24$
    ld hl, #pause_novo
    ld c, #NOVO_SIZE
    jr 5$
24$:
    ld hl, #pause_hook
    ld c, #HOOK_SIZE
    cp a, #0xed         ;so retn: o jogo ignora o botao, entao o hook congela
    jr nz, 5$
    ld hl, #pause_gela
    ld c, #GELA_SIZE
5$:
    ld (_pause_hook), hl
    ld hl, #_pause_tam
    ld (hl), c
    pop hl
    inc a
    cp a, #2
    jr nc, 7$
    inc hl
    inc hl
    inc hl
    ld a, (hl)          ;00 ou ff em 0x69 tambem: o jogo nao tem rotina de pause
    dec hl
    dec hl
    dec hl
    inc a
    cp a, #2
    jp c, pause_stop
7$:
    inc hl
    ld a, (hl)
    xor a, #0x0b        ;jp 0x040b: california games 2, confere a propria rom
    inc hl
    ld c, a
    ld a, (hl)
    xor a, #0x04
    or a, c
    jp z, pause_stop
    call pause_get_org
    jp nz, pause_stop

    ld a, (_pause_menu)
    or a, a
    jr z, 9$
    push de
    call pause_assina
    ld hl, #pause_congela
    ld b, #(pause_congela_end - pause_congela) / 3
27$:
    call pause_compara
    jr nz, 28$
    ld a, #2
    ld (_pause_tipo), a
28$:
    djnz 27$
    pop de
9$:
    ld hl, #0xff        ;fim do espaco livre
6$:
    call pause_is_free
    jp z, pause_found
    dec l
    ld a, (_pause_len)
    add a, #4
    cp a, l
    jr nz, 6$

    push de             ;procura na lista
    call pause_assina
    ld hl, #pause_lista
    ld b, #(pause_lista_end - pause_lista) / LISTA_ITEM
17$:
    call pause_compara
    jr z, 19$
    inc hl
    inc hl
    djnz 17$
    jr 26$
19$:
    ld e, (hl)
    inc hl
    ld d, (hl)
    ld hl, #_pause_len
    bit 7, d
    jr z, 20$
    bit 6, d
    jr z, 21$
    ld a, (_pause_menu) ;congela
    or a, a
    jr z, 23$
    ld a, #2
    ld (_pause_tipo), a
    jr 22$
23$:
    ld a, (hl)
    add a, #GELA_SIZE - HOOK_SIZE
    ld (hl), a
    ld hl, #pause_gela
    ld (_pause_hook), hl
    ld a, #GELA_SIZE
    ld (_pause_tam), a
    jr 22$
21$:
    ld a, (_pause_menu) ;so cabe o hook antigo
    or a, a
    jr nz, 26$
    dec (hl)            ;sem o jp final
    dec (hl)
    dec (hl)
22$:
    ld a, d
    and a, #0x3f
    ld d, a
20$:
    ld (_pause_pos), de
    ld a, d
    pop de
    cp a, #2
    jr c, pause_stop    ;no setor 0 a assinatura ja garante o conteudo
    jr pause_next
26$:
    pop de
pause_next:
    ld l, #0
    pop ix
    ret

pause_found:;hl = ultimo byte livre, no setor
    ld a, 6(ix)
    add a, a
    add a, h
    ld h, a
    inc hl
    ld a, (_pause_len)
    ld c, a
    ld b, #0
    or a, a
    sbc hl, bc
    ld (_pause_pos), hl
pause_stop:
    ld l, #1
    pop ix
    ret

;de = primeiro setor do jogo. volta com de = assinatura, c = byte em 0x39
pause_assina:
    ld hl, #0x39
    add hl, de
    ld c, (hl)
    ld de, (_pause_sig)
    ret

;assinatura do setor em de, antes de qualquer remendo
pause_soma:
    push de
    ld h, #0
    ld l, h
    ld bc, #512
1$:
    add hl, hl
    jr nc, 2$
    inc hl
2$:
    ld a, (de)
    inc de
    add a, l
    ld l, a
    jr nc, 3$
    inc h
3$:
    dec bc
    ld a, b
    or a, c
    jr nz, 1$
    ld (_pause_sig), hl
    pop de
    ret

;z = hl aponta para a assinatura em de e c. hl passa dos 3 bytes
pause_compara:
    ld a, (hl)
    inc hl
    xor a, e
    push bc
    ld b, a
    ld a, (hl)
    inc hl
    xor a, d
    or a, b
    pop bc
    push de
    ld e, a
    ld a, (hl)
    inc hl
    xor a, c
    or a, e
    pop de
    ret

;jogos em que a pausa so acaba com o botao do console: congela, em vez de chamar a rotina
;deles. assinatura e byte em 0x39. igual a TRAVAM em tools/pause_patch.py. vale so com
;pause_novo, e abaixo de 0x4000 (veja menu_rom para os outros)
pause_congela:
    .db 0xc3, 0x0b, 0xe5 ;arcade smash hits
    .db 0x95, 0xb6, 0xf1 ;chuck rock ii - son of chuck
    .db 0x48, 0xc6, 0xdc ;dragon - the bruce lee story
    .db 0x77, 0x48, 0xf5 ;ecco the dolphin
    .db 0x20, 0x1e, 0xdb ;hustle chummy
    .db 0xde, 0x4e, 0x9b ;joe montana football
    .db 0x2c, 0x56, 0xac ;king's quest - quest for the crown
    .db 0x8b, 0x49, 0x88 ;out run europa
    .db 0x4b, 0x93, 0xe5 ;super space invaders
    .db 0x93, 0x42, 0xdb ;taz-mania
    .db 0x09, 0x99, 0xdb ;taz-mania (europe)
    .db 0x31, 0xe5, 0xdb ;yamato
pause_congela_end:

;z = o hook cabe terminando em buff + hl. exige 2 bytes a mais antes dele, que
;podem ser o operando da instrucao anterior
pause_is_free:
    push hl
    add hl, de
    ld a, (_pause_len)
    inc a
    ld b, a
    ld a, (hl)
    inc a
    cp a, #2
    jr nc, 2$
    dec a
1$:
    dec hl
    cp a, (hl)
    jr nz, 2$
    djnz 1$
    pop hl
    ret                 ;z do ultimo cp
2$:
    pop hl
    or a, #1            ;nz
    ret

;copia para _pause_org as primeiras instrucoes da interrupcao, ate liberar os 3
;bytes do jp, e a volta para o resto. so aceita instrucoes que funcionam em
;qualquer endereco. nz = instrucao desconhecida
pause_get_org:
    push de
    ld hl, (_cheat_tam) ;os cheats ja estao no comeco de _pause_org
    ld bc, #_pause_org
    add hl, bc
    push hl
    ld hl, #0x38
    add hl, de
    pop de
    ld 7(ix), #0x38     ;posicao
    ld a, (hl)
    cp a, #0xf3         ;di, ja esta desligada aqui
    jr nz, 1$
    inc hl
    inc 7(ix)
1$:
    ld a, (hl)
    cp a, #0xf5         ;push af: ja feito no hook, poupa 21 ciclos (out run)
    jr nz, 8$
    inc hl
    inc 7(ix)
    jr 2$
8$:
    ld c, a
    ld a, #0xf1         ;pop af
    ld (de), a
    inc de
    ld a, c
    cp a, #0x18         ;jr no inicio vira jp
    jr nz, 2$
    inc hl
    ld a, 7(ix)
    add a, #2
    add a, (hl)
    ld c, a
    bit 0, 7(ix)
    jr nz, 9$
    inc hl              ;sem di o jr so tem 2 bytes, o de 0x3a nao pode ser codigo
    ld a, (hl)
    inc a
    cp a, #2
    jr nc, 7$
9$:
    ld a, c
    jr 5$
2$:
    ld a, 7(ix)
    cp a, #0x3b
    jr nc, 5$
    ld a, (hl)
    ld bc, #4
    cp a, #0xed
    jr nz, 3$
    inc hl
    ld a, (hl)
    dec hl
    cp a, #0x73         ;ld (nn), sp
    jr z, 4$
    jr 6$
3$:
    push hl
    ld hl, #pause_ops
    ld c, #pause_ops_end - pause_ops
    cpir
    pop hl
    jr nz, 6$
    ld a, c             ;c = quantas faltavam na tabela
    ld c, #3
    cp a, #6
    jr c, 4$
    dec c
    cp a, #8
    jr c, 4$
    dec c
4$:
    ld a, 7(ix)
    add a, c
    ld 7(ix), a
    ldir
    jr 2$
5$:;jp 0x00aa
    ex de, hl
    ld (hl), #0xc3
    inc hl
    ld (hl), a
    inc hl
    ld (hl), #0
    ld de, #_pause_org - 1
    or a, a
    sbc hl, de
    ld a, (_pause_tam)
    add a, l
    ld (_pause_len), a
    xor a, a
7$:
    or a, a
6$:
    pop de
    ret

pause_ops:
    .db 0xc5, 0xd5, 0xe5, 0xf5, 0x08, 0xd9, 0xf3 ;1 byte: push, ex af, exx, di
    .db 0xdb, 0x3e                               ;2: in a, (n) / ld a, #n
    .db 0xc3, 0xcd, 0x3a, 0x2a, 0x21, 0x32       ;3: jp, call, ld com nn
pause_ops_end:

pause_write:
    ld hl, (_pause_pos)
    ld a, h
    or a, l
    jr z, 2$            ;so cheats que mudam a rom
    ld a, 6(ix)
    or a, a
    jr nz, 1$
    ld hl, #0x38
    add hl, de
    ld (hl), #0xc3      ;0x38: jp hook
    inc hl
    ld bc, (_pause_pos)
    ld (hl), c
    inc hl
    ld (hl), b
1$:
    ld hl, (_pause_pos)
    ld a, h
    srl a
    cp a, 6(ix)
    jr nz, 2$
    ld a, h
    and a, #1
    ld h, a
    add hl, de
    push de
    ex de, hl
    push de
    ld hl, (_pause_hook)
    ld a, (_pause_tam)
    ld c, a
    ld b, #0
    ldir
    ld hl, #_pause_tam
    ld a, (_pause_len)
    sub a, (hl)
    ld hl, #_pause_org
    ld c, a
    ldir
    pop hl
    ld a, (_pause_menu)
    or a, a
    jr z, 4$
    ld bc, #NOVO_TROCA
    add hl, bc
    ld a, (_pause_pos + 1)
    cp a, #0x40
    jr nc, 3$
    ld c, #4
    add hl, bc
    ld a, (_pause_tipo) ;por onde entrar em menu_rom
    ld (hl), a
    jr 4$
3$:;o hook esta no banco que vai sair: guarda onde esta e segue pelos nops ate menu_fim
    ld (hl), #0xcd      ;call na instrucao seguinte
    inc hl
    ex de, hl
    ld hl, (_pause_pos)
    ld bc, #NOVO_TROCA + 3
    add hl, bc
    ex de, hl
    ld (hl), e
    inc hl
    ld (hl), d
    inc hl
    ld (hl), #0x32      ;ld (0xfffe), a
    inc hl
    ld (hl), #0xfe
    inc hl
    ld (hl), #0xff
4$:
    pop de
2$:
    ld a, 6(ix)
    and a, #0xe0
    rlca
    rlca
    rlca
    ld (0xffff), a      ;banco = setor / 32
    ld a, 6(ix)
    and a, #31
    add a, a
    add a, #0x80
    ld h, a
    ld l, #0
    pop ix
    jp ram_to_rom

ram_to_rom_code:
;unlock bypass
    ld a, #0xaa
    ld (0x8aaa), a
    ld a, #0x55
    ld (0x8555), a
    ld a, #0x20
    ld (0x8aaa), a
1$:
    ld a, (REG_STATE)
    and a, #ST_ROM_BUSY
    jr nz, 1$

    ld a, #0xa0
    ld (hl), a
    ld a, (de)
    ld (hl), a
    inc de
    inc l
    jr nz, 1$
    inc h
    bit 0, h
    jr nz, 1$
2$:
    ld a, (REG_STATE)
    and a, #ST_ROM_BUSY
    jr nz, 2$

;unlock bypass reset
    ld a, #0x90
    ld (0x8000), a
    xor a, a
    ld (0x8000), a
    ld l, a
    ret
ram_to_rom_end:

;roda dentro do jogo, em qualquer endereco. nao usa ram, so a pilha
pause_hook:
    push af
    in a, (0xdc)
    and a, #PAUSE_KEYS
    jr nz, 2$
1$:;espera soltar os tres botoes, para nao pausar e despausar em seguida
    in a, (0xdc)
    cpl
    and a, #PAUSE_KEYS
    jr nz, 1$
    call 0x0066
2$:
pause_hook_end:;segue em _pause_org

;o mesmo para jogo sem rotina de pause: para tudo ate apertar de novo
pause_gela:
    push af
    in a, (0xdc)
    and a, #PAUSE_KEYS
    jr nz, 6$
1$:
    in a, (0xdc)
    cpl
    and a, #PAUSE_KEYS
    jr nz, 1$
    ld a, #0x9f         ;silencia os 4 canais
3$:
    out (0x7f), a
    add a, #0x20
    jr nc, 3$
4$:
    in a, (0xdc)
    and a, #PAUSE_KEYS
    jr nz, 4$
5$:
    in a, (0xdc)
    cpl
    and a, #PAUSE_KEYS
    jr nz, 5$
6$:
pause_gela_end:

;hook com volta ao menu: troca o banco de 0x4000 e deixa o resto com menu_rom. guarda
;antes o que havia em 0xfffe, que e tambem a ram em 0xdffe e o jogo pode usar
pause_novo:
    push af
    in a, (0xdc)
    and a, #0x30        ;1+2: a direcao quem olha e menu_teclas
    jr nz, pause_novo_end
    ld a, (0xfffe)
    push af
    ld a, #MENU_BANCO
pause_novo_troca:;bi_pause_sector muda daqui ate o fim
    ld (0xfffe), a
    call MENU_ORG + 3
pause_novo_end:
NOVO_TROCA = pause_novo_troca - pause_novo

;*******************************************************************************
;u8 bi_menu_grava(u8 *buff);
;poe menu_rom no ultimo banco da metade do jogo na flash, so se ainda nao esta la. o
;meio do banco fica com nops ate menu_fim. o ultimo setor e o ultimo a ser gravado,
;entao se ele confere a gravacao terminou. retorna 1 se esta tudo certo.
;buff como em bi_pause_sector
MENU_BANCO = 63
MENU_ORG = 0x4000
MENU_KEYS = 0x3f ;todos os botoes do controle 1
MENU_TEMPO = 5236 ;5 segundos, em voltas de menu_segura
MENU_MUDO = 0x10 ;silencia quando faltam 0x10ff voltas, perto de 1 segundo

_bi_menu_grava:
    push ix
    ld	ix,#0
    add	ix,sp
    call menu_confere
    jr z, 4$
    ld a, #1
    push af
    inc sp
    ld hl, #0x000f      ;0xf0000, os ultimos 64KB
    push hl
    ld hl, #0
    push hl
    call _bi_flash_erase
    pop hl
    pop hl
    inc sp
    ld a, #MENU_BANCO
    ld (0xffff), a
    ld h, #0x80
1$:
    push hl
    ld l, 4(ix)         ;setor com zeros
    ld h, 5(ix)
    push hl
    ld e, l
    ld d, h
    inc de
    ld (hl), #0
    ld bc, #511
    ldir
    pop de
    pop hl
    push hl
    ld a, h
    cp a, #0x80
    jr nz, 6$
    call menu_monta
    jr 3$
6$:
    ld hl, #est_rom
    ld bc, #512
    cp a, #(EST_ORG >> 8) + 0x40
    jr z, 2$
    inc h
    inc h
    cp a, #(EST_ORG >> 8) + 0x42
    jr z, 2$
    cp a, #0xbe
    jr nz, 3$
    ld hl, #512 - (menu_fim_end - menu_fim)
    add hl, de
    ex de, hl
    ld hl, #menu_fim
    ld bc, #menu_fim_end - menu_fim
2$:
    ldir
3$:
    ld e, 4(ix)
    ld d, 5(ix)
    pop hl
    push hl
    ld l, #0
    call ram_to_rom
    pop hl
    inc h
    inc h
    ld a, h
    cp a, #0xc0
    jr nz, 1$
    call menu_confere
4$:
    ld l, #0
    jr nz, 5$
    inc l
5$:
    pop ix
    ret

;menu_rom em buff, sem os comandos que _os_cfg desliga
menu_monta:
    ld e, 4(ix)
    ld d, 5(ix)
    push de
    ld hl, #menu_rom
    ld bc, #menu_rom_end - menu_rom
    ldir
    pop de
    ld a, (_os_cfg)
    bit 1, a            ;CFG_SEM_EST
    jr z, 1$
    ld hl, #menu_teclas - menu_rom + 4  ;and a, #MENU_KEYS
    add hl, de
    ld (hl), #PAUSE_KEYS    ;assim nunca da EST_SALVA nem EST_CARREGA
1$:
    bit 2, a            ;CFG_VOLTA
    jr nz, 2$
    ld hl, #menu_segura - menu_rom + 17 ;dec de: o tempo nao passa mais
    add hl, de
    ld (hl), #0
2$:
    bit 0, a            ;CFG_SEM_PAUSE
    ret z
    bit 2, a
    jr nz, 3$
    ld hl, #menu_teclas - menu_rom + 16 ;o ultimo cp a, #PAUSE_KEYS: nada e igual
    add hl, de
    ld (hl), #0xff
    ret
3$:
    ld hl, #menu_segue - menu_rom   ;soltou antes dos 5 segundos: segue o jogo
    add hl, de
    ex de, hl
    ld hl, #menu_sem_pause
    ld bc, #4
    ldir
    ret
menu_sem_pause:
    .db 0x3e, 0xc9      ;ld a, #0xc9
    .db 0x18, menu_volta - menu_segue - 4   ;jr menu_volta

;z = menu_rom e menu_fim ja estao na flash
menu_confere:
    call menu_monta
    ld a, #MENU_BANCO
    ld (0xffff), a
    ld l, 4(ix)
    ld h, 5(ix)
    ld de, #0x8000
    ld bc, #menu_rom_end - menu_rom
    call 1$
    ret nz
    ld hl, #est_rom
    ld de, #EST_ORG + 0x4000
    ld bc, #1024
    call 1$
    ret nz
    ld hl, #menu_fim
    ld de, #0xc000 - (menu_fim_end - menu_fim)
    ld bc, #menu_fim_end - menu_fim
1$:
    ld a, (de)
    inc de
    cpi
    ret nz
    jp pe, 1$
    xor a, a
    ret

;grava 512 bytes de de em hl, no banco que ja esta em 0x8000. usa os 64 depois deles
ram_to_rom:
    push hl
    push de
    ld hl, #512
    add hl, de
    ex de, hl
    push de
    ld hl, #ram_to_rom_code
    ld bc, #ram_to_rom_end - ram_to_rom_code
    ldir
    pop iy
    pop de
    pop hl
    jp (iy)

;roda em MENU_ORG, com o jogo parado dentro da interrupcao. so jr, ou enderecos a partir de MENU_ORG
menu_rom:
    dec a               ;entrada pelo tipo: 3 = normal, -1 = congela, -2 = o jogo troca
    dec a               ;o banco de 0x4000. viram os bits 0 e 1 de c, zerados
    dec a
    push hl
    push de
    push bc
    ld c, a
    call MENU_ORG + (menu_teclas - menu_rom)
    ld a, #0xc9
    jr nz, menu_volta   ;1+2 com outra direcao, ou nenhuma: segue o jogo
    call MENU_ORG + (menu_segura - menu_rom)
menu_segue::            ;menu_monta troca estas duas quando o pause esta desligado
    bit 0, c
    jr z, 1$
    ld hl, (0x0072)     ;impossible mission: como os 0xc000 de pause_lista, mas o hook dele
    ld de, #0x2b00      ;fica em 0x4000-0x7fff, onde nao cabe o tipo
    or a, a
    sbc hl, de
    jr z, 1$
    ld hl, (0x006f)     ;pat riley basketball: idem
    ld de, #0x1fa5
    or a, a
    sbc hl, de
    jr z, 1$
    ld a, (0x0066)
    cp a, #0xed         ;so retn: o jogo ignora o botao de pause, entao congela
    ld a, #0xc3         ;jp 0x0066
    jr nz, menu_volta
1$:
    call MENU_ORG + (menu_mudo - menu_rom)
2$:
    call MENU_ORG + (menu_teclas - menu_rom)
    jr nz, 2$
    call MENU_ORG + (menu_segura - menu_rom)
    ld a, #0xc9         ;ret
menu_volta::
;volta ao jogo. o banco daqui vai sair, entao o fim roda na pilha:
;    ld (0xfffe), a / ld a, #ram / ld (0xdffe), a / jp 0x0066 ou ret
    ld hl, #6
    add hl, sp
    ld e, (hl)          ;de = volta para o hook
    inc hl
    ld d, (hl)
    inc hl
    inc hl
    ld b, (hl)          ;b = o que havia em 0xdffe
    ld (hl), d
    dec hl
    ld (hl), e
    ld e, #0
    push de
    ld e, a
    ld d, #0x66
    push de
    ld de, #0xdffe
    push de
    ld e, b
    ld d, #0x32
    push de
    ld de, #0x3eff
    push de
    ld de, #0xfe32
    push de
    ld hl, #0
    add hl, sp
    ex de, hl
    ld hl, #18
    add hl, sp
    ld (hl), e
    inc hl
    ld (hl), d
    ld hl, #12
    add hl, sp
    ld sp, hl
    bit 1, c            ;o banco e sempre o 1, ou o que o jogo pos em 0xfffe
    jr nz, menu_volta4
    ld a, b
    or a, a
    jr nz, menu_volta5
menu_volta4:
    ld a, #1
menu_volta5:
    pop bc
    pop de
    pop hl
    ret

menu_mudo:
    ld a, #0x9f         ;silencia os 4 canais
1$:
    out (0x7f), a
    add a, #0x20
    jr nc, 1$
    ret

;z = cima+1+2. com baixo ou esquerda no lugar de cima vai para o save state
menu_teclas:
    in a, (0xdc)
    cpl
    and a, #MENU_KEYS
    cp a, #EST_SALVA
    jr z, 1$
    cp a, #EST_CARREGA
    jr z, 1$
    and a, #PAUSE_KEYS
    cp a, #PAUSE_KEYS
    ret
1$:
    pop de
    jp EST_ORG + 3

;espera soltar os botoes do pause. com os 3 seguros por 5 segundos volta para o menu
menu_segura:
    ld de, #MENU_TEMPO
1$:
    in a, (0xdc)
    cpl
    and a, #PAUSE_KEYS
    ret z
    ld b, #0
2$:
    djnz 2$
    cp a, #PAUSE_KEYS
    jr nz, 1$
    dec de              ;menu_monta tira daqui quando a volta ao menu esta desligada
    ld a, d
    cp a, #MENU_MUDO
    call z, MENU_ORG + (menu_mudo - menu_rom)
    ld a, d
    or a, e
    jr nz, 1$

    call MENU_ORG + (menu_mudo - menu_rom)
    in a, (0xbf)        ;o jogo pode ter parado no meio de um comando do video
    xor a, a
    out (0xbf), a
    ld a, #0x81
    out (0xbf), a       ;apaga a tela: ja pode soltar
3$:
    in a, (0xdc)
    cpl
    and a, #MENU_KEYS   ;senao os botoes valem no menu
    jr nz, 3$
    ld hl, #MENU_ORG + (menu_sai - menu_rom)
    ld de, #0xc000
    ld bc, #menu_rom_end - menu_sai
    ldir
    jp 0xc000

;na ram: destrava os registradores e reinicia pela firmware, como o fim de bi_install_os
menu_sai:
    xor a, a
    ld hl, #REG_KEY
    ld (hl), a
    ld (hl), #0x52
    ld (hl), #0x45
    ld (hl), #0x4e
    dec hl
    ld (hl), a          ;REG_CFG
    ld l, #<REG_BNK_CFG0
    ld (hl), a
    inc hl
    ld (hl), a
    inc hl
    ld (hl), a
    inc hl
    ld (hl), #4         ;0xfffd
    inc hl
    ld (hl), #5         ;0xfffe
    ld l, #<REG_KEY
    ld (hl), a
    jp 0
menu_rom_end:

;fim do banco. chega aqui pelos nops o hook que estava em 0x4000-0x7fff, e tambem a rotina
;do botao de pause do console, se o jogo a tem nesse banco e alguem aperta o botao com
;tudo parado. so o hook foi chamado de 0x4100-0x7fff. o outro caso so volta
menu_fim:
    ex (sp), hl
    push af
    ld a, h
    sub a, #>MENU_ORG + 1
    cp a, #0x3f
    jr nc, 1$
    pop af
    inc hl              ;pula o ld (0xfffe), a do hook
    inc hl
    inc hl
    ex (sp), hl
    jp MENU_ORG + 3
1$:
    pop af
    ex (sp), hl
    ret
menu_fim_end:

;*******************************************************************************
;prototipo de save state. roda no banco MENU_BANCO, em EST_ORG, chamado por menu_teclas
;com baixo+1+2 (salva) ou esquerda+1+2 (carrega). o jogo fica parado enquanto estao
;seguros, e se soltar antes de EST_TEMPO ele segue sem mudar nada. o estado vai comprimido para a ram com bateria do cartucho: de 0x8410 a 0xbfff
;no banco 1 (depois de RomInfo) e de 0xa000 a 0xbfff no banco 0, entao sobra para o jogo
;a primeira metade do banco 0, que e o que os jogos com save usam. as cores e os ajustes do
;video nao podem ser lidos, entao est_perfis diz onde cada jogo guarda uma copia deles
EST_ORG = 0x5000
EST_SALVA = 0x32
EST_CARREGA = 0x34
EST_TEMPO = 0xd000      ;perto de 0,9 segundo
EST_OK = 0x8400
EST_JOGO = 0x8402
EST_SP = 0x8404
EST_SOMA = 0x8406
EST_DADOS = 0x8410
EST_FICHA = 0x8300      ;o que osFicha achou no cartao para este jogo: EST_MARCA, posicao da lista no
                        ;formato de est_meio, perfil no formato de est_perfis e a lista
EST_B1 = 0x0e           ;REG_BNK_CFG2: ram, banco 1
EST_B0 = 0x0a
EST_MARCA = 0x51

est_rom:
    jp EST_ORG + 1024   ;um hook que estava antes daqui passa direto ate menu_fim
;a = botoes
    ld l, a
    ld de, #EST_TEMPO
1$:
    in a, (0xdc)
    cpl
    and a, #MENU_KEYS
    cp a, l
    jp nz, EST_ORG + (est_volta - est_rom)
    dec de
    ld a, d
    or a, e
    jr nz, 1$

    call MENU_ORG + (menu_mudo - menu_rom)
    ld e, l
    push bc
    push ix
    push iy
    ex af, af'
    push af
    ex af, af'
    exx
    push bc
    push de
    push hl
    exx
    ld hl, (0xdff8)     ;ram que os registradores do mapper e do everdrive cobrem
    push hl
    ld hl, (0xdffa)
    push hl
    ld hl, (0xdffc)
    push hl
    ld hl, (0xdffe)
    push hl
    ld hl, #REG_KEY
    ld (hl), #0
    ld (hl), #0x52
    ld (hl), #0x45
    ld (hl), #0x4e
    ld a, #EST_B1
    ld (REG_BNK_CFG2), a
    ld a, e
    cp a, #EST_SALVA
    jp nz, EST_ORG + (est_carrega - est_rom)

    call EST_ORG + (est_assina - est_rom)
    ex de, hl
    ld hl, #34          ;onde o jogo foi interrompido
    add hl, sp
    ld c, (hl)
    inc hl
    ld b, (hl)
    ld hl, #EST_ORG + (est_meio - est_rom)
6$:
    ld a, (hl)
    or a, a
    jr z, 9$
    inc hl
    cp a, e
    ld a, (hl)
    jr nz, 8$
    cp a, d
    jr nz, 8$
    push hl
    push de
    inc hl
    ld e, (hl)
    inc hl
    ld d, (hl)
    inc hl
    ld a, (hl)
    ld h, b
    ld l, c
    sbc hl, de          ;o carry vem limpo do cp
    pop de
    srl h
    rr l
    inc h
    dec h
    jr nz, 7$
    cp a, l
    pop hl
    jp nc, EST_ORG + (est_erro - est_rom)
    push hl
7$:
    pop hl
8$:
    inc hl
    inc hl
    inc hl
    inc hl
    jr 6$
9$:
    bit 7, h            ;depois da tabela daqui, a da ficha do jogo
    jr nz, 12$
    ld hl, (EST_FICHA)
    ld a, l
    ld l, h
    ld h, #EST_FICHA >> 8
    cp a, #EST_MARCA
    jr z, 6$
12$:
    ld hl, #0xbd61      ;-0x429f
    add hl, de
    ld a, h
    or a, l
    jr nz, 11$
    ld hl, #0xc161      ;golden axe: logotipo, titulo e fim de jogo nao tem copia das cores
    ld b, #6
10$:
    or a, (hl)
    inc hl
    djnz 10$
    jp z, EST_ORG + (est_erro - est_rom)
11$:
    xor a, a
    ld (EST_OK), a
    ld (EST_JOGO), de
    ld (EST_SP), sp
    ld ix, #0
    ld hl, #EST_DADOS
    ld de, #0xc000
    call EST_ORG + (est_comprime - est_rom)
    ld d, #0
    call EST_ORG + (est_video - est_rom)
    ld e, d
    call EST_ORG + (est_comprime - est_rom)
    push ix
    pop hl
    ld a, l
    cp a, #2
    ld e, #EST_SALVA
    jr nc, est_erro     ;nao coube
    call EST_ORG + (est_somar - est_rom)
    ld (EST_SOMA), hl
    ld a, #EST_MARCA
    ld (EST_OK), a
    ld d, #7
    jr est_bip

est_carrega:
    ld a, (EST_OK)
    cp a, #EST_MARCA
    jr nz, est_erro
    call EST_ORG + (est_assina - est_rom)
    ld bc, (EST_JOGO)
    or a, a
    sbc hl, bc
    jr nz, est_erro
    call EST_ORG + (est_somar - est_rom)
    ld bc, (EST_SOMA)
    or a, a
    sbc hl, bc
    jr nz, est_erro
    ld sp, #EST_OK      ;a pilha do jogo vai ser trocada
    ld hl, #EST_DADOS
    ld de, #0xc000
    call EST_ORG + (est_expande - est_rom)
    ld sp, (EST_SP)     ;a ram ainda cabe toda no banco 1. hl continua no video do estado
    ld d, #0x40
    call EST_ORG + (est_video - est_rom)
    ld de, #0
    call EST_ORG + (est_expande - est_rom)
    call EST_ORG + (est_perfil - est_rom)
    ld e, #EST_CARREGA
    ld d, #12
    jr est_bip
est_erro:
    ld d, #0x3f
    ld e, #0            ;nada mudou: nao mexe no banco 2
est_bip:
    ld a, #0x80
    out (0x7f), a
    ld a, d
    out (0x7f), a
    ld a, #0x91
    out (0x7f), a
    ld bc, #0x4000
1$:
    dec bc
    ld a, b
    or a, c
    jr nz, 1$
    call MENU_ORG + (menu_mudo - menu_rom)
2$:
    in a, (0xdc)
    cpl
    and a, #MENU_KEYS
    jr nz, 2$

    ld a, #BCFG_ROM_BANK
    ld (REG_BNK_CFG2), a
    xor a, a
    ld (REG_KEY), a
    pop bc
    ld a, e
    cp a, #EST_CARREGA
    jr nz, 3$
    ld a, b
    or a, a
    jr z, 3$            ;jogo que nunca trocou o banco 2
    ld (0xffff), a
3$:
    ld (0xdffe), bc
    pop hl
    ld a, l
    and a, #0x73
    ld a, l
    jr z, 4$
    xor a, a            ;nao e copia do registrador
4$:
    ld (0xfffc), a
    ld (0xdffc), hl
    pop hl
    ld (0xdffa), hl
    pop hl
    ld (0xdff8), hl
    exx
    pop hl
    pop de
    pop bc
    exx
    ex af, af'
    pop af
    ex af, af'
    pop iy
    pop ix
    pop bc
    ld hl, (0x0039)     ;a volta para o hook, que pode estar em outro lugar do que quando salvou: os
    ld de, #NOVO_SIZE   ;cheats aumentam o tamanho dele. so aqui no fim, com a ram de 0xdff8-0xdfff ja
    add hl, de          ;devolvida, porque a pilha do jogo pode estar nela
    ex de, hl
    ld hl, #6
    add hl, sp
    ld (hl), e
    inc hl
    ld (hl), d
est_volta:              ;o jogo espera estar no comeco do retraco
    in a, (0x7e)
    cp a, #0xc0
    jr nz, est_volta
    ld a, #0xc9
    jp MENU_ORG + (menu_volta - menu_rom)

;endereco 0 do video, d = 0 le, 0x40 grava. ler 0xbe acerta a ordem dos bytes sem apagar o
;aviso de retraco que o jogo ainda vai ler em 0xbf
est_video:
    in a, (0xbe)
    ex (sp), hl         ;o video precisa de uns 30 ciclos entre um acesso e outro
    ex (sp), hl
    xor a, a
    out (0xbf), a
    ld a, d
    out (0xbf), a
    ret

;hl = assinatura do jogo, de uma parte que nenhum hook usa
est_assina:
    push de
    ld hl, #0
    ld de, #0x0200
1$:
    add hl, hl
    jr nc, 2$
    inc l
2$:
    ld a, (de)
    xor a, l
    ld l, a
    inc de
    bit 2, d
    jr z, 1$
    pop de
    ret

;hl = soma de todo o espaco do estado. termina no banco 1
est_somar:
    push de
    ld a, #EST_B1
    ld (REG_BNK_CFG2), a
    ld hl, #0
    ld de, #EST_DADOS
    call EST_ORG + (est_somar1 - est_rom)
    ld a, #EST_B0
    ld (REG_BNK_CFG2), a
    ld de, #0xa000
    call EST_ORG + (est_somar1 - est_rom)
    ld a, #EST_B1
    ld (REG_BNK_CFG2), a
    pop de
    ret
est_somar1:
    ld a, (de)
    add a, l
    ld l, a
    jr nc, 1$
    inc h
1$:
    add hl, hl
    jr nc, 2$
    inc l
2$:
    inc de
    ld a, d
    cp a, #0xc0
    jr nz, est_somar1
    ret

;comprime de de (0xc000-0xdfff ram, 0-0x3fff video) para hl. dois bytes iguais seguidos sao
;seguidos de quantas vezes mais ele repete
est_comprime:
    call EST_ORG + (est_pega - est_rom)
1$:
    ld c, a
    call EST_ORG + (est_poe - est_rom)
    call EST_ORG + (est_fim - est_rom)
    ret z
    call EST_ORG + (est_pega - est_rom)
    cp a, c
    jr nz, 1$
    call EST_ORG + (est_poe - est_rom)
    ld b, #0
2$:
    call EST_ORG + (est_fim - est_rom)
    ld a, b
    jr z, est_poe
    inc a
    jr z, 3$
    call EST_ORG + (est_pega - est_rom)
    cp a, c
    jr nz, 4$
    inc b
    jr 2$
3$:
    ld a, b
    call EST_ORG + (est_poe - est_rom)
    jr est_comprime
4$:
    push af
    ld a, b
    call EST_ORG + (est_poe - est_rom)
    pop af
    jr 1$

est_poe:
    ld (hl), a
    inc hl
    ld a, h
    cp a, #0xc0
    ret nz
    inc ix
    jr est_banco0

est_tira:
    ld a, (hl)
    inc hl
    push af
    ld a, h
    cp a, #0xc0
    call z, EST_ORG + (est_banco0 - est_rom)
    pop af
    ret

est_banco0:
    ld a, #EST_B0
    ld (REG_BNK_CFG2), a
    ld h, #0xa0
    ret

est_pega:
    bit 7, d
    jr z, 1$
    ld a, (de)
    inc de
    ret
1$:
    in a, (0xbe)
    inc de
    ret

est_bota:
    bit 7, d
    jr z, 1$
    ld (de), a
    inc de
    ret
1$:
    out (0xbe), a
    inc de
    ret

est_fim:
    ld a, d
    cp a, #0xe0
    ret z
    cp a, #0x40
    ret

est_expande:
    call EST_ORG + (est_tira - est_rom)
1$:
    ld c, a
    call EST_ORG + (est_bota - est_rom)
    call EST_ORG + (est_fim - est_rom)
    ret z
    call EST_ORG + (est_tira - est_rom)
    cp a, c
    jr nz, 1$
    call EST_ORG + (est_bota - est_rom)
    call EST_ORG + (est_tira - est_rom)
    ld b, a
    inc b
    jr 3$
2$:
    ld a, c
    call EST_ORG + (est_bota - est_rom)
3$:
    djnz 2$
    call EST_ORG + (est_fim - est_rom)
    ret z
    jr est_expande

;devolve as cores e os ajustes do video, se o jogo esta em est_perfis
est_perfil:
    ld a, #1            ;0x4000-0x7fff do jogo em 0x8000, para as cores que estao na rom
    ld (0xffff), a
    ld a, #EST_B1
    ld (REG_BNK_CFG2), a
    ld hl, #EST_FICHA
    ld a, (hl)
    inc hl
    inc hl
    cp a, #EST_MARCA
    jr z, 14$
    call EST_ORG + (est_assina - est_rom)
    ex de, hl
    ld hl, #EST_ORG + (est_jogos - est_rom)
    ld b, #(est_jogos_end - est_jogos) / 3
1$:
    ld a, (hl)
    inc hl
    cp a, e
    ld a, (hl)
    inc hl
    jr nz, 2$
    cp a, d
    jr z, 3$
2$:
    inc hl
    djnz 1$
    ret
3$:
    ld e, (hl)
    ld d, #0
    ld hl, #EST_ORG + (est_perfis - est_rom)
    add hl, de
14$:
    in a, (0xbe)
    ld c, #0xc0
4$:                     ;c = 0xc0 e depois 0xd0: fundo e sprites
    ld e, (hl)
    inc hl
    ld d, (hl)
    inc hl
    ld a, d
    or a, a
    jr z, 8$
    push hl
    ex de, hl
    bit 5, h            ;0xe000-0xffff: ali esta o endereco das cores, e nao elas
    jr z, 5$
    ld a, (hl)
    inc hl
    ld h, (hl)
    ld l, a
    ld a, h             ;so 0x4000-0x7fff muda de lugar
    cp a, #0x40
    jr c, 5$
    cp a, #0x80
    jr nc, 5$
    add a, #0x40
    ld h, a
    ld a, #BCFG_ROM_BANK
    ld (REG_BNK_CFG2), a
5$:
    ld a, c
    and a, #0x10
    out (0xbf), a
    ld a, #0xc0
    out (0xbf), a
    ld b, #16
6$:
    ld a, (hl)
    inc hl
    out (0xbe), a
    djnz 6$
    ld a, #EST_B1
    ld (REG_BNK_CFG2), a
    pop hl
8$:
    ld a, c
    add a, #0x10
    ld c, a
    cp a, #0xe0
    jr nz, 4$
9$:                     ;registradores: numero | 0x80 e endereco, ate 0
    ld a, (hl)
    inc hl
    or a, a
    ret z
    ld c, a
    ld e, (hl)
    inc hl
    ld d, (hl)
    inc hl
    bit 7, c
    jr z, 10$
    ld a, (de)
    or a, a
    jr nz, 13$
    bit 6, c            ;copia feita por remendo: 0 = o jogo ainda nao mandou esse registrador
    jr nz, 9$
    ld a, c             ;o 0 zerado desliga as cores do master system: o jogo ainda nao fez a copia
    cp a, #0x80
    ld a, #0x26
    jr z, 13$
    xor a, a
    jr 13$
10$:                    ;phantasy star: em de, um bit por modo do jogo em que a borda some
    ld a, (0xc202)
    ld b, a
    inc b
11$:
    srl d
    rr e
    djnz 11$
    ld a, #0x26
    jr c, 12$
    ld a, #0x06
12$:
    ld c, #0x80
13$:
    out (0xbf), a
    ld a, c
    and a, #0x8f
    out (0xbf), a
    jr 9$

;onde o jogo grava o video com a interrupcao ligada: nao da para saber em que endereco ele
;parou, entao ali nao salva e fica o estado anterior. assinatura, comeco, tamanho / 2 - 1
est_meio:
    .dw 0x1738, 0x0405  ;sonic
    .db 0xb0
    .dw 0xe23a, 0x6b8e  ;phantasy star
    .db 0x1c
    .dw 0x169d, 0x6b10  ;coreia
    .db 0x1c
    .dw 0x820b, 0x6e31  ;japao
    .db 0x1c
    .dw 0x3337, 0x0328  ;alex kidd in shinobi world
    .db 0x57
    .dw 0x3337, 0x0764
    .db 0x17
    .dw 0x3bbe, 0x0314  ;golden axe warrior
    .db 0x4b
    .dw 0x3bbe, 0x1d62
    .db 0x24
    .db 0

;assinatura e posicao em est_perfis
est_jogos:
    .dw 0x1738
    .db est_p_sonic - est_perfis
    .dw 0x4fc8          ;sonic 2
    .db est_p_sonic2 - est_perfis
    .dw 0x3cf9          ;sonic 2
    .db est_p_sonic2 - est_perfis
    .dw 0x5d7b          ;sonic chaos
    .db est_p_chaos - est_perfis
    .dw 0xe23a          ;phantasy star
    .db est_p_phantasy - est_perfis
    .dw 0x169d          ;phantasy star, coreia
    .db est_p_phantasy - est_perfis
    .dw 0x820b          ;phantasy star, japao
    .db est_p_phantasy - est_perfis
    .dw 0xcdd1          ;alex kidd in miracle world
    .db est_p_miracle - est_perfis
    .dw 0x3337          ;alex kidd in shinobi world
    .db est_p_shinobi - est_perfis
    .dw 0x0125          ;alex kidd - high-tech world
    .db est_p_tech - est_perfis
    .dw 0xebb5          ;alex kidd bmx trial
    .db est_p_tech - est_perfis
    .dw 0x52b0          ;alex kidd - the lost stars
    .db est_p_lost - est_perfis
    .dw 0x429f          ;golden axe
    .db est_p_axe - est_perfis
    .dw 0x3bbe          ;golden axe warrior
    .db est_p_warrior - est_perfis
est_jogos_end:

;onde estao as cores do fundo e dos sprites (+0x2000 = onde esta o endereco delas) e os
;registradores que mudam durante o jogo
est_perfis:
est_p_sonic:
    .dw 0xf230, 0xf232
    .db 0x81, 0x19, 0xd2, 0x80, 0x18, 0xd2, 0x8a
    .dw EST_ORG + (est_ff - est_rom)    ;a agua liga as linhas dela em todo retraco
    .db 0
est_ff:
    .db 0xff
est_p_sonic2:
    .dw 0xd4c6, 0xd4d6
    .db 0
est_p_chaos:
    .dw 0xd472, 0xd482
    .db 0
est_p_phantasy:
    .dw 0xc220, 0xc230
    .db 0x01, 0x00, 0x16, 0x81, 0x01, 0xc2, 0x88, 0x00, 0xc3, 0x89, 0x04, 0xc3, 0
est_p_miracle:          ;copia feita por est_remendo
    .dw 0xdf00, 0xdf10
    .db 0x80, 0x20, 0xdf, 0x81, 0x04, 0xc0, 0x89, 0xbe, 0xc0, 0
est_p_shinobi:
    .dw 0xc020, 0xc030
    .db 0x80, 0x10, 0xc0, 0x81, 0x11, 0xc0, 0x88, 0x18, 0xc0, 0x89, 0x19, 0xc0, 0
est_p_tech:
    .dw 0xc0e0, 0xc0f0
    .db 0
est_p_lost:
    .dw 0xc01c, 0xc02c
    .db 0
est_p_axe:
    .dw 0xc160, 0xc170
    .db 0
est_p_warrior:
    .dw 0xdca0, 0xdcb0
    .db 0x80, 0x10, 0xc0, 0x81, 0x11, 0xc0, 0x89, 0x19, 0xc0, 0x8a, 0x1a, 0xc0, 0
est_rom_fim:                    ;ate 1024 bytes. bi_menu_grava leva junto o que vem depois

;alex kidd in miracle world nao guarda as cores. estas duas rotinas, no fim da parte sempre
;acessivel do jogo, copiam em 0xdf00-0xdf1f tudo o que ele manda para elas, e em 0xdf20
;o registrador 0 do video. em 0xc05f o jogo so guarda uma parte das mudancas dele
EST_REM = 0x7f96
est_rem:;continuacao do rst 8: a = d, ja mandou e
    out (0xbf), a
    push af
    cp a, #0xc0
    jr nc, 1$
    cp a, #0x80
    jr nz, 3$
    ld a, e
    ld (0xdf20), a
3$:
    pop af
    ret
1$:
    push hl
    push de
    push bc
    ld a, b             ;quantas cores: b, ou c se b = 0
    or a, a
    jr nz, 2$
    ld a, c
2$:
    ld c, a
    ld b, #0
    ld d, #0xdf
    ldir
    pop bc
    pop de
    pop hl
    pop af
    ret
est_rem1:;no lugar da rotina que manda um byte so, a
    push af
    ld a, e
    out (0xbf), a
    ld a, d
    out (0xbf), a
    cp a, #0xc0
    jr nc, 1$
    pop af
    out (0xbe), a
    ret
1$:
    pop af
    out (0xbe), a
    push de
    ld d, #0xdf
    ld (de), a
    pop de
    ret
est_rem_fim:

;void bi_ficha_setor(u8 *buff, u8 sector, u8 write);
;write bit 0 = 0: soma dos setores 0 e 63 em _est_soma. bit 0 = 1: poe em buff os remendos de
;_est_ficha para esse setor: tamanho | bit 8 da posicao, setor, posicao, bytes. e os de
;_cheat_rom, que comeca direto nos remendos
_bi_ficha_setor::
    push ix
    ld ix, #0
    add ix, sp
    ld e, 4(ix)
    ld d, 5(ix)
    bit 0, 7(ix)
    jr nz, 4$
    ld hl, #_est_soma
    ld a, 6(ix)
    or a, a
    jr z, 1$
    cp a, #63
    jr nz, 9$
    inc hl
    inc hl
1$:
    push hl
    ld hl, #0
    ld bc, #0x0002
2$:
    add hl, hl
    jr nc, 3$
    inc l
3$:
    ld a, (de)
    inc de
    xor a, l
    ld l, a
    djnz 2$
    dec c
    jr nz, 2$
    ex de, hl
    pop hl
    ld (hl), e
    inc hl
    ld (hl), d
    jr 9$
4$:
    ld hl, #_cheat_rom
    call 6$
    ld hl, (_est_ficha)
    ld a, h
    or a, l
    jr z, 9$
    ld c, (hl)
    ld b, #0
    add hl, bc
    call 6$
9$:
    pop ix
    ret
5$:
    add hl, bc
6$:
    ld a, (hl)
    or a, a
    ret z
    inc hl
    push de
    add a, a
    jr nc, 7$
    inc d
7$:
    rrca
    ld c, a
    ld b, #0
    ld a, (hl)
    inc hl
    cp a, 6(ix)
    ld a, (hl)
    inc hl
    jr z, 8$
    pop de
    jr 5$
8$:
    add a, e
    ld e, a
    jr nc, 10$
    inc d
10$:
    ldir
    pop de
    jr 6$

;u8 bi_ficha_busca(u8 *buff);
;posicao de _est_soma nas 128 chaves de buff, a partir de 1. 0 = nao esta
_bi_ficha_busca::
    pop bc
    pop hl
    push hl
    push bc
    ld b, #128
1$:
    ld de, #_est_soma
    ld c, #4
2$:
    ld a, (de)
    cp a, (hl)
    jr nz, 3$
    inc de
    inc hl
    dec c
    jr nz, 2$
    ld a, #129
    sub a, b
    ld l, a
    ret
3$:
    inc hl
    dec c
    jr nz, 3$
    djnz 1$
    ld l, b
    ret

;u8 bi_cheats(u8 *buff, u8 **menu);
;buff como em osCheats. poe os nomes em menu, o codigo dos cheats marcados em _pause_org e os
;remendos deles em _cheat_rom. retorna quantos cheats o jogo tem
_bi_cheats::
    push ix
    ld ix, #0
    add ix, sp
    ld l, 6(ix)
    ld h, 7(ix)
    push hl
    pop iy
    ld hl, #_cheat_rom
    ld 6(ix), l
    ld 7(ix), h
    ld hl, #_pause_org
    ld (_cheat_tam), hl ;por enquanto o endereco
    ld l, 4(ix)
    ld h, 5(ix)
    ld a, (hl)
    ld 4(ix), a
    ld 5(ix), #0
    xor a, a
    ld (_cheat_fim), a
    inc hl
    inc hl
1$:
    xor a, a
    ld 0(iy), a
    ld 1(iy), a
    or a, (hl)
    jr z, 4$
    ld 0(iy), l
    ld 1(iy), h
    inc iy
    inc iy
    inc 5(ix)
    inc hl
    ld c, (hl)          ;a marca: espaco ou x
2$:
    ld a, (hl)
    inc hl
    or a, a
    jr nz, 2$
    ld b, a
    bit 6, c
    jr nz, 3$
    ld c, (hl)
    inc hl
    add hl, bc
    ld c, (hl)
    inc hl
    add hl, bc
    jr 1$
3$:
    ld a, 4(ix)
    ld (_cheat_fim), a
    ld de, (_cheat_tam)
    call 5$
    ld (_cheat_tam), de
    ld e, 6(ix)
    ld d, 7(ix)
    call 5$
    ld 6(ix), e
    ld 7(ix), d
    jr 1$
4$:
    ld l, 6(ix)
    ld h, 7(ix)
    ld (hl), a
    ld hl, (_cheat_tam)
    ld de, #_pause_org
    sbc hl, de
    ld (_cheat_tam), hl
    ld l, 5(ix)
    pop ix
    ret
5$:
    ld c, (hl)
    inc hl
    ld a, c
    or a, a
    ret z
    ld b, #0
    ldir
    ret

;void bi_ficha_perfil();
;poe o perfil de _est_ficha em EST_FICHA, ou 0 se nao ha
_bi_ficha_perfil::
    ld a, #EST_B1
    ld (REG_BNK_CFG2), a
    ld de, #EST_FICHA
    xor a, a
    ld (de), a
    ld hl, (_est_ficha)
    ld a, h
    or a, l
    jr z, 1$
    inc hl
    ld b, (hl)
    inc hl
    ld a, (hl)
    sub a, #EST_MARCA   ;arquivo cortado no meio
    ld c, a
    jr nz, 2$
    ld a, b
    ld (_pause_fim), a
    ld b, c
    dec c
    ldir
    jr 1$
2$:
    ld hl, #0
    ld (_est_ficha), hl
1$:
    ld a, #BCFG_ROM_BANK
    ld (REG_BNK_CFG2), a
    ret

;void bi_est_remendo(u8 *buff, u8 sector, u8 write);
;_est_miracle: 1 = e esse jogo, 2 = e tem lugar para as rotinas
_bi_est_remendo::
    push ix
    ld ix, #0
    add ix, sp
    ld l, 4(ix)
    ld h, 5(ix)
    ld a, 6(ix)
    or a, a
    jr nz, 3$
    bit 0, 7(ix)
    jr nz, 1$
    ld (_est_miracle), a
    ld de, #8
    add hl, de
    ld de, #est_rst8
    ld b, #8
    call est_igual
    jr nz, 9$
    ld de, #0x13f - 16
    add hl, de
    ld de, #est_um
    ld b, #6
    call est_igual
    jr nz, 9$
    ld a, #1
    ld (_est_miracle), a
    jr 9$
1$:
    ld a, (_est_miracle)
    cp a, #2
    jr nz, 9$
    ld de, #12
    add hl, de
    ld de, #EST_REM
    call 2$
    ld de, #0x13f - 15
    add hl, de
    ld de, #EST_REM + (est_rem1 - est_rem)
    call 2$
    jr 9$
2$:
    ld (hl), #0xc3
    inc hl
    ld (hl), e
    inc hl
    ld (hl), d
    inc hl
    ret
3$:
    cp a, #63
    jr nz, 9$
    ld de, #EST_REM - 0x7e00
    add hl, de
    ld b, #est_rem_fim - est_rem
    bit 0, 7(ix)
    jr nz, 5$
    ld a, (_est_miracle)
    cp a, #1
    jr nz, 9$
4$:
    ld a, (hl)
    inc hl
    inc a
    jr nz, 9$
    djnz 4$
    ld a, #2
    ld (_est_miracle), a
    jr 9$
5$:
    ld a, (_est_miracle)
    cp a, #2
    jr nz, 9$
    ex de, hl
    ld c, b
    ld b, #0
    ld hl, #est_rem
    ldir
9$:
    pop ix
    ret
est_igual:
    ld a, (de)
    cp a, (hl)
    ret nz
    inc de
    inc hl
    djnz est_igual
    ret
est_rst8:
    .db 0x7b, 0xd3, 0xbf, 0x7a, 0xd3, 0xbf, 0xc9, 0xff
est_um:
    .db 0xf5, 0xcf, 0xf1, 0xd3, 0xbe, 0xc9
