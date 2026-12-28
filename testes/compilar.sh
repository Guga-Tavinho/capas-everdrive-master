set -e
cd "$1"; B=C:/SDCC/bin; rm -f *.rel *.IHX *.SMX *.SMS *.MSO
$B/sdasz80 -l -o bios_msed_sms.rel bios_msed.s & $B/sdasz80 -l -o sys_sms_a_sms.rel sys_sms_a.s &
for f in browser disk fat main os_msed str sys sys_sms; do $B/sdcc -mz80 --xram-loc 0xc000 -c $f.c -o ${f}_sms.rel -D CART_MSED $OPT & done; wait
$B/sdcc -mz80 --data-loc 0xc000 --no-std-crt0 bios_msed_sms.rel sys_sms_a_sms.rel browser_sms.rel disk_sms.rel fat_sms.rel main_sms.rel os_msed_sms.rel str_sms.rel sys_sms.rel sys_sms_sms.rel -o MSOS.IHX
$B/makebin -s 31744 < MSOS.IHX > MSOS.SMX || true
cat MSOS.SMX font_sms.bin > MSOS.SMS
grep -m1 -E "^_CODE" MSOS.map; grep -m1 -E "^_DATA" MSOS.map; ls -l MSOS.SMS
