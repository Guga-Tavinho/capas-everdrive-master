"""Nome em portugues, sem acento e com ate 24 letras, para as descricoes da colecao de cheats do libretro."""
import html
import re

# palavra em ingles: (portugues, final que concorda com ela em "infinit?")
N = {}
for linha in """
lives|live|1up|lives cheat|lives?:Vidas:as
energy|health|life|vitality|strength (health)|hearts|hearts (health)|hearts (hits)|health/hits|hits|strength|lifebar|yellow hearts|red blocks (hits)|circles (hits)|green orbs|health main char.|health (main character)|energy and weapons|full life|health meter|life potion:Energia:a
time|overall time|seconds|minutes|timer|time underwater|time at the end:Tempo:o
ammo|bullets|weapon ammo|machine gun|machine gun rounds|ammo machine gun|weapon ammo on pick-up:Municao:a
missiles|missles:Misseis:os
bombs:Bombas:as
continues|continues (credits):Continues:os
credits|credits (continues):Creditos:os
money|gold|meseta|cash|zenny|money ($255):Dinheiro:o
magic|power magic:Magia:a
mp:MP:o
hp|h.p.:HP:o
keys|key:Chaves:as
nitro|nitros|nitoro|nitro/speed booster:Nitro:o
turbos|turbo's|boosts:Turbos:os
fuel:Combustivel:o
weapons|weapon energy|weapon energy (e)|weapon power|weapon time|magic weapons:Armas:as
special weapon|special weapons|secondary weapon|special attack|special attacks|ammo for special weapons|special power bar|specials|special items:Especial:o
potions|potion:Pocoes:as
rings|rings (99):Aneis:os
shots|cloud shots|shot:Tiros:os
grenades|ammo grenade:Granadas:as
arrows:Flechas:as
arrow-bombs:Flechas-bomba:as
air:Ar:o
points|attribute points:Pontos:os
power|beam power|power bar:Poder:o
food:Comida:a
shield|shields:Escudo:o
items|inventory:Itens:os
webs|web|spider silk:Teias:as
rocks|stones:Pedras:as
torches:Tochas:as
eggs:Ovos:os
gems:Gemas:as
balls|pinballs:Bolas:as
planes:Avioes:os
cars|cars (lives):Carros:os
ships:Naves:as
spears:Lancas:as
armor|armour|gun/ssm/eng:Blindagem:a
psycho power|esp:Poder psiquico:o
flamethrower|ammo flamethrower:Lanca-chamas:o
rockets:Foguetes:os
mines:Minas:as
iron balls|4-directional iron balls:Bolas de ferro:as
hellfires:Hellfires:os
hydras:Hydras:os
load:Carga:a
whips:Chicotes:os
fangs:Presas:as
climber:Escalador:o
floater:Paraquedas:os
papers:Jornais:os
snowflakes:Flocos de neve:os
feathers|magic feathers:Penas:as
staffs:Cajados:os
fly time tails|flight meter|fly time|flying:Voo:o
drops|drop meter:Gotas:as
charge|charge (rapid-fire gun):Carga da arma:a
stamina:Folego:o
footwork:Movimento:o
super-punch|power punch|d-punches|dynamite punches:Super socos:os
medkit:Kit medico:o
id cards:Cartoes de acesso:os
paint|paint on paintbrush:Tinta:a
bottles:Garrafas:as
effigies:Efigies:as
psycho sticks:Bastoes:os
knock downs during grudge match|knock downs:Quedas:as
time-outs|time outs:Pedidos de tempo:os
houses:Casas:as
hotels:Hoteis:os
nuts:Nozes:as
rests:Descansos:os
recovery:Recuperacao:a
damage:Dano:o
hat:Chapeu:o
garlic:Alho:o
ginseng:Ginseng:o
mandrake:Mandragora:a
black pearl:Perola negra:a
blood moss:Musgo:o
night shade:Beladona:a
sulfur ash:Enxofre:o
herbs:Ervas:as
golden apples:Macas de ouro:as
red balls:Bolas vermelhas:as
spheres:Esferas:as
polar bears:Ursos polares:os
mutant power:Poder mutante:o
blue potions|revival potion|revival potions|revival (blue) potions|return magic:Pocao da vida:a
fire & thunder magic|quake magic|firestorm magic|thunder magic:Magia:a
invincible|invincibility time|invincibility potion time|power pill time:Invencibilidade:a
ghostbusters:Cacadores:os
""".strip().splitlines():
    en, pt, fim = linha.rsplit(":", 2)
    for e in en.split("|"):
        N[e] = pt, fim
FIM = {"a": "a", "o": "o", "as": "as", "os": "os"}

