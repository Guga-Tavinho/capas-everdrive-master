
#include "types.h"
#include "fat.h"
#include "sys.h"
#include "bios.h"
#include "error.h"
#include "disk.h"
#include "str.h"
#include "os.h"

#ifdef CART_MSED


#define OS_SAVE_FILE_SIZE 16384
#define OS_EMPTY_RAM_BYTE 0
#define SAVE_DIR "/SAVE"
#define FICHA_ARQUIVO "/SAVE/save-states.dat" //o que o save state precisa saber de cada jogo. formato em COMO-FUNCIONA.md
#define CHEAT_ARQUIVO "/SAVE/cheats-jogos.dat" //formato em osCheats. com mais de 8 letras: o fat so acha nomes longos

#define CFG_CDM_MAP 8
#define CFG_ROM_WE_OFF 32
#define CFG_SMS_MODE 64

typedef struct {
    u8 file_name[256];
    u8 sync_name[256];
    u8 run_cfg;
    u16 crc;
    u8 os_cfg; //CFG_MARCA com CFG_SEM_PAUSE, CFG_SEM_EST e CFG_VOLTA, outro valor = tudo ligado
} RomInfo;

#define CFG_MARCA 0xA0
#define CFG_SEM_PAUSE 1 //pause pelo controle desligado
#define CFG_SEM_EST 2 //save state desligado
#define CFG_VOLTA 4 //volta ao menu ligada. ao contrario das outras porque 0xA5 era pause desligado
#define SECTOR_SIZE 512
#define RAM_CODE_SIZE 64 //area extra do buffer usada por bi_pause_sector
#define PAUSE_SECTORS 64 //parte do jogo sempre acessivel, 32KB
//osPausePass. bit 0 = aplica os remendos, bit 1 = grava
#define PASSE_ACHA 0 //procura onde por o hook
#define PASSE_ACHA2 1 //idem, com os remendos da ficha e dos cheats
#define PASSE_GRAVA 3
#define PASSE_SOMA 4 //so est_soma
#define CHEAT_MAX 18 //em cada jogo: o que guiDrawMenu consegue mostrar
#define CHEAT_RAM 48 //bytes de codigo que o hook recebe
#define CHEAT_UM 24 //bytes de codigo de um cheat so: osCheats desmarca depois de passar do limite
#define CHEAT_ROM 64 //bytes de remendos de todos os cheats do jogo
#define MENU_MAX_SECTORS 1920 //960KB, os ultimos 64KB sao de bi_menu_grava


void bi_update_os_usb();


void bi_set_rom_bank(u8 bank);
void bi_set_ram_bank(u8 bank);


u8 osSelectGame(FatFullRecord *rec);
u8 osStartGame();
void osAbout();
void osCfgToggle(u8 bit);
u8 osPausePass(u8 modo);
u8 osPauseFind(FatFullRecord *rec, u8 modo);
u8 osFicha(FatFullRecord *rec);
u8 osCheats(FatFullRecord *rec);
u8 osOpenRom(FatFullRecord *rec);
u8 osSaveSram();
void osCLeanGameSram();
u8 osLoadSram();
u8 osSaveRamMenu(FatFullRecord *rec);
u8 osSramToFile(FatFullRecord *rec);
u8 osFileToSram(FatFullRecord *rec);
u8 osUpdateMenu(FatFullRecord *rec);
u8 osUpdate(FatFullRecord *rec);
void osSelectGameUsb();
void osUpdateUsb();

void bi_install_os();
u8 bi_pause_sector(u8 *buff, u8 sector, u8 write);
void bi_pause_scan(u8 *buff, u8 sector);
u8 bi_menu_grava(u8 *buff);
void bi_est_remendo(u8 *buff, u8 sector, u8 write);
void bi_ficha_setor(u8 *buff, u8 sector, u8 write);
u8 bi_ficha_busca(u8 *buff);
void bi_ficha_perfil();
u8 bi_cheats(u8 *buff, u8 **menu);


u8 cart_3e;
u16 joy;
u8 bi_card_type;
u16 ram_ptr;

#define OS_RAM_SIZE 4096
u8 os_ram[OS_RAM_SIZE];
u8 flash_erase_code[128];
u8 spi_to_rom_code[128];
u8 usb_to_rom_code[128];
u16 pause_pos; //endereco do hook no jogo, 0 = jogo sem suporte
u8 pause_org[CHEAT_RAM + CHEAT_UM + 10]; //cheats, inicio original da interrupcao e a volta para o resto dela
u16 cheat_tam; //quantos bytes de pause_org sao dos cheats
u8 cheat_rom[CHEAT_ROM + 1]; //remendos dos cheats, como os de est_ficha
u8 cheat_fim; //setores que eles alcancam, 0 = nenhum cheat ligado
u8 cheat_lido; //1 = fat_dir tem os cheats do jogo escolhido
u8 pause_len; //tamanho do hook com pause_org
u8 pause_slot1; //1 = o jogo troca o banco de 0x4000-0x7fff
u8 pause_ult; //ultimo byte do setor anterior
u8 *pause_hook; //hook escolhido: chama o pause do jogo ou congela
u8 pause_tam; //tamanho dele, sem pause_org
u8 pause_menu; //1 = hook com volta ao menu, 0 = so o pause
u8 pause_tipo; //entrada de menu_rom
u8 pause_cdm; //1 = mapper da codemasters
u8 est_miracle; //2 = alex kidd in miracle world, recebe bi_est_remendo
u16 pause_sig; //assinatura do setor 0, para pause_lista e pause_congela
u8 pause_antigo; //1 = o setor 0 chama um hook onde tools/pause_patch.py poe o dele
u16 est_soma[2]; //somas dos setores 0 e 63 do jogo, a chave dele em FICHA_ARQUIVO
u8 *est_ficha; //setor do jogo: onde comecam os remendos, quantos setores eles alcancam, perfil, remendos. 0 = nao tem
u8 pause_fim; //setores gravados por osPausePass
u16 pause_volta; //para onde ia a interrupcao antes desse hook, 0 = rom sem ele
RomInfo *rom_inf;
u8 os_cfg; //copia de rom_inf->os_cfg. bi_menu_grava tambem usa

//o hook de tools/pause_patch.py em 0x7fd8, ate o jp para a interrupcao do jogo
const u8 pause_velho[] = {
    0xf5, 0xdb, 0xdc, 0xe6, 0x31, 0x20, 0x0a, 0xdb, 0xdc, 0x2f, 0xe6, 0x31, 0x20, 0xf9,
    0xcd, 0x66, 0x00, 0xf1, 0xc3
};
#define VELHO_POS 0x7fd8
#define VELHO_SIZE 24

u8 osInit() {

    u8 resp;
    rom_inf = (RomInfo *) 0x8000;


    bi_init();
    sysInit();

    ram_ptr = OS_RAM_SIZE;

    gSetFont((u8 *) 0x8000 - 1024);

    gCleanScreen();
    gDrawStringCx("Sistema iniciando...", 12);
    gRepaint();

    bi_set_ram_bank(1);
    os_cfg = rom_inf->os_cfg;
    if ((os_cfg & 0xf8) != CFG_MARCA)os_cfg = CFG_MARCA | CFG_VOLTA;
    if (rom_inf->crc != 0xaa55) {

        rom_inf->run_cfg = 0;
        rom_inf->crc = 0xaa55;
        rom_inf->file_name[0] = 0;
        osCLeanGameSram();

        gCleanScreen();
        gDrawStringCx("Settings reset to default", 10);
        gDrawStringCx("Press any key", 12);
        gRepaint();
        sysJoyWait();
        gCleanScreen();
        gSetXY(0, 0);
    }
    bi_set_rom_bank(1);

    resp = diskInit();
    if (resp)return resp;

    resp = fat_init();
    if (resp)return resp;

    return 0;
}

#if 0 //sem uso
u8 osUsbListene2r() {
    return 0;
}
#endif

void osUsbListener() {

    u8 cmd;



    if (bi_usb_rd_busy())return;


    cmd = bi_usb_rd_byte();
    if (cmd != (u8) '+')return;

    cmd = bi_usb_rd_byte();

    switch (cmd) {

        case 't':
            bi_usb_wr_byte((u8) 'k');
            break;
        case 'g':
            osSelectGameUsb();
            osStartGame();
            break;
        case 'o':
            //usbWriteOS();
            osUpdateUsb();
            break;
        case 's':
            //FIFO_WR_BUSY;
            //FIFO_PORT = OS_VERSION;
            break;
        case 'f':
            //FIFO_WR_BUSY;
            //*fifo_port = FIRM_VERSION;
            break;
    }

}