# coisas que se pode ter: Always have / Have / Start with / Start with/have
T = {
    "bomb": "bomba", "bombs": "bombas", "all weapons": "todas as armas", "all items": "todos os itens", "full life": "energia cheia", "weapon": "arma",
    "invincibility": "@Invencivel", "key": "a chave", "the key": "a chave", "missiles": "misseis", "armor": "armadura", "shield": "escudo",
    "the shield": "escudo", "the sword": "a espada", "the helmet": "o capacete", "the bell": "o sino", "the gauntlet": "a luva", "the wing boots": "as botas com asas",
    "max speed": "velocidade maxima", "maximum lifebar": "energia maxima", "extended lifebar": "energia maior", "maximum gold": "dinheiro maximo",
    "maximum hearts": "coracoes ao maximo", "maximum life hearts": "coracoes ao maximo", "maximum health": "energia maxima", "max energy": "energia maxima",
    "maximum magic pots": "magia maxima", "tons of money": "muito dinheiro", "99 gold": "99 de ouro", "90,000 gold": "90.000 de ouro", "99 stars": "99 estrelas",
    "all chaos emeralds": "@Todas as esmeraldas", "all small diamonds": "todos os diamantes P", "all big diamonds": "todos os diamantes G",
    "rapid fire power-up": "@Tiro rapido", "spread gun": "tiro espalhado", "flamethrower": "lanca-chamas", "ray gun": "arma de raios", "psycho gun": "arma psiquica",
    "rocket launcher": "lanca-foguetes", "full power rifle": "rifle no maximo", "laser power-up": "laser", "gun power-up": "arma melhor", "speed power-up": "mais velocidade",
    "multi fire power-up": "tiro multiplo", "space lasers": "laser", "the gun": "a arma", "nunchucks": "nunchaku", "life potion": "pocao da vida", "max shot power": "tiro no maximo",
    "forcefield": "campo de forca", "flying stone": "pedra de voo", "droid": "o robo", "motorcycle": "a moto", "peticopter": "o peticoptero", "speed shoes": "tenis veloz",
    "all quest items": "todos os itens", "all runes": "todas as runas", "all stones": "todas as pedras", "ninjutsu and it is infinite": "@Ninjutsu infinito",
    "all weapons, shields, armor & boots": "todo o equipamento", "excalibur": "a Excalibur", "ladder": "a escada", "canoe": "a canoa", "umbrella": "guarda-chuva",
    "skateboard": "o skate", "snorkel": "o snorkel", "hang glider": "a asa-delta", "torch": "a tocha", "bucket": "o balde", "cement": "o cimento", "house key": "a chave da casa",
    "attic key": "a chave do sotao", "thief's key": "a chave do ladrao", "tree key": "a chave da arvore", "teleport powder": "po de teletransporte", "telepathy ball": "bola de telepatia",
    "power bracelet": "bracelete de poder", "cane of flight": "bengala voadora", "cloth": "manto", "magic capsule a (attack)": "capsula A", "magic capsule b (barrier)": "capsula B",
    "moonstone medallion": "medalhao da lua", "hirotta stone": "pedra Hirotta", "letter to nibana": "carta para Nibana", "ring & power bracelets": "aneis e braceletes",
    "stone hammers": "martelos de pedra", "legend sword": "espada lendaria", "legend armor": "armadura lendaria", "legend shield": "escudo lendario", "ceramic boots": "botas de ceramica",
    "knight sword": "espada do cavaleiro", "knight armor": "armadura cavaleiro", "knight shield": "escudo do cavaleiro", "trident": "tridente", "ship": "o navio", "droid": "o robo",
    "fire magic": "magia de fogo", "water magic": "magia de agua", "earth magic": "magia de terra", "thunder magic": "magia do trovao", "birdfly": "Birdfly", "e-suit": "o traje E",
    "all items (invincible) (after dying or in the menu)": "", "letters x and t": "as letras X e T", "no damage": "@Sem dano", "red squid": "@Energia infinita",
}