u8 osRomMenu(FatFullRecord *rec) {

    u8 sel;
    u8 resp;
    const u8 * rom_menu_str[] = {
        "Menu de arquivos", "Carregar e iniciar", "Apenas carregar", "Cheats", 0
    };

    cheat_tam = 0;
    cheat_rom[0] = 0;
    cheat_fim = 0;
    cheat_lido = 0;
    for (;;) {
        sel = guiDrawMenu(rom_menu_str, 0);
        if (sel != 2)break;
        resp = osCheats(rec);
        if (resp)return resp;
    }
    if (sel > 2)return 0;

    resp = osSelectGame(rec);
    if (resp || sel)return resp;
    return osStartGame();
}

u8 osFileMenu(FatFullRecord *rec) {

    u8 resp = 0;
    const u8 * zip_list[] = {"zip", "rar", "7z", "7z ", 0};
    const u8 * zip_menu_str[] = {
        "File Menu", "ROM file must be unzipped", 0
    };


    if (str_extension(".mso", rec->name)) {
        return osUpdateMenu(rec);
    } else if (str_extension_list(zip_list, rec->name)) {
        guiDrawMenu(zip_menu_str, 0);
        return 0;
    } else if (str_extension(".srm", rec->name)) {
        resp = osSaveRamMenu(rec);
    } else {
        resp = osRomMenu(rec);
    }
    return resp;
}

void *osMallocRam(u16 size) {

    if (ram_ptr < size) {
        guiPrintError(ERR_OUT_OF_RAM1);
        for (;;)osUsbListener();
    }

    ram_ptr -= size;
    return (void *) &os_ram[ram_ptr];
}

void osReleaseRam(u16 size) {

    ram_ptr += size;
    if (ram_ptr > OS_RAM_SIZE) {
        guiPrintError(ERR_OUT_OF_RAM2);
        for (;;)osUsbListener();
    }
}

void g_set_vdp_reg(u8 reg, u8 val);

u8 osMainMenu() {

    u8 selector;
    const u8 * menu_str[] = {
        "Menu principal", "Iniciar jogo", "Sobre", 0, 0, 0, 0
    };


    selector = 0;
    for (;;) {
        gCleanScreen();
        menu_str[3] = os_cfg & CFG_SEM_PAUSE ? "Pause no controle: nao" : "Pause no controle: sim";
        menu_str[4] = os_cfg & CFG_SEM_EST ? "Save State: nao" : "Save State: sim";
        menu_str[5] = os_cfg & CFG_VOLTA ? "Voltar ao menu: sim" : "Voltar ao menu: nao";
        selector = guiDrawMenu(menu_str, selector);
        if (selector == 0)osStartGame();
        if (selector == 1)osAbout();
        if (selector == 0xff)break;
        if (selector > 1)osCfgToggle(1 << (selector - 2)); //na ordem de CFG_SEM_PAUSE, CFG_SEM_EST e CFG_VOLTA
    }


    return 0;
}

//liga ou desliga CFG_SEM_PAUSE, CFG_SEM_EST ou CFG_VOLTA. vale para o proximo jogo carregado
void osCfgToggle(u8 bit) {

    os_cfg ^= bit;
    bi_set_ram_bank(1);
    rom_inf->os_cfg = os_cfg;
    bi_set_rom_bank(1);
}

//rom que ja veio com o pause de tools/pause_patch.py: desfaz no buffer, para ela receber
//o hook com a volta ao menu. retorna 1 quando acaba de achar: ai le de novo do inicio
u8 osPauseVelho(u8 *buff, u8 sector) {

    u8 i;

    if (sector == 0) {
        pause_antigo = buff[0x38] == 0xc3 && *((u16 *) &buff[0x39]) == VELHO_POS;
        if (pause_volta)*((u16 *) &buff[0x39]) = pause_volta;
    }
    if (sector != VELHO_POS / 512 || !pause_antigo)return 0;

    buff += VELHO_POS % 512;
    if (!pause_volta) {
        for (i = 0; i < sizeof (pause_velho); i++) {
            if (buff[i] != pause_velho[i])return 0;
        }
        pause_volta = *((u16 *) &buff[i]);
        return 1;
    }
    for (i = 0; i < VELHO_SIZE; i++)buff[i] = 0xff;
    return 0;
}

//procura onde por o hook de pause (pause_pos), ou grava os primeiros pause_fim setores com
//ele. modo = PASSE_, veja bi_pause_sector
u8 osPausePass(u8 modo) {

    u8 i;
    u8 fim = 0;
    u8 resp = 0;
    u8 *buff = osMallocRam(SECTOR_SIZE + RAM_CODE_SIZE);

    for (i = 0; i < (modo == PASSE_GRAVA ? pause_fim : PAUSE_SECTORS) && file.sec_available; i++) {
        resp = fat_read(buff, 1, RAM);
        if (resp)break;
        if (osPauseVelho(buff, i))break;
        if (modo != PASSE_GRAVA)bi_pause_scan(buff, i);
        if (modo == PASSE_SOMA) {
            bi_ficha_setor(buff, i, 0);
            continue;
        }
        bi_est_remendo(buff, i, modo);
        bi_ficha_setor(buff, i, modo);
        if (!fim)fim = bi_pause_sector(buff, i, modo);
        //a volta ao menu precisa saber dos bancos, entao olha ate o fim
        if (fim && !(pause_menu && pause_pos))break;
    }
    osReleaseRam(SECTOR_SIZE + RAM_CODE_SIZE);

    return resp;
}

//escolhe o hook e o lugar: com a volta ao menu se der, senao so o pause
u8 osPauseFind(FatFullRecord *rec, u8 modo) {

    u8 resp;
    u8 *buff;
    u16 volta;

    pause_volta = 0;
    pause_menu = 0;
    if (modo != PASSE_SOMA && file.sec_available <= MENU_MAX_SECTORS) {
        buff = osMallocRam(SECTOR_SIZE + RAM_CODE_SIZE);
        pause_menu = bi_menu_grava(buff);
        osReleaseRam(SECTOR_SIZE + RAM_CODE_SIZE);
    }

    for (;;) {
        pause_pos = 0;
        volta = pause_volta;
        resp = osPausePass(modo);
        if (resp)return resp;
        resp = osOpenRom(rec);
        if (!resp && volta != pause_volta)continue;
        if (resp || !pause_menu)return resp;

        if (pause_slot1)pause_tipo -= 2;
        if (pause_pos >= 0x4000 && pause_tipo != 3)pause_pos = 0;
        if (pause_pos && !pause_cdm)return 0;
        pause_menu = 0;
    }
}

//procura o jogo em FICHA_ARQUIVO ou CHEAT_ARQUIVO e poe o setor dele em est_ficha
void osBusca(u8 *nome) {

    u8 n;
    u8 *buff = (u8 *) fat_dir; //o browser e osLoadSram leem de novo
    FatFullRecord *dat = (FatFullRecord *) osMallocRam(sizeof (FatFullRecord));

    est_ficha = 0;
    if (!fat_open_file_by_name(nome, dat, 0)) {
        //um setor com as chaves de 128 jogos, os 128 setores deles, e assim por diante
        while (!fat_read(buff, 1, RAM) && !est_ficha) {
            n = bi_ficha_busca(buff);
            if (fat_skip_sectors(n ? n - 1 : 128))break;
            if (n)est_ficha = buff;
        }
    }
    osReleaseRam(sizeof (FatFullRecord));
}