# frases inteiras. vazio = nao serve
F = {}
for linha in """
invincibility|invincible|invulnerability|never die|always invincible|take no damage|enemies can't hit you|enemies don't hurt you|invinicibility|aircraft invincibility|debug invincibility|developer's invincibility|can't crash or be shot down|duke is always invincible|hero is impervious to most attacks|wonderboy is invulnerable|you never crash|invincible to enemy attacks|invulnerable to enemies|invincibility against enemies|infinite health against enemies|conditional invincibility|temporary invincibility|spell (protection from monsters)|never die even if your health runs out|don't die when life reaches 0|simi-invulnerability|invincible (character flickers though)|enable debug invincibility|have no damage|no damage|infinite invincible|invincibility cheat|enemies die when they touch you:Invencivel
invulnerable to spikes|infinite health against spikes:Espinhos nao machucam
invulnerable to fire:Fogo nao machuca
invulnerability (blinking)|invincibility (blinking)|invincibility (flashing):Invencivel (piscando)
invincibility (after being hit)|invulnerability after being hit|invincible after 1 hit (time still decreases)|get hit once for invincibility:Invencivel apos um golpe
invincibility (after dying)|invincibility (after dying) (blinking)|invincibility (blinking) (after dying):Invencivel apos morrer
don't lose rings when hit:Nao perde os aneis
don't die when hit with no rings:Nao morre sem aneis
infinite lives and shield:Vidas e escudo infinitos
1-hit kills enemies|one hit kills|enemies have no health|enemies have no life|one hit kills some enemies|hit anywhere:Mata com um golpe
one hit kills bosses|bosses die in 1 hit|boss dies in 1 hit|most bosses die with 1 hit:Mata o chefe num golpe
bosses are never invincible:Chefe sem protecao
high jump|jump higher|higher jumps|mega jumps|moon jump|mickey jumps higher|jump as high as you want|high jump (always have boots)|super jump|jump to any height (hold jump to go higher, release to descend)|jump as high as you want with descent control|high jump (makes buzzing noise):Pulo alto
multi-jump|jump in mid air|jump in mid-air|jump in midair|shion can multi-jump:Pula no ar
walk through walls|swim through objects cheat|walk anywhere:Atravessa paredes
walk through enemies (but not spikes):Atravessa inimigos
walk over water and quicksand:Anda sobre a agua
rapid fire weapons|faster rate of fire|rapid fire on controller buttons|super rapid fire|normal gun acts like rapid fire shot|rapid fire:Tiro rapido
rapid fire birdfly (instant return):Birdfly rapido
max speed|maximum speed|go maximum speed!:Velocidade maxima
max power|maximum power|power at maximum|mega power|maximum firepower|max attack|maximum shot power|infinite/max supreme power|zillion power at maximum:Poder maximo
max health|infinite/max health|max hp:Energia maxima
max defense|maximum def:Defesa maxima
max stamina:Folego maximo
max skill:Habilidade maxima
maximum str:Forca maxima
luck at maximum:Sorte maxima
accuracy at maximum:Precisao maxima
max primary weapon power|max regular weapon power:Arma no maximo
max special weapon power|max secondary weapon power:Especial no maximo
maximum hammer power:Martelo no maximo
maximum gold|have maximum gold|money:Dinheiro maximo
maximum experience|exp:Experiencia maxima
maximum level|level at maximum (18):Nivel maximo
rapidly gain levels:Sobe de nivel rapido
items are free|almost everything free:Tudo de graca
no random battles|never battle|no enemies:Sem batalhas
lots of random battles:Muitas batalhas
monster generators generate no monsters:Sem monstros novos
freeze timer|stop timer|stop time counter|time doesn't decrease|timer doesn't decrease|infinite time (stops countdown timer)|unlimited time|freeze timer - ruff trux time trial:Tempo parado
timer counts down slower|timer counts down much slower:Tempo mais lento
freeze lap timer|p1 freeze lap timer:Tempo da volta parado
low timer|low time:Tempo sempre baixo
always 1st place|always end in 1st place|always finish in 1st place|always first place|finish first everytime|race ends after crossing finish line:Sempre em primeiro
race 1 lap to win:Vence com 1 volta
p1 always on last lap|p1 always on last lap (3 lap race)|p1 always on last lap (5 lap race):Sempre na ultima volta
cpu can't score|cpu/p2 never scores|p2/cpu never scores|p2/cpu's team never scores|player 2 never scores|team 2 never scores|team 2/cpu never scores|team two never scores|team 2 scores 0|no games scored by cpu|team 2 never scores (left team on screen at pitching screen)|team 2 never scores (right side)|team 2/cpu never scores (right on scoreboard)|team 2 never scored:Rival nao pontua
team 1 scores 99|team 1 scores 9|team 1 has a high score|team 1 has a high scores|high score team 1/p1|team 1/p1 always scores 99 (left on scoreboard)|team 1 scores 9 (left side)|player 1 has a high score|p1/cpu has high score:Pontos altos
opponent has no health|no health p2|no health - player 2:Rival sem energia
player 1 only has to win 1 round to advance|p1 wins soon as the round starts|automatic t.k.o.|instant end:Vence rapido
opponent has no k.o. stars:Rival sem estrelas
opponent has no specials:Rival sem especial
player 1 has maximum k.o. stars:Estrelas ao maximo
player 1 has infinite health:Energia infinita
player 1 has infinite specials:Especial infinito
referee doesn't count to 10:Juiz nao conta ate 10
always on 1st stroke|always on first shot|always on same stroke|no penalty stroke for hitting ball in water hazard or out of bounds:Sempre na 1a tacada
don't fall in bmx event:Nao cai na BMX
don't fall in skating event:Nao cai no skate
blood code activated|blood enabled|blood code:Codigo do sangue
level select|level select enabled|enable level select|enable level select menu|stage select after title screen|round select after title screen|enable round select after select mode screen|round select menu|zone select after title screen|enable stage select|enable world select|enable world select on title screen|enable track select menu|enable track select on title screen|enable stage select in options menu|stage select unlocked in options menu|unlock starting level option on title screen|enable practice mode (act select) after intro|enable scene select after starting a new game|level select act|round select|enable round select and sfx test|stage select and invincibility:Escolher fase
enable cheat menu|cheat menu enabled|boot into the cheat menu|enable cheats menu|enable secret options menu after title screen|enable debug menu|enable debug options|enable debug options in options menu|enable cheat mode|cheat mode enabled|cheat mode|key for all cheat|press 1 or 2 on title screen for debug menu:Menu secreto
enable infinite health and level skip cheats:Codigos do jogo ligados
enable level skip|level skip|stage skip|skip levels:Pular fase
infinite invincibility time|power pill always lasts as long as it does in the first level (the longest amount of time):Invencivel sem acabar
invincibility and speed shoes never run out with time:Itens nao acabam
all hearts always full|health auto replenish|fire & thunder magic stays full|full health meter:Energia sempre cheia
infinite use of all types of lemmings:Lemmings a vontade
infinite tries at the cards matching game|infinite tries card game:Cartas sem limite
infinite time in treasure rooms|infinite time - bonus stage:Bonus sem tempo
infinite time (water doesn't rise):Agua nao sobe
infinite weapon ammo on pick-up:Municao infinita
always get 4 cannons, unless you don't have any more space for them:Sempre 4 canhoes
always get 3 cannons, unless you don't have any more space for them:Sempre 3 canhoes
always receive $255 in pay:Recebe 255 por fase
always bet with 9 coins:Aposta 9 moedas
get unlimited coins at the first hidden coin spot:Moedas sem limite
gain 255 meseta from every enemy:255 Meseta por inimigo
always take the minimal amount of damage:Dano minimo
max top score:Recorde maximo
no instant death (from animals, fire etc.):Sem morte instantanea
no health loss|disable health loss from taking too much time:Demora nao tira energia
invincibility against projectiles:Tiros nao machucam
invincibility against deadly monster (appears when you take too much time):Monstro nao mata
invisibility|invisible:Invisivel
flying|make donald float in mid-air:Voar
be turbo sonic:Sonic turbo
play as 'alien':Jogar como Alien
jump warp through screens - end:Pula telas
collect one dot to finish a round|eat one pellet to complete level|get 1 chick to advance to next level|shoot 1 window to advance to next level|break 1 block to clear stage|need one hostage to open exit|automatically complete level|end level after just 1 screen|2 tiles remaining|100% completion everytime:Termina a fase rapido
all bridges built & blockades removed:Pontes prontas
all missiles destroyed:Misseis destruidos
all bosses accessable on character select screen:Escolhe os chefes
select any character to play as dural in vs com mode:Jogar com Dural
can open cage:Abre a jaula
invisibility:Invisivel
infinite items on car:Itens do carro infinitos
extra mini-ships (2):2 naves extras
opponents never score:Rival nao pontua
keep missiles after dying:Mantem os misseis
keep regular weapon power after dying|keep primary weapon power after continuing|keep regular weapon power and special weapon power after continuing:Mantem a arma
fruits fully restore vitality|l power ups fill life:Item enche a energia
p power up fills psycho power:Item enche o poder
enable 2-d mode|disable 3-d mode|disable 3-d effect|play in 2-d mode|3d fix:Modo 2D
enable fm audio:Som FM ligado
free play cheat:Jogo livre
disable all traps in round 6:Sem armadilhas (fase 6)
disable spiked gates:Portoes sem espinhos
disable game over:Sem game over
disable level speedup timer:Fase nao acelera
all items|p1 have all special items|have all items (invincible)|have 1 of each item all doors open no main cyborgs to beat:Todos os itens
p1 have all magical items of the game:Todos os itens magicos
most games are given to you:Ganha quase todos
massive wind|strong wind:Vento forte
quantity of items up to 28:28 itens
rings worth ?:
automatic t.k.o:Vence rapido
always have "red squid" (infinite health):Energia infinita
always have 100% lemmings saved (just nuke 'em to jump level):100% salvos
infinite health (both boy & girl)|infinite health and weapon energy|infinite health main char|invincibility/maximum life - player 1|infinite life p1&p2 (team 1)|infinite mcdonald's symbols:Energia infinita
infinite h.p:HP infinito
infinite mp - in battle|infinite mp - outside battle:MP infinito
infinite hearts (lives)|infinite eggs (lives)|enable infinite lives cheat|enable debug infinite lives cheat:Vidas infinitas
untouchable|canã¢â¬â¢t crash or be shot down|enable debug invincibility cheat|enable invincibility cheat - both players|invincibility + stone hammers:Invencivel
invincibility - vehicle (after being hit):Carro nao quebra
blink 2.5x longer after being hit|blink 2x longer after being hit|blink 1.5x longer after being hit|temporary invincibility after dying and at start of level lasts 1.5x longer|temporary invincibility after dying and at start of level lasts 2x longer:Protecao mais longa
don't lose health units when you drop off some ledges:Queda nao machuca
infinite health (caramon):Energia Caramon
infinite health (flint):Energia Flint
infinite health (raistlin):Energia Raistlin
infinite health (sturm):Energia Sturm
infinite health (tanis):Energia Tanis
infinite health (tasslehoff):Energia Tasslehoff
infinite energy (action levels):Energia (a pe)
infinite energy (car levels)|infinite energy (car):Energia do carro
infinite lives (break out):Vidas - Breakout
infinite lives (centepede)|infinite lives (centipede & breakout only):Vidas - Centipede
infinite missles (missle command):Misseis - M. Command
indestructible cities (misle command):Cidades - M. Command
infinite coins:Moedas infinitas
infinite ammo 3-way machine gun|infinite ammo 3-way shot:Tiro triplo infinito
infinite ammo death disc:Disco da morte infinito
infinite ammo laser:Laser infinito
infinite ammo missile launcher:Lanca-misseis infinito
infinite ammo shotgun:Escopeta infinita
infinite flame thrower:Lanca-chamas infinito
infinite fire bomb:Bomba de fogo infinita
infinite smart bomb:Bomba inteligente
infinite heavy bomb:Bomba pesada infinita
infinite cluster bombs:Bombas de fragmentacao
infinite basher:Escavadores infinitos
infinite blocker:Bloqueadores infinitos
infinite bomber:Bombas infinitas
infinite builder:Construtores infinitos
infinite digger:Cavadores infinitos
infinite miner:Mineiros infinitos
infinite "fire ball" blocks:Bolas de fogo infinitas
infinite "nuke" blasts:Bombas infinitas
infinite "s" (police calls) p1:Policia sem limite
infinite level 1 magic|infinite shield magic:Magia infinita
infinite plates:Pratos infinitos
infinite green orbs p1 (hits):Energia infinita
infinite red/yellow bar:Barra infinita
infinite rings (99 - get 1 ring to go to "bonus" stage )|infinite rings (07 - use if you don't want to go to "bonus" stage):Aneis infinitos
infinite sand timer|infinite time (in hourglass)|infinite time - ruff trux time trial|no time limit|double clone has no time limit:Tempo infinito
infinite stamina - swimming:Folego infinito
infinite paint on paintbrush (level 1 only):Tinta infinita (fase 1)
infinite stones:Pedras infinitas
infinite mutant power (blue bar):Poder mutante infinito
infinite nitros/mines - both players:Nitro infinito
instant armageddon:Armageddon na hora
absorb suit:Traje que absorve
light suit:Traje de luz
access goro on character select screen:Escolher o Goro
acess shao kahn on chatacter select screen:Escolher Shao Kahn
always fight power-up pods:Sempre vem melhorias
always have the longer bounce mat|have the longer bounce mat:Cama elastica maior
always have shot|have shot and it is infinite:Tiro infinito
always have bit units (power spheres):Ter as esferas
always have a strange weapon:Arma estranha
banana gun from start:Pistola de banana
boomerang from start:Bumerangue
bombs from the start:Comecar com bombas
glider from the start:Comecar com asa-delta
batarang power:Batarang forte
bonus round timer starts at 40 seconds|bonus round timer starts at 30 seconds, instead of 20:Bonus com mais tempo
bonus stage after every level|bonus stage from the start:Sempre fase bonus
bosses are at far left & right of screen:Chefes nos cantos
first boss cannot shoot:1o chefe nao atira
can use ninja magic anytime:Magia a qualquer hora
cannon autofires full-power shots:Tiro forte automatico
character 1 quick level up:Personagem 1 sobe rapido
character 2 quick level up:Personagem 2 sobe rapido
character 3 quick level up:Personagem 3 sobe rapido
character 4 quick level up:Personagem 4 sobe rapido
character 2 infinite energy:Energia - Personagem 2
character 3 infinite energy:Energia - Personagem 3
character 4 infinite energy:Energia - Personagem 4
cpu has no nitros (grey car):Rival sem nitro
electro mode:Modo eletrico
enable always finish 1st cheat:Sempre em primeiro
enable easier opponents cheat:Rivais mais faceis
enable exploding opponents cheat:Rivais explodem
enable faster vehicle cheat:Carro mais rapido
enable infinite weapons option from debug menu:Armas infinitas
enable super skid cheat:Super derrapagem
enable cheats! option|enable debug menu after title screen|enable debug options in main menu:Menu secreto
enable level select on continue screen|level select zone|level select cheat enabled|round select after title screen (start a new game)|select 1p or 2p continue for round select|select any starting level|enable scene select after resuming a saved game|level select (title: up on gamepad 2)|choose any starting room|character select|press left or right on controller 2 to increase or decrease starting level:Escolher fase
full damage to victim's car (hit him once when you catch him and he dies):Prende com uma batida
get 1 clue to complete current level:Uma pista basta
get 50 red balls a bag:50 bolas por saco
grandma rescued:Vovo salva
lurch rescued:Tropeco salvo
morticia rescued:Morticia salva
pugsley rescued:Feioso salvo
have jet engine:Ter turbina
hit even longer shots:Tacada muito longa
hit longer shots:Tacada mais longa
hit anywhere - normal enemies|hit anywhere other modes:Acerta sempre
hit anywhere dragon mode:Acerta sempre (dragao)
invincibility against super drunk boss - both players:Chefe bebado nao mata
invincibility missiles (1/3)|invincibility missiles (2/3)|invincibility missiles (3/3):+Imune a misseis
item pickups don't dissapear until picked up or left behind:Itens nao somem
jump a button descent control:Controla a queda
keep bit units (power spheres) and droid after dying:Mantem esferas e robo
keep fire weapon:Mantem arma de fogo
keep flame weapon:Mantem lanca-chamas
keep primary weapon power after dying:Mantem a arma
keep secondary weapon power after dying|keep secondary weapon power after continuing:Mantem o especial
maximum gold/gold is infinite:Dinheiro infinito
maximum hp/hp is infinite:HP infinito
maximum score - 255:Pontos altos
more spraypaint from cans:Mais tinta por lata
morphing ball:Virar bola
move rocky to the far left:Rocky no canto
no city's pk energy|no enemy cheat:Sem inimigos
no moves or pushes taken:Zero movimentos
p1 always power lv 3 in special weapons:Especial nivel 3
p1 engine uprgrades|p1 max accel upgrade:Motor no maximo
p1 max item slots:Mais espaco para itens
p1 max shocks upgrade|p1 suspension upgrades:Suspensao no maximo
p1 max tires upgrade|p1 tire upgrades:Pneus no maximo
p1 max top spd upgrade|speed up 3:Velocidade maxima
p1 steering upgrades:Direcao no maximo
p1 transmission upgrades:Cambio no maximo
pick-up one "z" for max gun power:Um Z = arma maxima
player 2 can't win fights no matter how many rounds are won:Rival nunca vence
start with 5 energy|start with 5 health bars|start with 4 health bars, instead of 3|shion starts with maximum hearts|wonderboy starts with maximum hearts|start with twice as much energy and psycho power:Comecar com mais energia
start with 5 lives, instead of 2:Comecar com 5 vidas
start with 6 lives, instead of 3:Comecar com 6 vidas
start with all armor sheild weapons 99 of each item:Comecar com tudo
start with and have a capacity of 999 armor (after 1st life):Blindagem 999
start with and have a capacity of 856 armor, instead of 600 (after 1st life):Blindagem 856
start with some rings most of the time:Comecar com aneis
start a new game with $5000|start a new game with $1000:Comecar com dinheiro
start a new game at level 30:Comecar no nivel 30
start as hawk-man:Comecar Hawk-Man
start as lion-man:Comecar Lion-Man
start as lizard-man:Comecar Lizard-Man
start as mouse-man:Comecar Mouse-Man
start as piranha-man:Comecar Piranha-Man
start as hippo:Comecar hipopotamo
start as monkey:Comecar macaco
start as tiger:Comecar tigre
start every level (after level 1) with motorcycle|start level with motor bike|start with motorcycle|start with motorcycle after dying:Comecar de moto
start every level (after level 1) with peticopter|start with peticopter|start with peticopter after dying:Comecar no peticoptero
start level with speed boat:Comecar de lancha
start with ring & power bracelets:Comecar com braceletes
start with stone hammers:Comecar com martelos
start with the wing boots:Comecar botas com asas
start with maximum hearts|start with maximum life hearts|start with maximum health|start with max energy:Comecar com mais energia
start with all small diamonds:Todos os diamantes P
start with letters x and t:Comecar com X e T
super sword:Super espada
swim thru walls:Atravessa paredes
team 1 scores 153 in total|team 1 scores 153 in second period|team 1 scores high (score coloured red):Pontos altos
team 2 never scored - in first period|team 2 never scored - in total|team 2 never scores (score coloured yellow):Rival nao pontua
umbrella always active:Guarda-chuva ativo
unlock sword:Ter a espada
infinite red balls:Bolas vermelhas
infinite id cards:Cartoes infinitos
infinite time-outs:Pausas infinitas
p1 infinite arrow-bombs:Flechas-bomba J1
p2 infinite arrow-bombs:Flechas-bomba J2
legendary sword (when you pick up 1st sword):Ter espada lendaria
legendary armor:Ter armadura lendaria
legendary shield:Ter escudo lendario
legendary boots:Ter botas lendarias
have legend boots:Ter botas lendarias
hang glider:Ter a asa-delta
letter to nibana:Ter carta para Nibana
hirotta stone:Ter pedra Hirotta
moonstone medallion:Ter medalhao da lua
magic capsule a (attack):Capsula A
magic capsule b (barrier):Capsula B
have magic capsule a (attack):Capsula A
have magic capsule b (barrier):Capsula B
power bracelet|have power bracelet:Bracelete de poder
telepathy ball|have telepathy ball:Bola de telepatia
teleport powder|have teleport powder:Po de teletransporte
cane of flight|have cane of flight:Bengala voadora
cloth|cape:Ter o manto
key|key (to tower)|have key from start:Ter a chave
restorer|have restorer:Ter o restaurador
pencil|have pencil:Ter o lapis
eraser|have eraser:Ter a borracha
scroll:Ter o pergaminho
scope:Ter a mira
flute:Ter a flauta
clover:Ter o trevo
dagger:Ter a adaga
bucket:Ter o balde
bar:Ter a barra
floppy disks:Ter os disquetes
red id card:Cartao vermelho
have id card 1:Cartao 1
have id card 2:Cartao 2
have id card 3:Cartao 3
spike shoes|shoes cheat:Sapatos com pregos
pouch:Ter a bolsa
sceptre:Ter o cetro
slingshot:Ter o estilingue
walnut:Ter a noz
magic chest:Ter o bau magico
magic mirror:Ter o espelho magico
magic shield:Ter o escudo magico
golden egg:Ter o ovo de ouro
mushroom (eat to become shrunken):Ter o cogumelo
ring (causes invisibility):Ter o anel
note (clue for rumplestiltskin):Ter o bilhete
pebbles (for slingshot):Ter as pedrinhas
carrot (lures goat):Ter a cenoura
bowl (give to woodcutter):Ter a tigela
cheese (give to giant rat in cavern):Ter o queijo
fiddle (play for leprechauns):Ter o violino
beans (plant for beanstalk):Ter os feijoes
water (used on dragon in well):Ter a agua
4-leafer (protection from leprechauns):Ter o trevo
have blue egg:Ter o ovo azul
have bone:Ter o osso
have desert boots:Ter botas do deserto
have leather boots:Ter botas de couro
have fire potion:Ter pocao de fogo
have flame armor:Ter armadura de fogo
have flame shield:Ter escudo de fogo
have steel armor:Ter armadura de aco
have steel shield:Ter escudo de aco
have wood shield:Ter escudo de madeira
have leather armor|start with/have leather armor:Ter armadura de couro
have fog:Ter a neblina
have golden apple:Ter a maca de ouro
have ice bell:Ter o sino de gelo
have magic balloon:Ter o balao magico
have magic feather:Ter a pena magica
have magic oil:Ter o oleo magico
have magic rope:Ter a corda magica
have rocks:Ter as pedras
have light gun:Ter arma de luz
start with/have axe:Ter o machado
start with/have bow:Ter o arco
start with/have chain mail armor:Ter a cota de malha
start with/have cloth armor:Ter armadura de pano
start with/have crossbow:Ter a besta
start with/have dagger:Ter a adaga
start with/have flame oil:Ter o oleo de fogo
start with/have halberd:Ter a alabarda
start with/have mace:Ter a maca de guerra
start with/have magic axe:Ter o machado magico
start with/have magic bow:Ter o arco magico
start with/have magic chain armor:Ter cota magica
start with/have magic plate armor:Ter armadura magica
start with/have magic sword:Ter a espada magica
start with/have magic wand:Ter a varinha magica
start with/have mystic robe:Ter o manto mistico
start with/have mystic sword:Ter a espada mistica
start with/have plate armor:Ter armadura de placas
start with/have sextant:Ter o sextante
start with/have sling:Ter a funda
start with/have staff:Ter o cajado
start with/have sword:Ter a espada
3-way special magic (button 2):Magia tripla (botao 2)
constant flooding|thing always active:
5 hits instead of 3:5 golpes em vez de 3
99 hits (training):99 golpes (treino)
40 dolls:40 bonecos
3 green rings:3 aneis verdes
20 home runs in|20 home runs in "home run contest":20 home runs
p2 always on last lap (5 lap race):
rapid fire speed:Tiro rapido
special weapon pickups that are different than your current special weapon don't decrease special weapon power|keep special weapon power after dying and special weapon pickups that are different than your current special weapon don't decrease special weapon power:Especial nao diminui
character slot 1 has 800 hp/hp is infinite:Personagem 1 - 800 HP
character slot 1 has maximum hp of 800:Personagem 1 - HP maximo
character slot 1 has 9,999 exp:Personagem 1 - 9999 EXP
character slot 1 has 99 mp/mp is infinite:Personagem 1 - 99 MP
character slot 1 has dex 50:Personagem 1 - DEX 50
character slot 1 has int 50:Personagem 1 - INT 50
character slot 1 has str 50:Personagem 1 - STR 50
character slot 2 has 800 hp/hp is infinite:Personagem 2 - 800 HP
character slot 2 has maximum hp of 800:Personagem 2 - HP maximo
character slot 2 has 9,999 exp:Personagem 2 - 9999 EXP
character slot 2 has 99 mp/mp is infinite:Personagem 2 - 99 MP
character slot 2 has dex 50:Personagem 2 - DEX 50
character slot 2 has int 50:Personagem 2 - INT 50
character slot 2 has str 50:Personagem 2 - STR 50
character slot 3 has 800 hp/hp is infinite:Personagem 3 - 800 HP
character slot 3 has maximum hp of 800:Personagem 3 - HP maximo
character slot 3 has 9,999 exp:Personagem 3 - 9999 EXP
character slot 3 has 99 mp/mp is infinite:Personagem 3 - 99 MP
character slot 3 has dex 50:Personagem 3 - DEX 50
character slot 3 has int 50:Personagem 3 - INT 50
character slot 3 has str 50:Personagem 3 - STR 50
character slot 4 has 800 hp/hp is infinite:Personagem 4 - 800 HP
character slot 4 has maximum hp of 800:Personagem 4 - HP maximo
character slot 4 has 9,999 exp:Personagem 4 - 9999 EXP
character slot 4 has 99 mp/mp is infinite:Personagem 4 - 99 MP
character slot 4 has dex 50:Personagem 4 - DEX 50
character slot 4 has int 50:Personagem 4 - INT 50
character slot 4 has str 50:Personagem 4 - STR 50
have all letters|letters a, b, c, d, e & f:Todas as letras
shield has infinite hits|take has infinite hits vs. boss|have shield with infinite hits:Escudo infinito
infinite health (goldmoon):Energia Goldmoon
infinite health (riverwind):Energia Riverwind
infinite life (ren)|infinite lives (ren):Vidas infinitas - Ren
infinite life (stimpy)|infinite lives (stimpy):Vidas infinitas - Stimpy
infinite lives (astro warrior):Vidas - Astro Warrior
infinite lives (pit pot):Vidas - Pit Pot
start a new game with $999999|start a new game with $990500|start a new game with 999,999 gold|start with $9999990|start a new game with 65,535 mst:Comecar com dinheiro
start with 999 time:Comecar com tempo 999
start with 10 lives:Comecar com 10 vidas
start with 9 lives:Comecar com 9 vidas
jump shoes:Tenis de pulo
power shoes:Tenis de poder
gain maximum firepower:Poder maximo
infinite magic (alis)|infinite mp (alis):MP infinito - Alis
infinite magic (noah):MP infinito - Noah
infinite magic (myau):MP infinito - Myau
invincibility (alis):HP infinito - Alis
invincibility (myau):HP infinito - Myau
invincibility (odin):HP infinito - Odin
invincibility (noah):HP infinito - Noah
always rev up to 6th gear:Sempre em 6a marcha
no driving:Sem dirigir
ladder:Ter a escada
all doors open:Portas abertas
strider height from ground modifier:
cpu has no nitros (dark blue car)|p2/cpu has no nitros (yellow car):Rival sem nitro
0 dead|kill count = 0:Zero mortos
""".strip().splitlines():
    en, pt = linha.rsplit(":", 1)
    for e in en.split("|"):
        F[e] = pt