//tela dos cheats do jogo. o setor dele em CHEAT_ARQUIVO: setores que os remendos alcancam,
//quantos bytes de codigo cabem no hook, e para cada cheat "[ ] nome", 0, tamanho e codigo para o hook, tamanho e remendos. 0 no fim.
//o codigo so pode usar a e f
u8 osCheats(FatFullRecord *rec) {

    u8 *menu[CHEAT_MAX + 2];
    u8 *buff = (u8 *) fat_dir;
    u8 *p;
    u8 *tit = "Cheats";
    u8 i;
    u8 sel = 0;

    if (!cheat_lido) {
        cheat_lido = 1;
        i = osOpenRom(rec);
        if (!i)i = osPauseFind(rec, PASSE_SOMA);
        if (i)return i;
        osBusca(CHEAT_ARQUIVO);
        if (!est_ficha || buff[2] != '[')buff[2] = 0;
    }

    for (;;) {
        i = bi_cheats(buff, menu + 1);
        if (cheat_tam > buff[1]) {
            p[1] = ' ';
            tit = "Sem espaco para mais";
            continue;
        }
        menu[0] = tit;
        tit = "Cheats";
        if (!i) {
            menu[1] = "Nenhum para este jogo";
            menu[2] = 0;
        }
        gCleanScreen();
        sel = guiDrawMenu(menu, sel);
        gCleanScreen();
        if (sel == 0xff || !i)return 0;
        p = menu[sel + 1];
        p[1] ^= ' ' ^ 'x';
    }
}

//o que o save state precisa saber do jogo. o perfil fica na ram com bateria, para est_perfil
u8 osFicha(FatFullRecord *rec) {

    est_ficha = 0;
    if (!(os_cfg & CFG_SEM_EST))osBusca(FICHA_ARQUIVO);
    bi_ficha_perfil();
    return osOpenRom(rec);
}

//abre a rom e pula o cabecalho de 512 bytes, se houver
u8 osOpenRom(FatFullRecord *rec) {

    u8 resp = fat_open_file(rec, 0);
    if (resp)return resp;
    if ((file.sec_available & 1) != 0)resp = fat_skip_sectors(1);
    return resp;
}

u8 osExitBrowser() {
    osMainMenu();
    return 0;
}

u16 osGetDate() {
    return 0;
}

u16 osGetTime() {
    return 0;
}


//tela Sobre, com um 0 entre as linhas. cabem 31 letras em cada uma
#define SOBRE_GG "EverDrive GG\0Developed by:\0I. Golubovskiy"
const u8 sobre_str[] = SOBRE_GG "\0"
        "Suporte:\0"
        "Instagram: @tavinho.games\0"
        "Youtube: @tavinho-games\0"
        "GitHub: Guga-Tavinho\0"
        "\0"
        "Controles:\0"
        "Esq/Dir - Alternar pagina\0"
        "1 - Menu de arquivos\0"
        "2 - Voltar\0"
        "2 na raiz - Menu principal\0"
        "Cima + 1 + 2 - Pause\0"
        "Cima + 1 + 2 (5seg) - Reiniciar\0"
        "Baixo + 1 + 2 - Save State\0"
        "Esquerda + 1 + 2 - Load State";

void osAbout() {

    u8 *str = (u8 *) sobre_str;
    u8 x = 6;
    u8 y = 3;

    if (!bi_is_gg_cart()) {
        str += sizeof (SOBRE_GG);
        x = 1;
        y = 6;
    }

    gCleanScreen();
    for (; y < 20; y++) {
        gSetPal(y < 5 || y == 6 || y == 11 ? 4 : 0); //titulos
        gDrawString(str, x, y);
        while (*str++);
    }

    gDrawString("VS: 2.4", 2, 23);

    gRepaint();

    sysJoyWait();
}

/*
CFG_ROM_REGS_ON = 1
CFG_SPI_SS = 2
CFG_SPI_FULL_SPEED = 4
CFG_CDM_MAP = 8
CFG_AUTO_BUSY = 16
CFG_ROM_WE_OFF = 32
CFG_SMS_MODE = 64*/

#define REG_CFG *((u8 *)0xfff8)

u8 osStartGame() {

    u8 cfg;
    g_set_vdp_reg(1, 0);

    if ((rom_inf->run_cfg & CFG_SMS_MODE)) {
        REG_CFG |= CFG_SMS_MODE;
    }

    if (bi_is_gg_cart()) {
        gSetSGpal();
    }



    bi_set_ram_bank(1);
    cfg = CFG_ROM_WE_OFF | rom_inf->run_cfg;
    bi_set_rom_bank(1);



    bi_start_game(cfg);
    return 0;
}