FORA = re.compile(r"\?|modifier|replace|\bxx\b|\bfake\b|switch off|turn off|turn on|\(disable|^disable|\(enable|enable before|enable on|\bchange\b|use with|crash when|"
                  r"demo|sound|groovy|upside|head mode|see note|\(use |fatality|scorpion|sub-zero|reptile|test mode|into test|pause the game|pause during|pause enabler|"
                  r"campaign \d|city/day|^start on|^start at|^level \d|^final level|^score |^takes you|^have maximum .*(spins|loops|cuts|360|540|rolls|slides|corkscrews|"
                  r"off|bonus|plants|avoided|ollies|stalls|swoops)|kills |^last selectable|hidden comfort|copilot|name of last|on status screen|shot direction|firing dir|"
                  r"hard|p[34] |^p2 usually|1/2 health|no health p1|no health - player 1|p1 no nitros|evil |no penguin|earthquakes|floods|volcanoes|swamps|knights|smoke|darkness|"
                  r"always on (1st|same) lap|cpu.*never lose|kitana|johhny|does more damage|do more damage|exits appear|creates exit|position|title screen;")
DIGITO = re.compile(r"\s*[-(]?\s*\(?(?:seconds?'?|minutes?'?|hours?'?)?\s*[-(]?\s*(?:the\s+)?(?:(?:hundred-thousand|ten-thousand|hundred|thousand|ten|one|minute|hour|second|first|last|most|1st|2nd|3rd|two|micro-seconds?|"
                    r"ten thousands|hundreds/tens/ones)(?:'?s)?[\s&/]*)+(?:digits?|micro-seconds)?(?: - fourth from left)?\)?$|\s*[-(]\s*(?:on clock|minutes?|seconds?|hours?|micro-seconds?|seconds digits?|minutes digits?|hour digit|"
                    r"minutes' digit|seconds \(one's digit\))\)?$|\s*\(on clock\)$")


def jogador(d):
    j = ""
    for r, x in ((r"\s*[-(]?\s*both players\)?|\s*[-(]?\s*player 1 & 2|\s*p1&p2", ""), (r"\bp1/cpu\b", "=")):
        if x == "=":
            continue
        n = re.sub(r, "", d)
        if n != d:
            return n.strip(), ""
    for r, x in ((r"^p1 |^player 1 |\s*[-,(]?\s*\bplayer 1\)?$|\s*[-,(]?\s*\b(for )?p1( only)?\)?$|\s+-\s+1p (game|race|mode)$", " J1"),
                 (r"^p2 |^player 2 |\s*[-,(]?\s*\bplayer 2\)?$|\s*[-,(]?\s*\b(for )?p2\)?$", " J2")):
        n = re.sub(r, "", d)
        if n != d and not d.startswith(("player 2 never", "player 2 can't", "player 1 only", "player 1 has")):
            return n.strip(), x
    return d, j


def traduzir(d):
    """(nome, prioridade, junta?) ou None. Prioridade menor aparece primeiro."""
    d = html.unescape(d).lower().replace("&quot;", '"').replace("[", "(").replace("]", ")").replace("’", "'")
    d = re.sub(r"\s+", " ", d).strip(" .")
    d = re.sub(r"^(unlimited|infnite|infninite|inifnite|inf|almost infinite)\b", "infinite", d).replace(" inifnite ", " infinite ").replace(" inf ", " infinite ")
    d = re.sub(r"\s*\((alternate|alt\.?|at setup screen|setup screen|race|red car|in map design|l|137%|main character.*?|except .*?|player levels|p2 also.*?|ignore .*?|hats|events with.*?)\)", "", d)
    d = re.sub(r" (- |in )?(1p|2p) (game|race|mode)$", "", d)
    if d in F:
        n = F[d].lstrip('+')
        return (n, prio(n), F[d][0] == '+') if n else None
    if FORA.search(d):
        return None
    e, j = jogador(d)
    e = re.sub(r"^infinite infinite", "infinite", e)
    junta = False
    b = DIGITO.sub("", e)
    if b != e and b and re.match(r"infinite|freeze|low", b):
        e, junta = b.strip(" -("), True
    nome = None
    if e in F:
        nome = F[e]
    if e == "infinite" and junta:
        nome = "Tempo infinito"
    m = re.fullmatch(r"infinite (.*?)( spell)?", e)
    if not nome and m:
        x = m[1].strip(' "')
        x = re.sub(r" cheat$", "", x)
        if x in N:
            nome = f"{N[x][0]} infinit{N[x][1]}"
        elif m[2]:
            nome = f"Magia {x.title()}"
    m = re.fullmatch(r"(always have|have|start with/have|start with|keep) (.*?)( slot 1)?", e)
    if not nome and m and m[2].strip('" ') in T:
        t = T[m[2].strip('" ')]
        if not t:
            return None
        nome = t[1:] if t[0] == "@" else ("Comecar com " if m[1] == "start with" else "Ter ") + t
    if not nome:
        m = re.fullmatch(r"max(?:imum)? (attack|defense|hp|mp|level) (\w+?)(\(.*)?", e)
        if m and m[2] in ("alis", "myau", "noah", "odin", "alius", "odie"):
            nome = {"attack": "Ataque", "defense": "Defesa", "hp": "HP", "mp": "MP", "level": "Nivel"}[m[1]] + " maximo - " + m[2].title()
            nome = nome.replace("Defesa maximo", "Defesa maxima")
    if not nome:
        return "", 99, d
    return nome + j, prio(nome) + (6 if j == " J2" else 0), junta


ORDEM = (  # os mais procurados primeiro
         "Vidas infinit", "Invencivel", "Energia infinit", "Tempo infinit|Tempo parado", "Continues|Creditos", "HP infinito", "Mata com|Rival", "Municao|Misseis|Bombas|Especial|Armas|Tiros", "MP inf|Magia inf|Dinheiro",
         "Pulo alto|Pula no ar|Atravessa", "Tiro rapido|Poder|Mata o chefe|Sempre em primeiro|Todos|Todas", "Nitro|Combustivel|Chaves|Escudo|Turbos", "Escolher fase|Menu secreto", "")


def prio(n):
    return next(i for i, r in enumerate(ORDEM) if re.match(r, n)) if n else 99