void osSetRomCfg(u8 *name) {

    volatile u8 norm_size;
    volatile u8 codemasters = 1;
    volatile u8 *rom_ptr = (u8*) 0xbfe9;
    u8 i;
    u8 run_cfg;

    run_cfg = 0;

    *(u8 *) 0xffff = 1;
    bi_set_rom_bank(1);
    norm_size = *((u8 *) 0xbfff);
    norm_size &= 0xf;



    if (norm_size == 0x0c)norm_size = 2;
    else
        if (norm_size == 0x0e)norm_size = 4;
    else
        if (norm_size == 0x0f)norm_size = 8;
    else
        if (norm_size == 0x00)norm_size = 16;
    else
        if (norm_size == 0x01)norm_size = 32;
    else
        norm_size = 64;

    if (norm_size != *((u8 *) 0xbfe0) && norm_size != 2)codemasters = 0;

    if (*rom_ptr++ == 0)codemasters = 0;
    for (i = 0; i < 6; i++) {
        if (*rom_ptr++ != 0)codemasters = 0;
    }

    if (*((u8 *) 0xbfe0) < 8 || *((u8 *) 0xbfe0) > 32)codemasters = 0;


    if (str_extension(".gg", name) == 0) {
        run_cfg |= CFG_SMS_MODE;
    }


    if (codemasters) {
        run_cfg |= CFG_CDM_MAP;
    }

    bi_set_ram_bank(1);
    rom_inf->run_cfg = run_cfg;
    bi_set_rom_bank(1);

    /*
    if ((run_cfg & CFG_CDM_MAP)) {
        gConsPrint("CDM MAPPER");
    }

    if ((run_cfg & CFG_SMS_MODE)) {
        gConsPrint("SMS MODE");
    } else {
        gConsPrint("GG MODE");
    }*/

}

u8 osSelectGame(FatFullRecord *rec) {

    u8 resp;
    u16 addr;
    u8 slen;
    u8 err_len;

    if (rec->size > 0x100000)return ERR_ROM_SIZE;

    gCleanScreen();
    gSetXY(1, 1);
    gSetPal(0);
    gConsPrint("");
    gConsPrint("");
    if (bi_is_gg_cart()) {
        gConsPrint("!!NAO DESLIGUE!!");
        gSetPal(0);
        gConsPrint("-------------------");
    } else {
        gConsPrint("!NAO DESLIGUE O CONSOLE!");
        gSetPal(0);
        gConsPrint("----------------------------");
    }
    gRepaint();



    resp = osSaveSram();
    if (resp)return resp;

    resp = osOpenRom(rec);
    if (resp)return resp;

    //o Game Gear ja tem Start
    pause_pos = 0;
    if ((cheat_fim || os_cfg != (CFG_MARCA | CFG_SEM_PAUSE | CFG_SEM_EST)) && !str_extension(".gg", rec->name)) {
        pause_fim = PAUSE_SECTORS;
        resp = osPauseFind(rec, PASSE_ACHA);
        if (resp)return resp;
        resp = osFicha(rec);
        if (!resp && cheat_tam)resp = osPauseFind(rec, PASSE_ACHA2); //o hook ficou maior
        if (resp)return resp;
        if (os_cfg & CFG_SEM_EST)est_miracle = 0; //sem save state o jogo nao recebe remendo
        if ((os_cfg & CFG_SEM_PAUSE) && !pause_menu && !cheat_tam)pause_pos = 0; //esse hook so tem o pause
        if (cheat_fim > pause_fim)pause_fim = cheat_fim;
    }

    err_len = file.sec_available / 128;
    if ((file.sec_available & 127) != 0)err_len++;

    gConsPrint("Apagando...");
    gRepaint();
    bi_flash_erase(0, err_len);

    gConsPrint("Escrevendo.");
    gRepaint();
    addr = 0;
    if (pause_pos || cheat_fim) {
        resp = osPausePass(PASSE_GRAVA);
        if (resp)return resp;
        addr = pause_fim;
    }

    while (file.sec_available) {
        slen = file.sec_available > 128 ? 128 : file.sec_available;
        resp = fat_read((u8*) & addr, slen, ROM);
        if (resp)return resp;
        gAppendChar((u8) '.');
        gRepaint();
    }

    bi_set_ram_bank(1);
    str_copy(rec->name, rom_inf->file_name);
    bi_set_rom_bank(1);
    resp = osLoadSram();
    if (resp)return resp;

    osSetRomCfg(rec->name);



    //gConsPrint("ok");
    gRepaint();


    return 0;
}

u8 _osSaveSram(FatFullRecord *rec) {

    u16 resp;
    u16 i;
    u8 *sram_ptr = (u8 *) 0x8000;

    bi_set_ram_bank(1);
    if (rom_inf->file_name[0] == 0)return 0;

    bi_set_ram_bank(0);
    for (i = 0; i < OS_SAVE_FILE_SIZE; i++) {
        if (*sram_ptr++ != OS_EMPTY_RAM_BYTE)break;
    }
    sram_ptr = (u8 *) 0x8000;

    if (i == OS_SAVE_FILE_SIZE)return 0;

    gConsPrint("Salvando dados da RAM...");
    gRepaint();

    bi_set_ram_bank(1);
    fat_make_sync_name(SAVE_DIR, rom_inf->file_name, "srm", rom_inf->sync_name);


    resp = fat_open_file_by_name(rom_inf->sync_name, rec, OS_SAVE_FILE_SIZE / 512);

    if (resp == FAT_ERR_PATH_NOT_EXIST) {
        resp = fat_make_dir(rec, SAVE_DIR);
        if (resp)return resp;
        resp = fat_open_file_by_name(rom_inf->sync_name, rec, OS_SAVE_FILE_SIZE / 512);
    }
    if (resp)return resp;


    bi_set_ram_bank(0);
    resp = fat_write_file(sram_ptr, OS_SAVE_FILE_SIZE / 512);
    if (resp)return resp;


    return 0;
}

u8 osSaveSram() {

    u8 resp;
    FatFullRecord *rec = (FatFullRecord *) osMallocRam(sizeof (FatFullRecord));
    resp = _osSaveSram(rec);
    osReleaseRam(sizeof (FatFullRecord));
    bi_set_rom_bank(1);

    return resp;
}

u8 _osLoadSram(FatFullRecord *rec) {

    u16 resp;
    u32 size;

    osCLeanGameSram();


    bi_set_ram_bank(1);
    fat_make_sync_name(SAVE_DIR, rom_inf->file_name, "srm", rom_inf->sync_name);


    resp = fat_open_file_by_name(rom_inf->sync_name, rec, 0);
    if (resp == FAT_ERR_NOT_EXIST)return 0;
    if (resp)return resp;

    gConsPrint("Load save RAM...");
    gRepaint();

    size = OS_SAVE_FILE_SIZE / 512;
    if (size > file.sec_available)size = file.sec_available;

    bi_set_ram_bank(0);
    resp = fat_read((void *) 0x8000, size, RAM);
    if (resp)return resp;

    return 0;
}

u8 osLoadSram() {

    u8 resp;
    FatFullRecord *rec = (FatFullRecord *) osMallocRam(sizeof (FatFullRecord));
    resp = _osLoadSram(rec);
    osReleaseRam(sizeof (FatFullRecord));
    bi_set_rom_bank(1);
    return resp;
}

void osCLeanGameSram() {

    u16 i;
    u8 *sram_ptr = (u8 *) 0x8000;

    bi_set_ram_bank(0);
    for (i = 0; i < OS_SAVE_FILE_SIZE; i++)*sram_ptr++ = OS_EMPTY_RAM_BYTE;
    bi_set_rom_bank(1);
}

u8 osSaveRamMenu(FatFullRecord *rec) {

    u8 resp;
    const u8 * sram_menu_str[] = {
        "File Menu", "Cancel", "Copy File To SRAM", "Copy SRAM To File", 0
    };
    resp = guiDrawMenu(sram_menu_str, 0);

    if (resp == 0) {
        return 0;
    } else if (resp == 1) {
        resp = osFileToSram(rec);
        return resp;
    } else if (resp == 2) {
        resp = osSramToFile(rec);
        return resp;
    }
    return 0;
}

u8 osFileToSram(FatFullRecord *rec) {

    u16 resp;
    u16 len;

    resp = fat_open_file(rec, 0);
    if (resp)return resp;

    len = rec->size / 512;
    if (rec->size % 512 != 0)len++;
    if (len > OS_SAVE_FILE_SIZE / 512)len = OS_SAVE_FILE_SIZE / 512;

    bi_set_ram_bank(0);
    resp = fat_read((u8 *) 0x8000, len, RAM);
    bi_set_rom_bank(1);
    if (resp)return resp;

    return 0;
}

u8 osSramToFile(FatFullRecord *rec) {

    u16 resp;
    u16 len;


    if (rec->size < OS_SAVE_FILE_SIZE) {
        len = rec->size / 512;
        if (rec->size % 512 != 0)len++;
    } else {
        len = OS_SAVE_FILE_SIZE / 512;
    }

    resp = fat_open_file(rec, len);
    if (resp)return resp;

    bi_set_ram_bank(0);
    resp = fat_write_file((u8 *) 0x8000, len);
    bi_set_rom_bank(1);
    if (resp)return resp;

    return 0;
}

u8 osUpdateMenu(FatFullRecord *rec) {

    u8 resp;
    const u8 * menu_str[] = {
        "Menu de arquivos", "Cancelar", "Atualizar firmware", 0
    };
    resp = guiDrawMenu(menu_str, 0);

    if (resp == 1)return osUpdate(rec);

    return 0;
}

u8 osUpdate(FatFullRecord *rec) {

    u8 resp;
    u16 addr;
    u8 *buff;
    u8 edos;

    gCleanScreen();
    gSetPal(0);
    gDrawStringCx("!NAO DESLIGUE O CONSOLE!", 11);
    gRepaint();

    if (rec->size != 0x8000)return ERR_OS_SIZE;

    resp = fat_open_file(rec, 0);
    if (resp)return resp;

    buff = osMallocRam(512);
    resp = fat_read(buff, 1, RAM);
    edos = str_cmp_len(&buff[0x80], "EDOS", 4);
    osReleaseRam(512);
    if (resp)return resp;
    if (!edos)return ERR_OS_FILE;

    resp = fat_open_file(rec, 0);
    if (resp)return resp;

    bi_flash_erase(0x10000, 1);

    addr = 128;
    resp = fat_read((u8*) & addr, 64, ROM);
    if (resp)return resp;

    bi_install_os();


    return 0;
}

void osSelectGameUsb() {

    u8 wr_len;
    u16 addr;

    gSetPal(0);
    gCleanScreen();
    gSetXY(0, 2);
    gConsPrint("USB loading...");
    gRepaint();
    wr_len = bi_usb_rd_byte();
    if (wr_len > 16 || wr_len == 0)return;

    //osSaveSram();


    gConsPrint("Flash Erase...");
    gRepaint();

    bi_flash_erase(0, wr_len);
    bi_usb_wr_byte((u8) 'k');

    gConsPrint("Copy ROM.");
    gRepaint();

    addr = 0;
    while (wr_len) {

        bi_usb_to_rom(&addr, 64);
        bi_usb_wr_byte((u8) 'k');
        addr += 64;
        bi_usb_to_rom(&addr, 64);
        bi_usb_wr_byte((u8) 'k');
        addr += 64;

        wr_len--;
        gAppendChar((u8) '.');
        gRepaint();
    }

    bi_set_ram_bank(1);
    str_copy("usb-game-savedata.sms", rom_inf->file_name);
    rom_inf->run_cfg = 0;
    bi_set_rom_bank(1);
    osLoadSram();


    /*
        vdpDrawConsStr("game upload", PAL1);
        vdp_repaint();
        FIFO_RD_BUSY;
        r_write_len = FIFO_PORT;
        if (r_write_len > 16) {
            FIFO_WR_BUSY;
            FIFO_PORT = 'e';
        }
        vdpDrawConsStr("erase...", PAL1);
        vdp_repaint();
        eprErase(0x100000, r_write_len);
        FIFO_WR_BUSY;
        FIFO_PORT = 'k';
        vdpDrawConsStr("write...", PAL1);
        vdp_repaint();
        r_usb_game_load();
        startGame();*/
}

void osUpdateUsb() {

    u16 addr;
    gSetPal(0);
    gCleanScreen();
    gSetXY(0, 2);
    gConsPrint("USB loading...");
    gRepaint();


    bi_flash_erase(0x10000, 1);
    bi_usb_wr_byte((u8) 'k');
    addr = 128;
    bi_usb_to_rom(&addr, 64);
    bi_usb_wr_byte((u8) 'k');
    bi_install_os();
}

#endif
