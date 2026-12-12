"""Tamagtrex Rework: Tamagotchi->T-Rex sprites, Black & Green theme, 9 new minigames, 20-chapter Story Mode (4h each), Steam/Xbox/1h PC gaming achievements, Raids, Attributes, and low-end PC optimization."""

import ctypes
import ctypes.wintypes as wt
import datetime
import dis
import math
import os
import random
import time
import tkinter as tk
import traceback

import tamagtrex_fx
import tamagtrex_games
import tamagtrex_rpg
import tamagtrex_rpg_zelda
import tamagtrex_rpg_undertale
import tamagtrex_rpg_tactics
import tamagtrex_story

# --- 1. Black & Green Theme Scale ---
THEME_BG = '#090d0a'
THEME_BG2 = '#111a13'
THEME_FG = '#e4f7e7'
THEME_DIM = '#7aa884'
THEME_ACCENT = '#4cff7a'
THEME_ACCENT2 = '#28c755'
THEME_BORDER = '#1d3322'
THEME_RED = '#ff5c5c'

# --- 2. Pixel-Art Silhouettes (22 cols wide, >=16 rows tall, bottom-aligned) ---
_EGG_CLOSED = [
    '......................',
    '........KKKKKK........',
    '......KKHHHHHHKK......',
    '.....KHHBBBBBBbHK.....',
    '....KHBBBBBBBBbbHK....',
    '....KBBKBBKKBBKBBK....',
    '...KBBKKBBKKBBKKBBK...',
    '...KB{EL}BBBB{ER}BK...',
    '...KB{EL2}KKBB{ER2}K..',
    '...KBBbKKBBBBKKbBBK...',
    '....KBBbbbbbbbbBBK....',
    '....KbbbGGGGGGbbbK....',
    '.....KbbGGGGGGbbK.....',
    '......KKbbbbbbKK......',
    '........KKKKKK........',
    '....{F0}......{F1}....',
]

_BABY_CLOSED = [
    '......................',
    '......KKKKKKKKKK......',
    '.....KHHHHHHHHHHK.....',
    '....KHBBBBBBBBBBHK....',
    '....KB{EL}BB{ER}BK....',
    '....KB{EL2}B{ER2}BK...',
    '....KBBBBBBBBBBBBK....',
    '....KBBBB{MT}BBBBK....',
    '...KKBBBBBBBBBBBBKK...',
    '..KBBbBBBGGGGGBBBbBK..',
    '..KBBbBBBGGGGGBBBbBK..',
    '...KKBBBBGGGGGBBBKK...',
    '.KKK.KBBBBBBBBBBK.....',
    'KbbK.KbbbbbbbbbbK.....',
    '.KK...KKKKKKKKKK......',
    '.....{F0}......{F1}...',
]

_RAPTOR_CLOSED = [
    '......................',
    '.........KKKKKKKK.....',
    '........KHHHHHHGGK....',
    '.......KHBBBBBBbBK....',
    '.......KB{EL}BBB{ER}K...',
    '.......KB{EL2}B{ER2}K..',
    '.......KBBBBBBBBBK....',
    '.......KBBBB{MT}BBK...',
    '......KBBBBBBBBKK.....',
    '..KK..KBBBGGGGGBK.....',
    '.KbK.KBBBBGGGGGBKK....',
    'KbbKKKBBBBGGGGGBbK....',
    'KbbbbbbBBBGGGGGBK.....',
    '.KKKKbbBBBBBBBBK......',
    '.....KbbbbbbbbK.......',
    '......KKKKKKKK........',
    '.....{F0}......{F1}...',
]

_TREX_BASE = [
    '........KKKKKKKKKK....',
    '.......KHHHHHHHHHHK...',
    '......KHBBBBBBBBBBHK..',
    '......KB{EL}BBBB{ER}K.',
    '......KB{EL2}BBB{ER2}K',
    '......KBBBBBBBBBBBBK..',
    '......KBBB{MT}BBBBBBK.',
    '......KBBB{MT2}KKKKKK.',
    '.....KBBBBBBBBKK......',
    '.KK..KBBBBGGGGGBK.....',
    'KbbK.KBBBBGGGGGBKK....',
    'KbbbKKBBBBGGGGGBbK....',
    '.KbbbbBBBBGGGGGBK.....',
    '..KKKbBBBBGGGGGBK.....',
    '....KbbBBBBBBBBK......',
    '.....KbbbbbbbbK.......',
    '......KKKKKKKK........',
    '.....{F0}......{F1}...',
]

_TREX_SPINED = [
    '........GGKKKKKKGG....',
    '.......KHHHHHHHHHHK...',
    '......KHBBBBBBBBBBHK..',
    '......KB{EL}BBBB{ER}K.',
    '......KB{EL2}BBB{ER2}K',
    '.....GKHBBBBBBBBBBHK..',
    '......KBBB{MT}BBBBBBK.',
    '.....GKBBB{MT2}KKKKKK.',
    '.....KBBBBBBBBKK......',
    '.KK.GKBBBBGGGGGBK.....',
    'KbbK.KBBBBGGGGGBKK....',
    'KbbbKKBBBBGGGGGBbK....',
    '.KbbbbBBBBGGGGGBK.....',
    '..KKKbBBBBGGGGGBK.....',
    '....KbbBBBBBBBBK......',
    '.....KbbbbbbbbK.......',
    '......KKKKKKKK........',
    '.....{F0}......{F1}...',
]

_EYE_PATCH = {
    'open': ('WWW', 'WPW', 'WWW'),
    'closed': ('BBB', 'KKK', 'BBB'),
    'happy': ('BBB', 'K.K', 'BBB'),
    'wide': ('WWW', 'WKW', 'WWW'),
    'angry': ('KBB', 'WPW', 'WWW'),
    'sad': ('BBK', 'WPW', 'WWW'),
    'dead': ('K.K', '.K.', 'K.K'),
    'dizzy': ('WKW', 'KPK', 'WKW'),
    'left': ('WWW', 'PWW', 'WWW'),
    'right': ('WWW', 'WWP', 'WWW'),
    'up': ('WPW', 'WWW', 'WWW'),
    'down': ('WWW', 'WWW', 'WPW'),
}

_CURRENT_STAGE = [0]


def tamagtrex_build_sprite(eyes='open', mouth='closed', feet=0, body='normal'):
    """Build a 22-col pixel-art sprite matching Tamagtrex's current evolution stage."""
    st_idx = _CURRENT_STAGE[0]
    if st_idx <= 0:
        tmpl = list(_EGG_CLOSED)
    elif st_idx == 1:
        tmpl = list(_BABY_CLOSED)
    elif st_idx == 2:
        tmpl = list(_RAPTOR_CLOSED)
    elif st_idx <= 5:
        tmpl = list(_TREX_BASE)
    else:
        tmpl = list(_TREX_SPINED)

    e = _EYE_PATCH.get(eyes, _EYE_PATCH['open'])
    el, el2 = e[0], e[1]
    er, er2 = e[0], e[1]
    if mouth == 'open':
        mt = 'TTTT' if st_idx >= 3 else 'RRRR'
        mt2 = 'RLLR' if st_idx >= 3 else 'LLLL'
    else:
        mt = 'KKKK' if st_idx >= 3 else 'bbbb'
        mt2 = 'BBBB'

    f0 = 'KKK' if feet == 0 else '.KK'
    f1 = '.KK' if feet == 0 else 'KKK'

    rows = []
    for line in tmpl:
        s = (
            line.replace('{EL}', el).replace('{EL2}', el2)
            .replace('{ER}', er).replace('{ER2}', er2)
            .replace('{MT}', mt).replace('{MT2}', mt2)
            .replace('{F0}', f0).replace('{F1}', f1)
        )
        if body == 'fat' and s.startswith('..') and s.endswith('..'):
            s = '.' + s[1:-1] + '.'
        rows.append(s.ljust(22, '.')[:22])
    return rows


# --- 3. Evolutions: Tamagotchi Egg -> Baby -> Raptor -> T-Rex -> Tamagtrex Supremo (Realistic T-Rex Colors) ---
TAMAG_STAGES = [
    (1, 'Huevo Tamagotchi', {'B': '#d6cbb8', 'b': '#a89a82', 'H': '#efe7da', 'G': '#7d6b52', 'g': '#594b38'}),
    (5, 'Cría Tamagotchi', {'B': '#9e7b56', 'b': '#6b5035', 'H': '#c29f78', 'G': '#e0cdb0', 'g': '#b59d7a'}),
    (10, 'Dino Juvenil', {'B': '#826444', 'b': '#57412b', 'H': '#a68562', 'G': '#d6c19e', 'g': '#9e8968'}),
    (16, 'T-Rex Cazador', {'B': '#6e5239', 'b': '#453221', 'H': '#947457', 'G': '#cbb692', 'g': '#8a7659'}),
    (24, 'T-Rex Alfa de Obsidiana', {'B': '#4f4236', 'b': '#2e261f', 'H': '#706050', 'G': '#b89f7d', 'g': '#78664e'}),
    (32, 'T-Rex Divino', {'B': '#a88456', 'b': '#755936', 'H': '#cfb082', 'G': '#edd7a8', 'g': '#b89a64'}),
    (45, 'T-Rex Celestial', {'B': '#5e5648', 'b': '#3b352c', 'H': '#877d6b', 'G': '#c9b796', 'g': '#8c7d63'}),
    (60, 'T-Rex Cósmico', {'B': '#423a32', 'b': '#26211c', 'H': '#665b50', 'G': '#b39a76', 'g': '#7a674d'}),
    (80, 'T-Rex Abisal', {'B': '#544638', 'b': '#332920', 'H': '#786755', 'G': '#a88c66', 'g': '#6e5a40'}),
    (100, 'T-Rex Primordial', {'B': '#734d34', 'b': '#4a2f1e', 'H': '#9c6e4e', 'G': '#d4b488', 'g': '#8f6c47'}),
    (130, 'Tamagtrex Supremo', {'B': '#614834', 'b': '#38281b', 'H': '#8f6f52', 'G': '#e2c590', 'g': '#9e7d4c'}),
]

TAMAG_SHINY = [
    {'B': '#efe6d5', 'b': '#bfb299', 'H': '#ffffff', 'G': '#c9a227', 'g': '#8c6e14'},
    {'B': '#c49b6c', 'b': '#8f6c43', 'H': '#e8c499', 'G': '#fff1cc', 'g': '#c7b085'},
    {'B': '#8c5338', 'b': '#5c3320', 'H': '#b57456', 'G': '#e8c9a7', 'g': '#b38d66'},
    {'B': '#3a3530', 'b': '#1c1917', 'H': '#5c554d', 'G': '#d4af37', 'g': '#9c7c19'},
    {'B': '#2b2420', 'b': '#14100e', 'H': '#4a3e38', 'G': '#e0b86c', 'g': '#a17c38'},
    {'B': '#ede8df', 'b': '#c2baa9', 'H': '#ffffff', 'G': '#e6c25a', 'g': '#b08e2c'},
    {'B': '#7d6958', 'b': '#4f4034', 'H': '#a8917d', 'G': '#f0d9b5', 'g': '#bfa278'},
    {'B': '#221f1d', 'b': '#0e0d0c', 'H': '#423c38', 'G': '#c79c52', 'g': '#8a662b'},
    {'B': '#52392c', 'b': '#2e1d15', 'H': '#785746', 'G': '#d9b584', 'g': '#9c7a4e'},
    {'B': '#d6cbb8', 'b': '#a69882', 'H': '#f5eee0', 'G': '#d4a038', 'g': '#946b1a'},
    {'B': '#1c1815', 'b': '#0a0807', 'H': '#3d342d', 'G': '#ffd56b', 'g': '#c79628'},
]

TAMAG_SPARKS = {
    3: '#d4a359', 4: '#e2c590', 5: '#fff1cc', 6: '#c9a875',
    7: '#ffbe55', 8: '#d99a4e', 9: '#f0c674', 10: '#ffe49e',
}

EVO_LOGRO_MAP = {
    1: 'evo_hierro', 2: 'evo_oro', 3: 'evo_leyenda', 4: 'evo_mitico', 5: 'evo_divino',
    6: 'evo_celestial', 7: 'evo_cosmico', 8: 'evo_abisal', 9: 'evo_primordial', 10: 'evo_eterno',
}

TAMAG_TITULOS = [
    'Huevo Curioso', 'Cría Pixelada', 'Cachorro de Bolsillo', 'Raptor Travieso',
    'Cazador Jurásico', 'T-Rex Emergente', 'Depredador del Escritorio',
    'Soberano del Cretácico', 'Titán Prehistórico', 'Deidad Jurásica', 'Tamagtrex Supremo',
]

# --- 4. MMO Attributes (10), T-Rex Arsenal (24), Talents, Raids, Jokes ---
ATRIBUTOS_DEF = {
    'fuerza': ('Fuerza', '💪', '+4 ATQ por nivel y +3 % de daño en Raids.', 500),
    'destreza': ('Destreza', '🏃', '+3 DEF por nivel, +1 Suerte cada 5 niveles y mejor esquiva.', 500),
    'inteligencia': ('Inteligencia', '🧠', '+6 % XP y +4 % monedas en mazmorras, raids, historia y juegos.', 550),
    'salud': ('Salud', '❤', '+20 HP en Raids y −4 % duración de heridas por nivel.', 450),
    'agilidad': ('Agilidad', '💨', '+2 ATQ, +2 DEF y −1 % de riesgo en expediciones por nivel.', 520),
    'vitalidad': ('Vitalidad', '🛡', '+15 HP en Raids, +3 DEF y −3 % desgaste de higiene y hambre.', 480),
    'suerte': ('Suerte', '🍀', '+1 Suerte cada 3 niveles y +2 % botín/cromo extra en aventuras.', 600),
    'sabiduria': ('Sabiduría', '📘', '+5 % XP en Historia y Minijuegos y +4 % materiales extra en Taller.', 540),
    'carisma': ('Carisma', '🎭', '+12 % audiencia y +2 % recompensas de ayudantes en Raids.', 460),
    'ferocidad': ('Ferocidad', '🔥', '+3 ATQ y +1,5 % probabilidad de golpe crítico doble por nivel.', 580),
}

TREX_ARSENAL = {
    'garra_raptor': ('Garra Curva de Raptor', 'arma', 2, 0, 'bronce', 110, {}, 'Afilada como obsidiana viva. Ideal para crías T-Rex.'),
    'hueso_femor': ('Maza de Fémur de Triceratops', 'arma', 4, 1, 'plata', 480, {}, 'Contundente reliquia ósea de las llanuras cretácicas.'),
    'colmillo_alfa': ('Daga Colmillo del T-Rex Alfa', 'arma', 6, 1, 'oro', 1350, {'suerte': 1}, 'Arrancada al rey de la manada del Valle Perdido.'),
    'mandibula_obs': ('Mandíbula Dentada de Obsidiana', 'arma', 10, 2, 'platino', 0, {'monedas': 0.08}, 'Forjada en vidrio volcánico. Parte corazas de un bocado.'),
    'alabarda_volcan': ('Alabarda Magmática del Cretácico', 'arma', 13, 3, 'leyenda', 0, {'aud': 0.25}, 'Arde con fuego tectónico y cautiva a la audiencia.'),
    'lanza_meteoro': ('Lanza Colosal del Meteoro', 'arma', 16, 2, 'leyenda', 0, {'suerte': 1, 'monedas': 0.12}, 'Tallada del núcleo estelar que sobrevivió a la extinción.'),
    'cuero_dino': ('Peto de Cuero de Hadrosaurio', 'armadura', 0, 2, 'bronce', 110, {}, 'Ligero, resistente a arañazos y cómodo para pasear.'),
    'caparazon_ankilo': ('Coraza Espinosa de Anquilosaurio', 'armadura', 1, 4, 'plata', 500, {}, 'Placas óseas articuladas que devuelven golpes.'),
    'placas_estego': ('Arnés de Placas de Estegosaurio', 'armadura', 1, 6, 'oro', 1400, {}, 'Crestas dorsales blindadas que intimidan a cualquier jefe.'),
    'escamas_ambar': ('Cota de Escamas de Ámbar Fósil', 'armadura', 2, 9, 'platino', 0, {'monedas': 0.08}, 'Escamas translúcidas endurecidas durante eones.'),
    'bastion_basalto': ('Armadura Basáltica del Apex', 'armadura', 3, 12, 'leyenda', 0, {'suerte': 1}, 'Roca volcánica del Mundo Perdido moldeada para un T-Rex.'),
    'egida_cretacica': ('Égida Primordial del T-Rex', 'armadura', 4, 14, 'leyenda', 0, {'aud': 0.30}, 'Armadura imperial de los titanes prehistóricos.'),
    'diente_fosil': ('Amuleto de Diente Fosilizado', 'amuleto', 1, 0, 'bronce', 240, {'suerte': 1}, 'Un diente prehistórico que atrae tesoros escondidos.'),
    'gota_ambar': ('Gota de Ámbar con Mosquito', 'amuleto', 0, 1, 'plata', 620, {'monedas': 0.15}, 'ADN jurásico puro. +15 % de monedas en Mazmorra.'),
    'corazon_geiser': ('Talismán Corazón de Géiser', 'amuleto', 2, 2, 'oro', 1500, {'aud': 0.35}, 'Late con vapor caliente y dispara el espectáculo.'),
    'reliquia_pangea': ('Reliquia Sagrada de Pangea', 'amuleto', 3, 3, 'platino', 0, {'suerte': 2}, 'Fragmento de cuando todos los continentes eran uno.'),
    'craneo_dorado': ('Colgante Cráneo Jurásico', 'amuleto', 4, 4, 'leyenda', 0, {'monedas': 0.25, 'suerte': 1}, 'El amuleto definitivo del rey depredador.'),
    'espuelas_teropodo': ('Espuelas de Terópodo', 'accesorio', 1, 1, 'bronce', 180, {}, 'Mejoran la zancada en cada asalto jurásico.'),
    'cinturon_hueso': ('Cinturón de Vértebras Fósiles', 'accesorio', 1, 2, 'plata', 520, {'monedas': 0.08}, 'Faja de huesos pulidos con bolsas de botín extra.'),
    'pluma_archeop': ('Pluma de Archaeopteryx Veloz', 'accesorio', 2, 3, 'plata', 680, {'suerte': 1}, 'Reflejos del primer dinosaurio alado.'),
    'anillo_crater': ('Anillo del Cráter de Chicxulub', 'accesorio', 3, 2, 'oro', 1300, {'suerte': 1}, 'Anillo de iridio forjado en el impacto primordial.'),
    'brazal_volcan': ('Brazales de Magma Endurecido', 'accesorio', 4, 4, 'platino', 0, {'aud': 0.35}, 'Brazales incandescentes que potencian las garras.'),
    'corona_extincion': ('Corona de Hueso del Rey Dino', 'accesorio', 5, 5, 'leyenda', 0, {'monedas': 0.20, 'suerte': 2}, 'Símbolo supremo del soberano de las eras.'),
    'talisman_barro': ('Amuleto del Estanque Limpio', 'accesorio', 2, 3, 'oro', 950, {'suerte': 1, 'monedas': 0.10}, 'Mantiene al T-Rex reluciente incluso entre barro y cenizas.'),
}

BOTIN_COMIDA = {
    'bronce': ('Galleta Fósil Crujiente', 'Huevo Duro de Compsognathus'),
    'plata': ('Manzana del Cretácico', 'Brocheta de Trilobites'),
    'oro': ('Costillar de Brontosaurio', 'Muslo de Raptor Asado'),
    'platino': ('Estofado Real de Ámbar', 'Banquete del Mundo Perdido'),
}

CHISTES_TREX = (
    '¿Por qué el T-Rex no puede aplaudir? ¡Porque lleva el reloj muy lejos del otro brazo!',
    '¿Qué hace un T-Rex cuando abre el Administrador de Tareas? ¡Se come el proceso que más RAM gasta!',
    '¿Cuál es el colmo de un T-Rex en un PC gamer? ¡No llegar a pulsar Alt+F4 con los bracitos!',
    '¿Qué le dice un huevo Tamagotchi a otro? ¡No te rajes que salimos en el siguiente nivel!',
    '¿Por qué el T-Rex nunca usa escoba? Porque barre con la cola... y tira el café igual.',
    '¿Cómo llama un T-Rex a una pizza familiar? ¡Aperitivo de media mañana!',
    '¿Por qué los dinosaurios no usan teclado mecánico? Porque con cada rugido pulsan 40 teclas.',
    '¿Qué come un T-Rex vegetariano? ¡Pues a los dinosaurios vegetarianos!',
    '¿Por qué el meteorito miró al T-Rex y frenó? ¡Porque ya había guardado partida en la nube!',
    '¿Qué hace un Velociraptor con un móvil? ¡Fotos en modo ráfaga mientras corre!',
    '¿Cuál es la bebida favorita de Tamagtrex? ¡Zumo de Windows 98 bien frío!',
    '¿Por qué el T-Rex sacó un 10 en Historia? ¡Porque la vivió en persona!',
    'Un T-Rex entra a una peluquería y dice: «Solo las puntas… de las garras, por favor».',
    '¿Qué le dijo el ratón del PC al T-Rex? «Por favor, no me muerdas el cable otra vez».',
    '¿Por qué el Estegosaurio nunca pierde en el Póker? ¡Porque siempre lleva placas en la manga!',
    '¿Qué hace un Triceratops leyendo tus notas? ¡Tomar apuntes por triplicado!',
    '¿Cómo se despide un T-Rex educado en Discord? «¡Nos vemos en el próximo eón!»',
    '¿Qué le dice la CPU al T-Rex en un PC antiguo? «Gracias por bajar a 110 milisegundos, jefe».',
    '¿Por qué el fósil no fue al baile? ¡Porque no tenía a nadie con quien hacer hueso!',
    '¿Cuál es el colmo de un T-Rex limpio? ¡Tomarse un baño de barro para quedar impecable!',
)

NUEVOS_TALENTOS = {
    'alquimia': ('Alquimia Jurásica', '+15 % de XP en expediciones, raids e historia por nivel.', 5, 1200),
    'chatarrero': ('Recolector Fósil', '+1 material extra garantizado en expediciones por nivel.', 5, 1500),
    'tesorero': ('Instinto Cazatesoros', '+15 % de monedas en expediciones, raids, historia y minijuegos.', 5, 1800),
    'critico': ('Mordisco T-Rex', '+6 % de probabilidad de botín doble crítico por nivel.', 5, 2200),
    'banquero': ('Reserva Prehistórica', '+1 % de interés semanal y +250.000 de tope bancario por nivel.', 5, 3000),
}

HELPER_NAMES = (
    'Kael', 'Lyra', 'Thorin', 'Nyx', 'Vex', 'Bruma', 'Zarek',
    'Sora', 'Garrick', 'Elara', 'Dante', 'Freya', 'Milo', 'Kora',
)

HELPER_TITLES = (
    'el Domadinos', 'la Tecnomante', 'el Rastreador', 'la Sombría',
    'el Paleontólogo', 'la Paladina', 'el Chatarrero', 'la Corsaria',
    'el Ingeniero', 'la Oráculo',
)

HELPER_SKILLS = {
    'golpe_sismico': ('Rugido Sísmico', '+25 % ATQ del grupo y +15 % victoria en combates de Raid', {'atk_mult': 0.25, 'win_bonus': 0.15}),
    'paso_fantasma': ('Paso Sigiloso', 'Esquiva trampas y −20 % de riesgo en salas', {'trampa_bonus': 0.30, 'riesgo_menos': 0.20}),
    'lluvia_oro': ('Lluvia de Monedas', '+40 % monedas obtenidas al volver de la Raid', {'monedas_mult': 0.40}),
    'alquimia_arcana': ('Fósil Sabio', '+45 % experiencia obtenida en la Raid', {'xp_mult': 0.45}),
    'ojo_chatarra': ('Ojo Fósil', '+5 tiradas extra de materiales del Taller al completar la Raid', {'mats_extra': 5}),
    'frenesi_critico': ('Frenesí Jurásico', '+25 % probabilidad de botín doble crítico en la Raid', {'crit_bonus': 0.25}),
    'escudo_runico': ('Escama Rúnica', '+30 % DEF del grupo y protege contra heridas', {'def_mult': 0.30, 'no_herida': True}),
    'buscatesoros': ('Buscatesoros', '+2 objetos extra de botín en el cofre final de Raid', {'obj_extra': 2}),
    'eco_cromo': ('Eco Coleccionista', '+25 % probabilidad de encontrar cromos extra', {'cromo_bonus': 0.25}),
    'grito_guerra': ('Grito Alfa', '+35 % audiencia y +15 % ATQ del grupo', {'aud_mult': 0.35, 'atk_mult': 0.15}),
}

RAID_TIERS = {
    'raid_1h': ('Raid Jurásica', 60, 6, (400, 850), 220, 6, 2, '#4cff7a', 'Raptor Mecánico'),
    'raid_2h': ('Asalto al Cráter', 120, 10, (1100, 2200), 600, 10, 4, '#80ff9e', 'Titán Triceratops'),
    'raid_4h': ('Jungla Primigenia', 240, 14, (2800, 5200), 1500, 16, 6, '#28c755', 'Hidra del Ámbar'),
    'raid_8h': ('Raid Apex del T-Rex', 480, 18, (7500, 14000), 4000, 26, 8, '#a3ff33', 'Emperador Meteoro'),
}

# --- 5. Achievements (209 new + 321 original = 530 total) ---
NUEVOS_LOGROS = [
    # 1. Evoluciones (5)
    ('evo_celestial', 'oro', 'T-Rex Celestial', 'Has alcanzado el nivel 45 y evolucionado a T-Rex Celestial.', 'Tus escamas marrones brillan bajo la luz jurásica.'),
    ('evo_cosmico', 'platino', 'T-Rex Cósmico', 'Has alcanzado el nivel 60 y evolucionado a T-Rex Cósmico.', 'Ruges más fuerte que una supernova.'),
    ('evo_abisal', 'platino', 'T-Rex Abisal', 'Has alcanzado el nivel 80 y evolucionado a T-Rex Abisal.', 'Dominas tanto tierra firme como las fosas profundas.'),
    ('evo_primordial', 'leyenda', 'T-Rex Primordial', 'Has alcanzado el nivel 100 y evolucionado a T-Rex Primordial.', 'El terror original del Cretácico ha vuelto.'),
    ('evo_eterno', 'leyenda', 'Tamagtrex Supremo', 'Has alcanzado el nivel 130 y la evolución definitiva.', 'De huevo Tamagotchi a rey absoluto del escritorio.'),
    # 2. Atributos MMO (30)
    ('exp_attr_1', 'bronce', 'Primer Entrenamiento', 'Has subido por primera vez un atributo en Mazmorra → Atrib.', 'Un pequeño paso para un dino, un gran rugido.'),
    ('exp_attr_10', 'plata', 'Cuerpo Jurásico', 'Has llevado cualquier atributo al nivel 10.', 'Músculo, garras y reflejos afilados.'),
    ('exp_attr_25', 'oro', 'Depredador Titánico', 'Has llevado cualquier atributo al nivel 25.', 'El suelo tiembla cuando caminas por la barra de tareas.'),
    ('exp_attr_all10', 'platino', 'Equilibrio Apex', 'Fuerza, Destreza, Inteligencia y Salud a nivel 10 o más.', 'Base clásica dominada al 100 %.'),
    ('exp_agi_1', 'bronce', 'Paso Ligero', 'Has subido Agilidad al nivel 1.', 'Menos tropiezos con las ventanas.'),
    ('exp_agi_10', 'plata', 'Reflejos de Raptor', 'Has subido Agilidad al nivel 10.', 'Esquivas hasta los anuncios emergentes.'),
    ('exp_agi_25', 'oro', 'Sombra Cretácica', 'Has subido Agilidad al nivel 25.', 'Velocidad pura de depredador.'),
    ('exp_vit_1', 'bronce', 'Escama Dura', 'Has subido Vitalidad al nivel 1.', 'Más aguante y menos suciedad.'),
    ('exp_vit_10', 'plata', 'Piel de Anquilosaurio', 'Has subido Vitalidad al nivel 10.', 'Resistes largas marchas sin cansancio.'),
    ('exp_vit_25', 'oro', 'Muralla Viva', 'Has subido Vitalidad al nivel 25.', 'Ni las trampas te despeinan.'),
    ('exp_sue_1', 'bronce', 'Trébol Fósil', 'Has subido Suerte al nivel 1.', 'Algo legendario viene en la próxima reliquia.'),
    ('exp_sue_10', 'plata', 'Ojo Dorado', 'Has subido Suerte al nivel 10.', 'Los cromos casi caen solos.'),
    ('exp_sue_25', 'oro', 'Bendición de Pangea', 'Has subido Suerte al nivel 25.', 'El azar trabaja para tu T-Rex.'),
    ('exp_sab_1', 'bronce', 'Estudiante Jurásico', 'Has subido Sabiduría al nivel 1.', 'Aprender nunca pasa de moda.'),
    ('exp_sab_10', 'plata', 'Erudito del Ámbar', 'Has subido Sabiduría al nivel 10.', 'Más XP en historia y juegos.'),
    ('exp_sab_25', 'oro', 'Oráculo del Cretácico', 'Has subido Sabiduría al nivel 25.', 'Conoces todos los secretos del Taller.'),
    ('exp_car_1', 'bronce', 'Sonrisa Dentada', 'Has subido Carisma al nivel 1.', 'El público empieza a aplaudir.'),
    ('exp_car_10', 'plata', 'Estrella del Stream', 'Has subido Carisma al nivel 10.', 'Los ayudantes pelean por ir contigo.'),
    ('exp_car_25', 'oro', 'Ídolo de Multitudes', 'Has subido Carisma al nivel 25.', 'Tu rugido llena estadios.'),
    ('exp_fer_1', 'bronce', 'Colmillo Afilado', 'Has subido Ferocidad al nivel 1.', 'Más mordida crítica en cada turno.'),
    ('exp_fer_10', 'plata', 'Furia del Tirano', 'Has subido Ferocidad al nivel 10.', 'Los golpes críticos llueven sin piedad.'),
    ('exp_fer_25', 'oro', 'Apex Desatado', 'Has subido Ferocidad al nivel 25.', 'Pura furia prehistórica.'),
    ('exp_attr_all5', 'plata', 'Versátil MMO', 'Los 10 atributos MMO al nivel 5 o más.', 'Ninguna estadística queda atrás.'),
    ('exp_attr_all10_mmo', 'leyenda', 'Dios del Build MMO', 'Los 10 atributos MMO al nivel 10 o más.', 'Hoja de personaje digna de raid mítica.'),
    ('exp_attr_sum_25', 'bronce', '25 Puntos MMO', 'Suma 25 niveles entre todos tus atributos.', 'Progreso constante.'),
    ('exp_attr_sum_50', 'plata', '50 Puntos MMO', 'Suma 50 niveles entre todos tus atributos.', 'Entrenamiento serio.'),
    ('exp_attr_sum_100', 'oro', '100 Puntos MMO', 'Suma 100 niveles entre todos tus atributos.', 'Veterano de las arenas.'),
    ('exp_attr_sum_150', 'platino', '150 Puntos MMO', 'Suma 150 niveles entre todos tus atributos.', 'Fuerza imparable.'),
    ('exp_attr_sum_250', 'leyenda', '250 Puntos MMO', 'Suma 250 niveles entre todos tus atributos.', 'Estadísticas de jefe final.'),
    ('exp_attr_sum_400', 'leyenda', '400 Puntos MMO', 'Suma 400 niveles entre todos tus atributos.', 'Has roto el medidor MMO.'),
    # 3. Higiene, Cuidado y Alimentación (28)
    ('exp_banos_1', 'bronce', 'Primer Chapuzón', 'Has bañado a Tamagtrex por primera vez.', 'Escamas limpias y relucientes.'),
    ('exp_banos_5', 'bronce', 'Amigo del Jabón', 'Has bañado a Tamagtrex 5 veces.', 'Huele a bosque húmedo.'),
    ('exp_banos_15', 'plata', 'Rutina de Spa', 'Has bañado a Tamagtrex 15 veces.', 'Incluso un T-Rex agradece la ducha.'),
    ('exp_banos_50', 'oro', 'Dino Impecable', 'Has bañado a Tamagtrex 50 veces.', 'Brilla más que el bronce.'),
    ('exp_banos_100', 'platino', 'Emperador del Balneario', 'Has bañado a Tamagtrex 100 veces.', 'Cero polvo en la barra de tareas.'),
    ('exp_cepillo_1', 'bronce', 'Cepillado Suave', 'Has cepillado las escamas de Tamagtrex.', 'Le encanta entre los cuernos.'),
    ('exp_cepillo_10', 'plata', 'Escamas Pulidas', 'Has cepillado las escamas 10 veces.', 'Sin un rasguño de polvo.'),
    ('exp_cepillo_30', 'oro', 'Pelaje de Revista', 'Has cepillado las escamas 30 veces.', 'Bueno, escamas de revista.'),
    ('exp_cepillo_75', 'platino', 'Maestro Estilista Dino', 'Has cepillado las escamas 75 veces.', 'Pura elegancia prehistórica.'),
    ('exp_barro_1', 'bronce', 'Baño de Barro', 'Has dado un baño de barro jurásico a Tamagtrex.', 'Técnica auténtica del Cretácico.'),
    ('exp_barro_10', 'plata', 'Terapia Prehistórica', 'Has dado 10 baños de barro jurásico.', 'Hidrata la piel y sube XP.'),
    ('exp_barro_25', 'oro', 'Rey del Pantano Termal', 'Has dado 25 baños de barro jurásico.', 'Piel curtida de campeón.'),
    ('exp_hig_100', 'bronce', 'Reluciente al 100 %', 'Has devuelto la higiene de Tamagtrex al 100 %.', 'Ni una mota de píxel sucio.'),
    ('exp_hig_sucio', 'plata', 'Rescate del Barro', 'Has limpiado a Tamagtrex cuando su higiene bajó del 20 %.', 'Justo antes de que oliera todo Windows.'),
    ('exp_hig_post_exp', 'bronce', 'Ducha Tras la Batalla', 'Has bañado a Tamagtrex con <70 % de higiene al volver de aventura.', 'Así se quita la ceniza de mazmorra.'),
    ('exp_hig_combo', 'plata', 'Sesión Completa de Spa', 'Has hecho baño, cepillado y baño de barro.', 'Tratamiento VIP completo.'),
    ('exp_hig_all_care', 'leyenda', 'Cuidador Supremo de Higiene', 'Has realizado 250 acciones de higiene totales.', 'Higiene impecable durante eras.'),
    ('exp_comidas_25', 'bronce', 'Buen Apetito', 'Has dado de comer a Tamagtrex 25 veces.', 'Masticar es su afición favorita.'),
    ('exp_comidas_75', 'plata', 'Chef Prehistórico', 'Has dado de comer a Tamagtrex 75 veces.', 'Tu botín siempre acaba en su estómago.'),
    ('exp_comidas_150', 'oro', 'Banquete Sin Fin', 'Has dado de comer a Tamagtrex 150 veces.', 'Barriga llena, dino feliz.'),
    ('exp_comidas_300', 'platino', 'Gastrónomo del Cretácico', 'Has dado de comer a Tamagtrex 300 veces.', 'Estómago sin fondo.'),
    ('exp_comidas_fast30', 'plata', 'Caza Directa a la Mesa', 'Has alimentado al dino con comida traída de la mazmorra de 30 min.', 'Del abismo directo al plato.'),
    ('exp_comida_banquete_5', 'plata', 'Gourmet Jurásico', 'Has comprado 5 Banquetes del Cretácico en Tienda.', 'Solo lo mejor para el rey.'),
    ('exp_comida_nocturna', 'bronce', 'Picoteo de Medianoche', 'Has dado de comer a Tamagtrex entre las 00:00 y las 05:59.', '¿Quién puede resistirse a un snack nocturno?'),
    ('exp_caca_50', 'plata', 'Escoba Rápida', 'Has limpiado 50 caquitas pixeladas.', 'Tu barra de tareas lo agradece.'),
    ('exp_caca_100', 'oro', 'Higiene Total', 'Has limpiado 100 caquitas pixeladas.', 'Profesional de limpieza prehistórica.'),
    ('exp_caca_rapida', 'bronce', 'Todo Limpio de Golpe', 'Has usado Limpiar todo en un clic.', 'Eficiencia ante todo.'),
    ('exp_curar_5', 'plata', 'Veterinario de Dinos', 'Has curado a Tamagtrex 5 veces con medicina.', 'Cuidados médicos de urgencia.'),
    # 4. Interacciones, Chistes y Escritorio (36)
    ('exp_clic_dino_25', 'bronce', 'Primeras Caricias', 'Has acariciado o clicado a Tamagtrex 25 veces.', 'Ronronea como un motor V8.'),
    ('exp_clic_dino_100', 'plata', 'Mimos Jurásicos', 'Has clicado a Tamagtrex 100 veces.', 'No se cansa de saludarte.'),
    ('exp_clic_dino_500', 'oro', 'El Consentido', 'Has clicado a Tamagtrex 500 veces.', 'Ya casi es tu ratón favorito.'),
    ('exp_clic_dino_1000', 'platino', 'Mil Caricias', 'Has clicado a Tamagtrex 1.000 veces.', 'Confianza inquebrantable.'),
    ('exp_clic_dino_2500', 'leyenda', 'Vínculo Eterno', 'Has clicado a Tamagtrex 2.500 veces.', 'Sois inseparables en el escritorio.'),
    ('exp_drag_10', 'bronce', 'Paseo Aéreo', 'Has arrastrado a Tamagtrex 10 veces.', 'Cuidado, le da vértigo... a veces.'),
    ('exp_drag_50', 'plata', 'Taxista de Dinos', 'Has arrastrado a Tamagtrex 50 veces.', 'Ya pide ventanilla.'),
    ('exp_drag_150', 'oro', 'Vuelo Prehistórico', 'Has arrastrado a Tamagtrex 150 veces.', 'Conoce cada píxel del monitor.'),
    ('exp_chiste_1', 'bronce', 'Humor Jurásico', 'Has escuchado el primer chiste de Tamagtrex tras la mazmorra de 30 min.', 'Jajaja... o rugido parecido.'),
    ('exp_chiste_5', 'plata', 'Club de la Comedia Dino', 'Has escuchado 5 chistes tras la mazmorra rápida.', 'Tiene repertorio para rato.'),
    ('exp_chiste_15', 'oro', 'Monologuista del Cretácico', 'Has escuchado 15 chistes tras la mazmorra rápida.', 'Hasta los goblins se ríen.'),
    ('exp_chiste_30', 'platino', 'Rey del Chiste Fósil', 'Has escuchado 30 chistes de Tamagtrex.', 'Debería abrir un canal de humor.'),
    ('exp_cursor_3', 'bronce', 'Mordisco al Ratón', 'Tamagtrex te ha mordido el cursor 3 veces.', '¡Devuélvemelo con todos los píxeles!'),
    ('exp_cursor_15', 'plata', 'Ratoncito Favorito', 'Tamagtrex te ha mordido el cursor 15 veces.', 'Cree que el puntero es su juguete.'),
    ('exp_baila_1', 'bronce', 'Ritmo Jurásico', 'Has bailado con el modo travieso o rutina.', 'Pasitos cortos con mucha actitud.'),
    ('exp_baila_10', 'plata', 'Alma de Fiesta', 'Has activado travesuras de prueba o eventos 10 veces.', 'El escritorio es su pista de baile.'),
    ('exp_dormir_check', 'bronce', 'Buen Descanso', 'Has interactuado con Tamagtrex mientras descansaba o paseaba.', 'Hasta un T-Rex sueña con huesos.'),
    ('exp_esconder_5', 'bronce', 'El Juego del Escondite', 'Has ocultado y sacado a Tamagtrex 5 veces.', '¡Cucú desde la bandeja!'),
    ('exp_pasear_toggle', 'bronce', 'Patas Inquietas', 'Has cambiado el modo Pasear/Quieto desde el menú.', 'A veces toca patrullar la barra.'),
    ('exp_alias_cambio', 'bronce', 'Bautizo Oficial', 'Has cambiado tu Nombre de cazador en Ajustes.', 'Así figurarás en las crónicas.'),
    ('exp_tamano_cambio', 'bronce', 'Ajuste de Escala', 'Has cambiado el Tamaño de T-Rex en Ajustes.', 'Grande o mini, sigue mandando.'),
    ('exp_charla_max', 'bronce', 'Cotorra Prehistórica', 'Has puesto el nivel de charla en el máximo o interactuado en Ajustes.', 'No va a parar de comentar cosas.'),
    ('exp_travieso_1', 'bronce', 'Primera Travesura', 'Has probado una travesura en Ajustes o capturado una.', '¿Un pósit en medio de la pantalla?'),
    ('exp_travieso_10', 'plata', 'Maestro del Caos', 'Has interactuado con 10 travesuras o pruebas.', 'Pura picardía jurásica.'),
    ('exp_nota_10', 'plata', 'Archivo Secreto', 'Has guardado 10 notas en la app.', 'Mejor memoria que un bloque de notas.'),
    ('exp_nota_25', 'oro', 'Escriba de Pangea', 'Has guardado 25 notas en total.', 'Ni una idea perdida.'),
    ('exp_pesca_10', 'plata', 'Pescador de Píxeles', 'Has jugado o completado 10 sesiones de pesca.', '¿Hoy pica algún pez fósil?'),
    ('exp_pesca_50', 'oro', 'Capitán del Estanque', 'Has pescado o capturado peces 50 veces.', 'Señor de la caña jurásica.'),
    ('exp_madrugada_visit', 'plata', 'Turno de Madrugada', 'Has jugado con Tamagtrex entre las 02:00 y las 05:59.', 'Los dos deberíais dormir.'),
    ('exp_manana_visit', 'bronce', 'Buenos Días, T-Rex', 'Has cuidado a Tamagtrex por la mañana (06:00-11:59).', 'Un café y a explorar mazmorras.'),
    ('exp_tarde_visit', 'bronce', 'Sesión de Tarde', 'Has jugado con Tamagtrex por la tarde (12:00-19:59).', 'Tarde productiva... más o menos.'),
    ('exp_noche_visit', 'bronce', 'Guardia Nocturna', 'Has acompañado a Tamagtrex por la noche (20:00-23:59).', 'Las pantallas brillan en la oscuridad.'),
    ('exp_medianoche_visit', 'plata', 'Las Doce en Punto', 'Has estado activo cerca de medianoche.', 'Cambio de día jurásico.'),
    ('exp_cumple_dino', 'bronce', 'Caminante del Escritorio', 'Has alcanzado 500 metros de ratón o paseos.', 'Kilómetros digitales recorridos.'),
    ('exp_shiny_hunt', 'oro', 'Variocolor del Cretácico', 'Has visto o entrenado a un dino con aura brillante o nivel 30+.', 'Color único entre millones.'),
    ('exp_equip_cambio_10', 'plata', 'Probador de Armería', 'Has cambiado o equipado equipo de combate 10 veces.', 'Buscando siempre el mejor combo.'),
    # 5. Steam, Xbox, Apps PC y Horas de Juego (24)
    ('exp_steam', 'plata', '¡Biblioteca de Steam!', 'Has abierto Steam mientras Tamagtrex te acompañaba.', 'Mirando tus juegos pendientes.'),
    ('exp_xbox', 'plata', 'Territorio Xbox', 'Has abierto Xbox o Xbox Game Bar en Windows.', 'El dino también quiere probar el Game Pass.'),
    ('exp_pc_5m', 'bronce', 'Primera Partidita', 'Has jugado a juegos del PC durante 5 minutos.', 'Esto acaba de empezar.'),
    ('exp_pc_15m', 'bronce', 'Calentando Motores', 'Has jugado a juegos de PC durante 15 minutos.', 'Solo una ronda más, dijo el T-Rex.'),
    ('exp_pc_30m', 'plata', 'Media Hora Gamer', 'Has jugado a juegos de PC durante 30 minutos.', 'El ritmo sube.'),
    ('exp_pc_1h', 'oro', 'Maratón Gamer: 1 Hora', 'Has jugado a juegos del PC durante 1 hora acumulada.', 'Sesenta minutos supervisados por un T-Rex.'),
    ('exp_pc_2h', 'oro', 'Vicio de 2 Horas', 'Has acumulado 2 horas jugando a juegos en el PC.', 'Ni un parpadeo.'),
    ('exp_pc_3h', 'platino', 'Adicto Certificado', 'Has jugado a juegos del PC durante 3 horas acumuladas.', 'Tamagtrex ha traído palomitas.'),
    ('exp_pc_5h', 'platino', 'Cinco Horas de Gloria', 'Has acumulado 5 horas jugando en el PC.', 'Leyenda del sofá y teclado.'),
    ('exp_pc_10h', 'leyenda', 'Decatlón Gamer', 'Has acumulado 10 horas jugando en el PC.', 'Resistencia sobrehumana.'),
    ('exp_pc_25h', 'leyenda', 'Trono del Gamer', 'Has acumulado 25 horas jugando en el PC.', 'El T-Rex ya se sabe todos tus combos.'),
    ('exp_app_discord', 'bronce', 'Chat con la Manada', 'Has abierto Discord con Tamagtrex activo.', '¿Ya les has enseñado tu tarjeta de cazador?'),
    ('exp_app_spotify', 'bronce', 'Banda Sonora Jurásica', 'Has abierto Spotify o un reproductor mientras jugabas.', 'El T-Rex mueve la cabeza al ritmo.'),
    ('exp_app_vscode', 'plata', 'Dino Programador', 'Has abierto un editor de código (VS Code/Visual Studio).', 'Cazando bugs con garras.'),
    ('exp_app_epic', 'plata', 'Otra Tienda Más', 'Has abierto Epic Games Launcher o Battle.net / Riot.', 'Cuantos más launchers, mejor.'),
    ('exp_app_obs', 'plata', '¡En Directo!', 'Has abierto OBS Studio o software de streaming.', 'La audiencia de mazmorra sube.'),
    ('exp_app_browser', 'bronce', 'Navegante de Pangea', 'Has navegado por Chrome, Edge o Firefox con Tamagtrex.', 'Cerrando 40 pestañas por minuto.'),
    ('exp_app_notepad', 'bronce', 'Apuntes Rápidos', 'Has abierto el Bloc de notas.', '¿Seguro que no prefieres guardar la nota aquí?'),
    ('exp_app_paint', 'bronce', 'Artista del Píxel', 'Has abierto Paint o un editor de imagen.', 'Hazle un retrato realista al T-Rex.'),
    ('exp_app_explorer', 'bronce', 'Explorador de Carpetas', 'Has abierto el Explorador de Windows.', 'Rebuscando entre Descargas.'),
    ('exp_app_terminal', 'plata', 'Consola de Mando', 'Has abierto PowerShell, CMD o Windows Terminal.', 'Hackeando el Cretácico.'),
    ('exp_steam_xbox_combo', 'oro', 'Doble Plataforma', 'Has desbloqueado tanto el logro de Steam como el de Xbox.', 'Dominas PC y Game Pass por igual.'),
    ('exp_pc_noche', 'plata', 'Partida Nocturna de PC', 'Has jugado a un juego del PC de noche/madrugada.', 'Solo una misión más antes de dormir.'),
    ('exp_pc_finde', 'plata', 'Fin de Semana Gamer', 'Has jugado a un juego del PC en sábado o domingo.', 'Sagrado descanso jurásico.'),
    # 6. Modo Historia (20 cap + Jefe Final) & Expansión 30 cap (16)
    ('exp_hist_1', 'bronce', 'El Primer Latido', 'Has completado el Capítulo 1 del Modo Historia (4 horas).', 'La gran aventura acaba de empezar.'),
    ('exp_hist_3', 'bronce', 'Cruzando el Cortafuegos', 'Has completado 3 capítulos del Modo Historia.', 'Camino firme.'),
    ('exp_hist_5', 'plata', 'La Grieta del Ámbar', 'Has completado el Capítulo 5 del Modo Historia.', 'La sangre jurásica despierta.'),
    ('exp_hist_10', 'oro', 'El Trono de Obsidiana', 'Has completado el Capítulo 10 (mitad de la Historia principal).', 'Diez capítulos de 4 horas superados.'),
    ('exp_hist_15', 'platino', 'Camino al Meteoro', 'Has completado el Capítulo 15 del Modo Historia.', 'Se acerca el enfrentamiento final.'),
    ('exp_hist_20', 'leyenda', 'Fin de la Extinción', 'Has completado los 20 capítulos del Modo Historia.', 'El primer gran arco completado.'),
    ('exp_hist_jefe_final', 'leyenda', 'Matador del Señor de la Extinción', 'Has derrotado al Jefe Final de la Historia y abierto la Expansión.', 'La Grieta del Mundo Perdido ya es tuya.'),
    ('exp_hist_21', 'plata', 'Bienvenido al Mundo Perdido', 'Has completado el primer capítulo de la Expansión (Cap. 21).', 'Comienza una nueva leyenda de 30 capítulos.'),
    ('exp_hist_25', 'oro', 'Profundidades Luminosas', 'Has completado el Capítulo 25 en la Expansión.', 'Cada viaje de 4 horas fortalece al rey.'),
    ('exp_hist_30', 'platino', 'Vencedor del Velo Fósil', 'Has derrotado al Subjefe en el Capítulo 30.', 'Primera gran barrera rota.'),
    ('exp_hist_35', 'platino', 'Forja de Obsidiana', 'Has completado el Capítulo 35 de la Expansión.', 'Más allá de la mitad del Mundo Perdido.'),
    ('exp_hist_40', 'leyenda', 'Cazador del Coloso de Magma', 'Has abatido al Coloso de Magma en el Capítulo 40.', 'Diez capítulos más hacia la cumbre.'),
    ('exp_hist_45', 'leyenda', 'Horizonte Roto', 'Has completado el Capítulo 45 de la Expansión.', 'Ya se vislumbra el Trono Perdido.'),
    ('exp_hist_50', 'leyenda', 'Emperador del Mundo Perdido', 'Has completado los 50 capítulos totales (Historia + Expansión).', 'Victoria absoluta sobre todas las eras.'),
    ('exp_hist_total_10h', 'oro', 'Cronista Incansable', 'Has completado al menos 5 capítulos (20 horas narrativas).', 'Una epopeya digna de escribir.'),
    ('exp_hist_atajo', 'bronce', 'Viaje Acelerado', 'Has completado un capítulo usando un Pergamino de atajo.', 'Sin perder detalle de la trama.'),
    # 7. Mazmorra 30m, Equipo T-Rex, Talentos y Raids (32)
    ('exp_rapida_1', 'bronce', 'Relámpago Jurásico', 'Has completado una Mazmorra Rápida de 30 minutos.', 'Y además trajo cena y chiste.'),
    ('exp_rapida_5', 'plata', 'Corredor Express', 'Has completado 5 Mazmorras Rápidas de 30 minutos.', 'Entra, saquea, come y ríe.'),
    ('exp_rapida_15', 'oro', 'Maestro del Sprint Fósil', 'Has completado 15 Mazmorras Rápidas de 30 minutos.', 'Nadie vuelve tan rápido con las manos llenas.'),
    ('exp_rapida_30', 'platino', 'Leyenda de los 30 Minutos', 'Has completado 30 Mazmorras Rápidas de 30 minutos.', 'Treinta minutos bastan para hacer fortuna.'),
    ('exp_rapida_premio', 'leyenda', '¡Premio Relámpago Imposible!', 'Has conseguido el rarísimo Gran Premio de la Mazmorra de 30 min.', 'La probabilidad estaba en contra... y ganaste.'),
    ('exp_raid_1', 'bronce', 'Primera Raid', 'Has completado tu primera Raid con ayudante aleatorio.', 'Cazar en manada da más botín.'),
    ('exp_raid_5', 'plata', 'Líder de Manada', 'Has completado 5 Raids.', 'Todos quieren ir contigo.'),
    ('exp_raid_15', 'oro', 'Leyenda del Cretácico', 'Has completado 15 Raids.', 'Famoso en todo el escritorio.'),
    ('exp_raid_25', 'platino', 'Mariscal Jurásico', 'Has completado 25 Raids.', 'Estratega nato de asaltos.'),
    ('exp_raid_50', 'leyenda', 'Conquistador Inmortal', 'Has completado 50 Raids.', 'Cincuenta escuadrones guiados a la victoria.'),
    ('exp_raid_8h', 'leyenda', 'Conquistador del Meteoro', 'Has completado una Raid Apex de 8 horas.', 'Ni los meteoritos frenan tu asalto.'),
    ('exp_reroll', 'bronce', 'Nuevo Compañero', 'Has buscado otro ayudante aleatorio antes de salir de Raid.', 'Cada aventura merece un aliado distinto.'),
    ('exp_raid_reroll_10', 'plata', 'Cazatalentos', 'Has cambiado de ayudante de Raid 10 veces.', 'Eligiendo al mejor equipo posible.'),
    ('exp_abismo_8h', 'platino', 'Saqueador del Abismo', 'Has completado la expedición especial de 8 horas Abismo Jurásico.', 'Cargado de fósiles y monedas.'),
    ('exp_abismo_3', 'oro', 'Explorador Profundo', 'Has completado 3 expediciones de 8 horas.', 'Sin miedo a las profundidades.'),
    ('exp_abismo_10', 'leyenda', 'Señor del Abismo', 'Has completado 10 expediciones de 8 horas.', 'El subsuelo es tu patio trasero.'),
    ('exp_arsenal_10', 'plata', 'Coleccionista Armado', 'Has reunido 10 piezas distintas en tu arsenal.', 'Tu armería jurásica crece.'),
    ('exp_arsenal_20', 'oro', 'Arsenal Cretácico', 'Has reunido 20 piezas distintas en tu arsenal.', 'Casi un museo entero de guerra.'),
    ('exp_arsenal_30', 'leyenda', 'Gran Armería T-Rex', 'Has reunido 30 piezas distintas en tu arsenal.', 'Armado hasta el último diente.'),
    ('exp_equip_accesorio', 'bronce', 'Toque de Estilo', 'Has equipado un Accesorio T-Rex en la nueva ranura.', 'Todo gran depredador cuida los detalles.'),
    ('exp_equip_arma_trex', 'bronce', 'Garras Listas', 'Has equipado un arma del arsenal T-Rex.', 'Listo para morder más fuerte.'),
    ('exp_equip_armadura_trex', 'bronce', 'Escamas Blindadas', 'Has equipado una armadura del arsenal T-Rex.', 'Defensa jurásica sólida.'),
    ('exp_equip_amuleto_trex', 'bronce', 'Poder Ancestral', 'Has equipado un amuleto del arsenal T-Rex.', 'Magia antigua en tu cuello.'),
    ('exp_arsenal_full_trex', 'oro', 'Guerrero Jurásico Completo', 'Llevas equipadas las 4 ranuras (Arma, Armadura, Amuleto y Accesorio).', 'Listo para cualquier jefe o raid.'),
    ('exp_arsenal_leyenda_4', 'leyenda', 'Aura Legendaria Completa', 'Llevas 4 objetos legendarios equipados a la vez.', 'Puro brillo dorado y verde neón.'),
    ('exp_forja_trex_5', 'oro', 'Herrero de Obras Maestras', 'Has forjado equipo Obra Maestra varias veces.', 'Calidad artesanal jurásica.'),
    ('exp_talento_nuevo', 'plata', 'Maestría Prehistórica', 'Has llevado al nivel máximo (5) uno de los talentos nuevos.', 'El Sistema aprueba tu evolución.'),
    ('exp_talentos_todos', 'leyenda', 'Sabiduría Suprema', 'Has maximizado todos los talentos nuevos.', 'No queda mejora por dominar.'),
    ('exp_talentos_any_10', 'oro', 'Erudito de Talentos', 'Suma al menos 20 niveles entre todos tus talentos.', 'Una mente brillante en cuerpo de T-Rex.'),
    ('exp_talento_banquero_5', 'oro', 'Banca Jurásica Máxima', 'Has llevado Reserva Prehistórica al nivel 5.', 'Tope de intereses disparado.'),
    ('exp_atajo_5', 'plata', 'Atajo Temporal', 'Has usado o completado aventuras aceleradas 5 veces.', 'Siempre en el momento justo.'),
    ('exp_audiencia_50k', 'platino', 'Fenómeno Mundial', 'Has alcanzado 50.000 de audiencia acumulada.', 'Todos miran las aventuras de tu T-Rex.'),
    # 8. Minijuegos incl. Póker (28)
    ('exp_ter_1', 'bronce', 'Tres en Línea', 'Has ganado tu primera partida de Tres en raya.', 'Tres cruces bien puestas.'),
    ('exp_ter_5', 'plata', 'Estratega de Tablero', 'Has ganado 5 partidas de Tres en raya.', 'Dominas la apertura del dino.'),
    ('exp_ter_15', 'oro', 'Invicto del Gato', 'Has ganado 15 partidas de Tres en raya.', 'Tamagtrex sospecha de ti.'),
    ('exp_ter_30', 'platino', 'Gran Maestro 3×3', 'Has ganado 30 partidas de Tres en raya.', 'Nadie te gana un duelo rápido.'),
    ('exp_ppt_1', 'bronce', 'Garras, Papel o Tijera', 'Has ganado una serie en Piedra, Papel o Tijera.', 'Contra un T-Rex, tijera siempre sufre.'),
    ('exp_ppt_10', 'oro', 'Lectura Psíquica', 'Has ganado 10 series en Piedra, Papel o Tijera.', 'Adivinas hasta sus rugidos.'),
    ('exp_2048_1', 'oro', 'Fusión 2048', 'Has superado 1.000 puntos en 2048 Jurásico.', 'Matemáticas prehistóricas en verde neón.'),
    ('exp_2048_2', 'platino', 'Fusión Titanio 2500', 'Has superado 2.500 puntos en 2048 Jurásico.', 'Dedos rápidos y cabeza fría.'),
    ('exp_minas_1', 'plata', 'Desactivador Fósil', 'Has despejado un tablero de Buscaminas Fósil.', 'Ni un huevo trampa explotó.'),
    ('exp_minas_5', 'oro', 'Experto en Fósiles', 'Has despejado 5 tableros de Buscaminas Fósil.', 'Campo minado bajo control.'),
    ('exp_adivina_1', 'bronce', 'Mentalista del PC', 'Has acertado un número en Adivina el Número.', 'Pura intuición jurásica.'),
    ('exp_adivina_10', 'oro', 'Adivino Supremo', 'Has acertado 10 veces en Adivina el Número.', '¿Seguro que no hiciste trampas?'),
    ('exp_reflejos_1', 'plata', 'Puntería de Raptor', 'Has cazado al menos 7 meteoritos en Caza-Meteoros.', 'Más rápido que un parpadeo.'),
    ('exp_reflejos_10', 'oro', 'Escudo Planetario', 'Has cazado los 10 meteoritos en Caza-Meteoros.', 'Cero impactos en la tierra.'),
    ('exp_memoria_1', 'plata', 'Memoria Elefantiásica', 'Has completado un tablero de Memoria Jurásica.', 'Nunca olvida dónde escondió un hueso.'),
    ('exp_memoria_5', 'oro', 'Cerebro Cretácico', 'Has completado 5 tableros de Memoria Jurásica.', 'Memoria fotográfica de píxeles.'),
    ('exp_snake_1', 'oro', 'Serpiente del Cretácico', 'Has alcanzado 100 puntos en Snake Rex.', '¡Cuidado con morderte la cola!'),
    ('exp_snake_250', 'platino', 'Titán Serpiente', 'Has alcanzado 250 puntos en Snake Rex.', 'Control total del tablero.'),
    ('exp_bj_1', 'plata', 'Veintiuno Negro', 'Has ganado una mano en Blackjack 21.', 'La banca dino siempre paga.'),
    ('exp_bj_5', 'oro', 'Crupier Aplastado', 'Has ganado 5 manos en Blackjack 21.', 'Sabes cuándo pedir carta.'),
    ('exp_bj_20', 'platino', 'Rey de Las Vegas Jurásicas', 'Has ganado 20 manos en Blackjack 21.', 'Fichas por las nubes.'),
    ('exp_poker_1', 'bronce', 'Primera Mano de Póker', 'Has ganado tu primera mano en Póker Jurásico.', 'Cara de póker con escamas.'),
    ('exp_poker_5', 'plata', 'Tahúr del Cretácico', 'Has ganado 5 manos en Póker Jurásico.', 'Faroleas mejor que un Velociraptor.'),
    ('exp_poker_15', 'oro', 'As de la Mesa Verde', 'Has ganado 15 manos en Póker Jurásico.', 'Tamagtrex no sabe leer tus cartas.'),
    ('exp_poker_full', 'platino', '¡Full House Jurásico!', 'Has conseguido un Full House o mejor en Póker Jurásico.', 'Jugada de campeonato.'),
    ('exp_poker_poker', 'leyenda', '¡PÓKER REAL!', 'Has conseguido Póker o Escalera de Color en Póker Jurásico.', 'Historia viva de las cartas.'),
    ('exp_minigames_all10', 'leyenda', 'Campeón de los 10 Juegos', 'Has logrado récord o victoria en los 10 minijuegos nuevos.', 'Versatilidad absoluta en cada recreativa.'),
    ('exp_minigames_total_50', 'platino', 'Rey del Salón Arcade', 'Acumula 50 victorias/partidas ganadas entre los nuevos juegos.', 'Tu sala arcade favorita.'),
    # 9. Economía, Cromos & Metas (10)
    ('exp_eco_10k', 'bronce', 'Bolsillos Llenos', 'Has gastado o ahorrado 10.000 monedas en tu partida.', 'La economía despega.'),
    ('exp_eco_50k', 'plata', 'Magnate Prehistórico', 'Has manejado 50.000 monedas.', 'Números muy respetables.'),
    ('exp_eco_250k', 'oro', 'Tesoro de Dragón', 'Has manejado 250.000 monedas.', 'Un T-Rex con bóveda propia.'),
    ('exp_eco_1m', 'leyenda', 'Millonario del Cretácico', 'Has alcanzado 1.000.000 de monedas.', 'Fortuna infinita bien equilibrada.'),
    ('exp_banco_100k', 'oro', 'Banquero Paciente', 'Has depositado al menos 100.000 monedas en el banco.', 'Viviendo de los intereses.'),
    ('exp_cromos_15', 'bronce', 'Primer Álbum', 'Has reunido 15 cromos distintos en el Álbum.', 'Cromos bien cuidados.'),
    ('exp_cromos_30', 'oro', 'Coleccionista Experto', 'Has reunido 30 cromos distintos en el Álbum.', 'Quedan muy pocos por salir.'),
    ('exp_cromos_42', 'leyenda', 'Álbum de Pangea Completo', 'Has completado los 42 cromos del Álbum.', 'Colección legendaria terminada.'),
    ('exp_logros_400', 'platino', 'Cazador de 400 Logros', 'Has desbloqueado 400 logros en Tamagtrex.', 'El catálogo empieza a temblar.'),
    ('exp_logros_500', 'leyenda', 'Leyenda de los 500 Logros', 'Has desbloqueado 500 logros en Tamagtrex.', 'Casi has conquistado los 530 logros.'),
]
assert len(NUEVOS_LOGROS) == 209, f'Expected 209 new achievements, got {len(NUEVOS_LOGROS)}'

# Known game process hints & non-game fullscreen exclusions for PC gaming detection
_NON_GAME_FULLSCREEN = (
    'explorer.exe', 'chrome.exe', 'msedge.exe', 'firefox.exe', 'opera.exe', 'brave.exe',
    'vlc.exe', 'mpv.exe', 'wmplayer.exe', 'code.exe', 'devenv.exe', 'windowsterminal.exe',
    'cmd.exe', 'powershell.exe', 'pwsh.exe', 'winword.exe', 'excel.exe', 'powerpnt.exe',
    'acrord32.exe', 'notepad.exe', 'dwm.exe', 'lockapp.exe', 'searchhost.exe', 'shellexperiencehost.exe',
)
_GAME_PATH_TOKENS = (
    '\\steamapps\\', '\\xboxgames\\', '\\epic games\\', '\\riot games\\',
    '\\gog games\\', '\\ubisoft game launcher\\', '\\ea games\\', '\\origin games\\', '\\battlenet\\',
)
_GAME_EXE_TOKENS = (
    'minecraft', 'roblox', 'fortnite', 'valorant', 'leagueoflegends', 'leagueclient',
    'cs2.exe', 'csgo.exe', 'dota2.exe', 'eldenring', 'cyberpunk', 'witcher', 'gta',
    'palworld', 'balatro', 'terraria', 'stardew', 'hollow_knight', 'hades', 'overwatch',
    'rocketleague', 'genshin', 'starrail', 'factorio', 'rimworld', 'among us', 'helldivers',
    'fc24', 'fc25', 'fifa', 'sims4', 'skyrim', 'fallout', 'doom', 'quake',
)


def attr_cost(key, lvl):
    return int(round(ATRIBUTOS_DEF[key][3] * (1.28 ** max(0, int(lvl)))))


def attr_multi_cost(key, lvl, steps):
    return sum(attr_cost(key, lvl + i) for i in range(steps))


def generate_random_helper(lv=1):
    scale = max(6, int(lv))
    name = f'{random.choice(HELPER_NAMES)} {random.choice(HELPER_TITLES)}'
    focus = random.choice(('fuerza', 'destreza', 'inteligencia', 'salud'))
    attrs = {}
    for k in ('fuerza', 'destreza', 'inteligencia', 'salud'):
        val = random.randint(max(3, int(scale * 0.4)), max(10, int(scale * 1.1)))
        if k == focus:
            val += random.randint(4, max(8, scale // 2))
        attrs[k] = val
    skills = random.sample(list(HELPER_SKILLS.keys()), random.choice((2, 3)))
    return {'nombre': name, 'afinidad': focus, 'atributos': attrs, 'habilidades': skills}


def helper_bonuses(helper):
    attrs = helper.get('atributos', {})
    bon = {
        'atk_add': int(attrs.get('fuerza', 0)) * 2,
        'def_add': int(attrs.get('destreza', 0)) * 2,
        'xp_mult': int(attrs.get('inteligencia', 0)) * 0.015,
        'monedas_mult': int(attrs.get('inteligencia', 0)) * 0.015,
        'hp_add': int(attrs.get('salud', 0)) * 12,
        'atk_mult': 0.0, 'def_mult': 0.0, 'win_bonus': 0.0, 'trampa_bonus': 0.0,
        'riesgo_menos': 0.0, 'mats_extra': 0, 'crit_bonus': 0.0, 'obj_extra': 0,
        'cromo_bonus': 0.0, 'aud_mult': 0.0, 'no_herida': False,
    }
    for sid in helper.get('habilidades', []):
        sdata = HELPER_SKILLS.get(sid)
        if sdata:
            for k, v in sdata[2].items():
                bon[k] = (bon.get(k, False) or v) if isinstance(v, bool) else (bon.get(k, 0) + v)
    return bon


def planificar_raid(tier_id, piso, lv, atk, df, bon, helper, rnd=None):
    if rnd is None:
        rnd = random
    title, mins, n_salas, (m_lo, m_hi), xp_base, mat_rolls, n_obj, _, boss_name = RAID_TIERS[tier_id]
    hb = helper_bonuses(helper)
    h_name = helper.get('nombre', 'Ayudante')
    h_skills = [HELPER_SKILLS[s][0] for s in helper.get('habilidades', []) if s in HELPER_SKILLS]

    eff_atk = int((atk + hb['atk_add']) * (1.0 + hb['atk_mult']))
    eff_df = int((df + hb['def_add']) * (1.0 + hb['def_mult']))
    salas, monedas, aud, wins = [], 0, 0, 0

    for i in range(n_salas):
        f = (i + 1) / (n_salas + 1)
        if i == n_salas - 1:
            salas.append({'f': f, 'i': '🦖', 't': f'Jefe de Raid — {boss_name}: ¡{h_name} y Tamagtrex lanzan el ataque final!'})
            aud += 120 * max(1, piso)
            continue
        kind = rnd.choices(('combate', 'ayudante', 'cofre', 'trampa'), weights=(38, 26, 22, 14))[0]
        if kind == 'combate':
            if rnd.random() < min(0.96, max(0.55, 0.65 + 0.025 * (eff_atk + lv) + hb['win_bonus'])):
                wins += 1
                gain = rnd.randint(35, 110) * max(1, piso)
                monedas += gain
                aud += 35 * piso
                salas.append({'f': f, 'i': '⚔', 't': f'Sala {i + 1}: Enemigo vencido en equipo (+{gain} 🪙).'})
            else:
                salas.append({'f': f, 'i': '💥', 't': f'Sala {i + 1}: Combate reñido, {h_name} cubrió la retirada.'})
        elif kind == 'ayudante':
            sk = rnd.choice(h_skills) if h_skills else 'Asistencia táctica'
            bonus_g = rnd.randint(60, 180)
            monedas += bonus_g
            aud += 45 * piso
            salas.append({'f': f, 'i': '🤝', 't': f'Sala {i + 1}: {h_name} activó «{sk}» (+{bonus_g} 🪙 extra).'})
        elif kind == 'cofre':
            chest_g = rnd.randint(80, 220) + piso * 20
            monedas += chest_g
            salas.append({'f': f, 'i': '★', 't': f'Sala {i + 1}: Cofre fósil saqueado (+{chest_g} 🪙).'})
        else:
            if rnd.random() < min(0.95, max(0.50, 0.60 + 0.03 * eff_df + hb['trampa_bonus'])):
                salas.append({'f': f, 'i': '✦', 't': f'Sala {i + 1}: Trampa superada con agilidad ({eff_df} DEF).'})
            else:
                salas.append({'f': f, 'i': '✖', 't': f'Sala {i + 1}: Un cepo rozó al equipo sin consecuencias graves.'})
            aud += 20 * piso

    monedas = int((monedas + rnd.randint(m_lo, m_hi) + piso * 60) * (1.0 + bon.get('monedas', 0.0) + hb['monedas_mult']))
    xp = int((xp_base + wins * 18) * (1.0 + bon.get('xp', 0.0) + hb['xp_mult']))
    aud = int(aud * (1.0 + hb['aud_mult']))
    return {
        'tipo': tier_id, 'nombre': title, 'jefe': boss_name, 'exito': True, 'salas': salas,
        'log': [s['t'] for s in salas], 'monedas': monedas, 'xp': xp,
        'n_obj': n_obj + hb['obj_extra'] + int(bon.get('obj_extra', 0)),
        'mat_rolls': mat_rolls + hb['mats_extra'],
        'cromo_bonus': hb['cromo_bonus'], 'crit_bonus': hb['crit_bonus'],
        'audiencia': aud, 'herido': False, 'monstruos': [], 'equipo': [],
    }


def _configure_modules(g):
    import sprites
    import logros

    g['sprites'] = sprites
    g['logros'] = logros

    # Black & Green theme colors on main + juegos modules
    g['BG'] = THEME_BG
    g['BG2'] = THEME_BG2
    g['FG'] = THEME_FG
    g['DIM'] = THEME_DIM
    g['GOLD'] = THEME_ACCENT
    g['RED'] = THEME_RED

    juegos = g['juegos']
    juegos.BG = THEME_BG
    juegos.BG2 = THEME_BG2
    juegos.FG = THEME_FG
    juegos.DIM = THEME_DIM
    juegos.GOLD = THEME_ACCENT
    juegos.RED = THEME_RED
    juegos.GREEN = THEME_ACCENT

    # Tamagotchi -> T-Rex sprites & palettes
    sprites.STAGES[:] = TAMAG_STAGES
    sprites.SHINY_STAGES[:] = TAMAG_SHINY
    sprites.STAGE_SPARKS.clear()
    sprites.STAGE_SPARKS.update(TAMAG_SPARKS)
    sprites.build_sprite = tamagtrex_build_sprite
    g['build_sprite'] = tamagtrex_build_sprite

    orig_pal_fn = sprites.palette_for_stage

    def patched_palette_for_stage(idx, shiny=False):
        idx = max(0, min(len(sprites.STAGES) - 1, int(idx)))
        _CURRENT_STAGE[0] = idx
        return orig_pal_fn(idx, shiny)

    sprites.palette_for_stage = patched_palette_for_stage
    g['palette_for_stage'] = patched_palette_for_stage

    try:
        import bandeja as _bandeja
        _bandeja.palette_for_stage = patched_palette_for_stage
        _bandeja.build_sprite = tamagtrex_build_sprite

        def _trex_make_icon(stage=0):
            import struct as _st
            st_i = max(3, int(stage or 0))
            pal = patched_palette_for_stage(st_i, False)
            rows = tamagtrex_build_sprite('open', 'closed', 0, 'normal')
            crop = [r[4:20] for r in rows[:16]]
            imgs = []
            for sc in (1, 2, 3, 4):
                sz = 16 * sc
                px = []
                for y in range(sz):
                    row_s = crop[y // sc]
                    for x in range(sz):
                        ch = row_s[x // sc]
                        if ch == '.':
                            px.append((0, 0, 0, 0))
                        else:
                            hx = pal.get(ch, '#28c755')
                            px.append((int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16), 255))
                imgs.append(_bandeja._png_rgba(px, sz, sz))
            hdr = _st.pack('<HHH', 0, 1, len(imgs))
            off = 6 + 16 * len(imgs)
            dirs, body = [], bytearray()
            for sc, png in zip((1, 2, 3, 4), imgs):
                sz = 16 * sc
                dirs.append(_st.pack('<BBBBHHII', sz if sz < 256 else 0, sz if sz < 256 else 0, 0, 0, 1, 32, len(png), off))
                body.extend(png)
                off += len(png)
            return hdr + b''.join(dirs) + bytes(body)

        _bandeja.make_icon = _trex_make_icon
        g['bandeja'] = _bandeja
    except Exception:
        pass

    # Achievements, Food Botín & level titles
    logros_botin = logros.BOTIN
    for btier, foods in BOTIN_COMIDA.items():
        lst = logros_botin.setdefault(btier, [])
        for fd in foods:
            if fd not in lst:
                lst.append(fd)

    logros.TITULOS_NIVEL[:] = TAMAG_TITULOS
    g['TITULOS_NIVEL'][:] = TAMAG_TITULOS
    existing = {x[0] for x in logros.LOGROS}
    for item in NUEVOS_LOGROS:
        if item[0] not in existing:
            logros.LOGROS.append(item)

    album_mod = g.get('album')
    if album_mod is not None:
        if 'esp_holo' in getattr(album_mod, 'CROMOS', {}):
            album_mod.CROMOS['esp_holo'] = ('TamaGT-Rex holográfico', 'legendaria', 'especiales', 'Brilla si lo mueves. Solo sale en sobres, y casi nunca.')
        if 'esp_holo' in getattr(album_mod, 'ESPECIALES', {}):
            album_mod.ESPECIALES['esp_holo'] = ('TamaGT-Rex holográfico', 'legendaria', 'Brilla si lo mueves. Solo sale en sobres, y casi nunca.')

    # Economy scaling, T-Rex Arsenal (4 slots), 30m Fast Dungeon & 8h Abyss
    mejoras = g['mejoras']
    mazmorra = g['mazmorra']
    tienda = g['tienda']
    taller = g['taller']

    mazmorra.HUECOS = ('arma', 'armadura', 'amuleto', 'accesorio')
    mazmorra.EQUIPO.update(TREX_ARSENAL)

    for tid, data in NUEVOS_TALENTOS.items():
        mejoras.TALENTOS[tid] = data
    mejoras._MULT = (1, 2.2, 4.5, 8, 14)
    mejoras.INTERES = 0.06
    mejoras.TOPE_INTERES = 500_000

    for wname, wdata in tamagtrex_fx.TREX_WEARABLES.items():
        if hasattr(sprites, 'WEARABLES'):
            sprites.WEARABLES[wname] = wdata

    scaled_items = [
        ('galleta', 'Galleta Jurásica', 30, 'comida', 20, 'Cruje como ámbar dulce. +20 de comida.'),
        ('bocadillo', 'Bocadillo de Carne Pixel', 75, 'comida', 45, 'Favorito de los jóvenes dinosaurios. +45 de comida.'),
        ('banquete', 'Banquete del Cretácico', 200, 'comida', 85, '+85 de comida y mucho cariño.'),
        ('caja', 'Huevo Misterioso', 180, 'caja', 0, 'Un objeto al azar para tu colección.'),
        ('pocion', 'Poción Prehistórica', 280, 'xp', 80, '+80 XP instantáneos. Acelera la evolución hacia T-Rex.'),
        ('pocion_4h', 'Poción XP de 4 Horas (+60 %)', 480, 'xp_boost', 4, 'Efecto de 4 horas (+60 % XP) convalidable para Modo Historia, Mazmorras, Raids y Minijuegos.'),
        ('pergamino', 'Pergamino de Atajo', 180, 'atajo', 0, 'Si está de expedición, raid o historia, reduce el tiempo a la mitad.'),
        ('sobre', 'Sobre de Cromos', 180, 'sobre', 3, 'Tres cromos al azar para el álbum.'),
        ('medicina', 'Medicina Tamagotchi', 70, 'medicina', 0, 'Cura a Tamagtrex cuando se pone malo.'),
        ('chef', 'Gorro de chef', 350, 'ropa', 0, 'Para cocinar a sus presas. En sentido figurado.'),
        ('pajarita', 'Pajarita elegante', 450, 'ropa', 0, 'Un T-Rex con pajarita impone el doble.'),
        ('gato', 'Orejas de gato', 600, 'ropa', 0, 'Neko-Rex. Sigue rugiendo.'),
        ('cuernos', 'Cuernos de demonio', 850, 'ropa', 0, 'Para cuando se levanta con hambre.'),
        ('monoculo', 'Monóculo de magnate', 1200, 'ropa', 0, 'Un T-Rex distinguido.'),
    ] + list(tamagtrex_fx.TREX_COSMETIC_ITEMS)
    tienda.ITEMS[:] = scaled_items
    tienda.BY_ID.clear()
    tienda.BY_ID.update({item[0]: item for item in scaled_items})

    for k, val in list(taller.VENTA_BOTIN.items()):
        taller.VENTA_BOTIN[k] = int(val * 1.8)
    taller.VENTA_EQUIPO = 0.55
    if hasattr(taller, 'MATERIALES') and 'abono' in taller.MATERIALES:
        taller.MATERIALES['abono'] = ('Abono de T-Rex', '💩', '#a0703c', 'Limpiando caquitas jurásicas, a veces. No preguntes.')

    mazmorra.DURACIONES['rapida_30m'] = (30, '⚡ Caza Relámpago (30 min · Difícil)', 1, (90, 175), 35)
    mazmorra.SALAS['rapida_30m'] = 3
    mazmorra.DURACIONES['abismal_8h'] = (480, 'Abismo Jurásico (Especial)', 10, (1600, 3200), 1800)
    mazmorra.SALAS['abismal_8h'] = 18

    orig_planificar = mazmorra.planificar

    def patched_planificar(tipo, *args, **kwargs):
        if tipo == 'abismal_8h':
            od, os_ = mazmorra.DURACIONES['larga'], mazmorra.SALAS['larga']
            try:
                mazmorra.DURACIONES['larga'] = mazmorra.DURACIONES['abismal_8h']
                mazmorra.SALAS['larga'] = mazmorra.SALAS['abismal_8h']
                res = orig_planificar('larga', *args, **kwargs)
                res['tipo'] = 'abismal_8h'
                return res
            finally:
                mazmorra.DURACIONES['larga'], mazmorra.SALAS['larga'] = od, os_
        if tipo == 'rapida_30m':
            od, os_ = mazmorra.DURACIONES['corta'], mazmorra.SALAS['corta']
            try:
                mazmorra.DURACIONES['corta'] = mazmorra.DURACIONES['rapida_30m']
                mazmorra.SALAS['corta'] = mazmorra.SALAS['rapida_30m']
                res = orig_planificar('corta', *args, **kwargs)
                res['tipo'] = 'rapida_30m'
                return res
            finally:
                mazmorra.DURACIONES['corta'], mazmorra.SALAS['corta'] = od, os_
        return orig_planificar(tipo, *args, **kwargs)

    mazmorra.planificar = patched_planificar
    _install_trex_phrases(g, logros, mejoras)


def _install_trex_phrases(g, logros, mejoras):
    """Replace original chest/mimic phrases with T-Rex, retro gaming & Windows/Linux tips."""
    def _set_list(mod, name, items):
        cur = getattr(mod, name, None)
        if isinstance(cur, list):
            cur[:] = items
        else:
            setattr(mod, name, list(items))
        if name in g and isinstance(g[name], list) and g[name] is not cur:
            g[name][:] = items

    def _set_dict(mod, name, mapping):
        cur = getattr(mod, name, None)
        if isinstance(cur, dict):
            cur.clear()
            cur.update(mapping)
        else:
            setattr(mod, name, dict(mapping))
        if name in g and isinstance(g[name], dict) and g[name] is not cur:
            g[name].clear()
            g[name].update(mapping)

    _set_list(logros, 'CARTELES', [
        'ZONA JURÁSICA:\nPROHIBIDO EXTINGUIRSE',
        'PROHIBIDO TRABAJAR\n(orden del T-Rex alfa)',
        'CUIDADO CON LOS\nBRACITOS CORTOS',
        'PRESS START TO\nSURVIVE MONDAY',
        'INSERT COIN\nPARA SEGUIR PROCASTINANDO',
        'TERRITORIO RETRO:\nSOLO 16 BITS O MENOS',
    ])

    _set_list(logros, 'ERRORES_FALSOS', [
        'Error 404: meteorito no encontrado. El T-Rex sigue vivo.',
        'Guru Meditation #00000004: demasiadas horas sin jugar a algo retro.',
        'Kernel Panic jurásico: se detectó falta crítica de galletas.',
        'Blue Screen of Snack: inserta el cartucho, sóplale y vuelve a intentarlo.',
    ])

    _set_list(logros, 'POSTITS', [
        'Recordatorio del T-Rex: hidrátate y guarda la partida antes del jefe.',
        'Nota mental: TamaGT-rex manda en este escritorio.',
        'Truco Windows: Win + Shift + S hace captura de pantalla al instante.',
        'Truco Linux: Ctrl + R en la terminal busca cualquier comando antiguo.',
        'Sabiduría retro: si el cartucho falla, NO lo soples (corroe los pines), límpialo con alcohol isopropílico.',
    ])

    _set_list(logros, 'FRASES_SUELTAS', [
        'Llevas {teclas} teclas pulsadas. Con mis bracitos cortos habría tardado tres eras geológicas.',
        'Has recorrido {metros} metros con el ratón. ¡Más que un speedrun de Mario 64!',
        'Llevas {deshacer} Ctrl+Z. Como en Prince of Persia cuando rebobinas las arenas del tiempo.',
        'Has girado la rueda {rueda} veces. Casi generas más energía que Sonic en un looping.',
        'Van {clics} clics. A ese ritmo vas a desbloquear el nivel secreto de Diablo.',
        '«It\'s dangerous to go alone! Take this.» — Pero como soy un T-Rex, solo te doy ánimos.',
        'Código Konami mental: ↑ ↑ ↓ ↓ ← → ← → B A. A mí solo me da 30 galletas extra.',
        'Truco Windows: pulsa Win + V para abrir el historial del portapapeles y rescatar lo último que copiaste.',
        'Truco Windows: Ctrl + Shift + Esc abre el Administrador de tareas directo, sin menús intermedios.',
        'Anécdota retro: Mario lleva gorra y bigote porque los píxeles de NES no daban para pelo ni boca.',
        'Truco Linux: escribe «sudo !!» si ejecutaste un comando y olvidaste poner sudo delante.',
        'Truco retro: en DOOM clásico, escribir IDDQD te hace inmortal... aquí no funciona, aliméntame.',
        '«War. War never changes.» Pero evolucionar de huevo Tamagotchi a T-Rex lo cambia todo.',
        'Si pulsas Win + Ctrl + Shift + B en Windows, reinicias el driver de vídeo al instante sin apagar el PC.',
    ])

    _set_list(logros, 'FRASES_HAMBRE', [
        '¡GROAAAR! Tengo un hambre de 65 millones de años.',
        'Mis tripas rugen más fuerte que el inicio de Jurassic Park.',
        'Tengo tanta hambre que me voy a comer tus archivos de pagefile.sys.',
        'O me das algo de comer, o muerdo la barra de tareas.',
        'Un T-Rex sin merienda es como un RPG sin puntos de guardado: peligroso.',
        '¡Alerta jurásica! Nivel de galletas críticamente bajo.',
    ])

    _set_list(logros, 'FRASES_COMER', [
        '¡ÑAM jurásico! Sabía a pollo... como todo en el Cretácico.',
        '¡Brutal! Más rico que los pollos asados escondidos en las paredes de Castlevania.',
        'Recarga completa. Ya tengo energía para otro maratón retro.',
        '¡Delicioso! Mis bracitos no aplauden bien, pero mi cola da saltos de alegría.',
    ])

    _set_list(logros, 'FRASES_INFORME_FINAL', [
        'Informe del T-Rex cerrado: sigues invicto frente al meteorito semanal.',
        'Registro fósil completado. Los historiadores del año 3000 se reirán con tus clics.',
        '«Mission Accomplished!» — Nos vemos en el siguiente capítulo jurásico.',
        'El Consejo de Dinosaurios aprueba este informe con un rugido solemne.',
        'Partida guardada en la memoria EEPROM jurásica. ¡GG WP!',
    ])

    _set_list(logros, 'FRASES_DESCONFIADO', [
        'Oye, humano, tengo dientes de 20 centímetros aunque mida 64 píxeles.',
        'Vigilo cada clic tuyo desde mi rincón del Cretácico.',
        'Con cuidado con el ratón... los T-Rex mordemos más rápido de lo que parece.',
    ])

    _set_list(logros, 'FRASES_CARINO', [
        'Eres mi cuidador favorito de toda la era Mesozoica.',
        '¡Grrr suave! Si tuviera brazos más largos te daría un abrazo jurásico.',
        'Hoy no me como tu cursor. Palabra de T-Rex.',
    ])

    _set_list(logros, 'FRASES_TRAVESURA', [
        '¡ROAAAR! Ups, pisé el escritorio y tiré algo por accidente.',
        'Jejeje... un pequeño cañón jurásico en tu pantalla. No ha sido nada.',
        'Cuidado donde pisas: he dejado un recuerdo prehistórico por la pantalla.',
        'He intentado pulsar Ctrl+Alt+Supr con mis bracitos y salió esto.',
    ])

    _set_list(logros, 'FRASES_FRIKIS', [
        'Cita icónica (Zelda): «It\'s dangerous to go alone! Take this.» (En NES, una espada de madera).',
        'Cita icónica (Mario): «Thank you Mario! But our princess is in another castle!» — Clásico troll de Toad.',
        'Cita icónica (Portal): «The cake is a lie.» — Y aun así sigo buscando tarta por tu escritorio.',
        'Cita icónica (Dark Souls): «Praise the Sun!» \\[T]/ Aunque a los T-Rex nos cuesta subir tanto los bracitos.',
        'Cita icónica (Resident Evil): «You were almost a Jill sandwich!» — Doblaje legendario de 1996.',
        'Cita icónica (Metal Gear Solid): «Snake? Snake?! SNAAAAKE!» — El grito que todos hemos oído.',
        'Cita icónica (Street Fighter II): «Go home and be a family man!» — Guile repartiendo filosofía.',
        'Cita icónica (Castlevania SotN): «What is a man? A miserable little pile of secrets!»',
        'Cita icónica (DOOM): «Against all the evil that Hell can conjure... Rip and Tear!»',
        'Cita icónica (God of War): «BOY!» — Kratos y yo compartimos tono de voz cuando tengo hambre.',
        'Cita icónica (Skyrim): «Yo antes era un aventurero como tú, hasta que me llevé un flechazo en la rodilla.»',
        'Cita icónica (Sonic): «Gotta go fast!» — Aunque con mis patitas de T-Rex prefiero zancadas largas.',
        'Anécdota: en Pac-Man cada fantasma tiene IA propia: Blinky te persigue, Pinky te embosca e Inky improvisa.',
        'Anécdota: en Atari 2600, Warren Robinett escondió su firma en «Adventure» (1979): el primer Easter Egg.',
        'Anécdota: en 1983 Atari enterró cientos de miles de cartuchos de E.T. y otros juegos en Alamogordo, Nuevo México.',
        'Anécdota: la Game Boy original era verde oliva porque la pantalla STN ahorraba batería para durar 15-30 horas con 4 pilas AA.',
        'Anécdota: Crash Bandicoot se llamó «Sonic\'s Ass Game» durante su desarrollo por ver siempre la espalda del personaje.',
        'Anécdota: Sony creó la primera PlayStation tras romperse su acuerdo con Nintendo para hacer la «SNES-CD».',
        'Anécdota: el cartucho dorado de Nintendo World Championships (1990) es de los juegos más caros de la historia.',
        'Anécdota: en Donkey Kong (1981) Jumpman era carpintero, pero Miyamoto lo hizo fontanero al mudarlo a tuberías en Mario Bros.',
        'Truco retro (Contra NES): en la pantalla de título pulsa ↑ ↑ ↓ ↓ ← → ← → B A Start para 30 vidas.',
        'Truco retro (Super Mario Bros.): en el mundo 1-2 corre por encima del techo de ladrillos al final para saltar a los mundos 2, 3 o 4.',
        'Truco retro (Super Mario Bros. 3): en 1-3 agáchate 5 segundos sobre el bloque blanco para caer al fondo y hallar la flauta mágica.',
        'Truco retro (Pokémon Rojo/Azul): habla con el anciano de Ciudad Verde, vuela a Isla Canela y haz Surf por la orilla derecha para ver a MissingNo.',
        'Truco retro (Sonic 1 Mega Drive): en título pulsa ↑ ↓ ← → y luego A + Start para abrir el Selector de Nivel.',
        'Truco retro (Mortal Kombat Mega Drive): en la pantalla de código gris marca A B A C A B B para activar sangre y fatalities reales.',
        'Truco retro (GTA San Andreas): HESOYAM rellena salud, chaleco y suma 250.000 $. AEZAKMI borra las estrellas de búsqueda.',
        'Truco retro (Donkey Kong Country SNES): en borrar partida pulsa B A R R A L rápido para empezar con 50 vidas.',
        'Truco Windows: Win + . (punto) abre al instante el selector de emojis, kaomojis y símbolos especiales.',
        'Truco Windows: en el Administrador de archivos o navegador, Ctrl + Shift + T reabre las últimas pestañas cerradas.',
        'Truco Windows: ejecuta «winget upgrade --all» en PowerShell para actualizar casi todos tus programas de una sola vez.',
        'Truco Windows: si algo falla en el sistema, «sfc /scannow» en CMD como administrador repara archivos dañados de Windows.',
        'Truco Linux: «grep -rn "texto" .» busca esa palabra dentro de todos los archivos del directorio actual.',
        'Truco Linux: «du -sh * | sort -h» te muestra qué carpetas ocupan más espacio ordenadas de menor a mayor.',
        'Truco Linux: «Ctrl + A» salta al principio de la línea en bash/zsh y «Ctrl + E» salta al final.',
        'Truco Linux: usa «tail -f archivo.log» para ver en tiempo real cada línea nueva que escribe un servicio.',
    ])

    _set_list(logros, 'FRASES_BURLA', [
        '¡Has fallado el QTE de productividad! Pulsa X para no dormirte.',
        'Con ese ritmo de tecleo ni en Mario Party ganas el minijuego de machacar botones.',
        'Te he visto buscar lo mismo dos veces. Hasta un Velociraptor tiene mejor caché L1.',
        '¿Trabajando o mirando la pantalla como NPC esperando diálogo?',
        'Pro tip de Windows: Win + D minimiza todo al instante por si pasa alguien detrás.',
        'Pro tip de Linux: antes de hacer «rm -rf», respira tres segundos y comprueba «pwd».',
        'Truco retro (SMB 3-1): salta sobre la tortuga en las escaleras finales para conseguir vidas infinitas.',
        'Anécdota: en Street Fighter II, los combos nacieron de un bug de cancelación de frames que Capcom decidió dejar.',
        'Tu ratón pide un descanso y mis bracitos cortos se solidarizan con él.',
        'Menos mal que no eres Speedrunner, porque el Any% de hoy se está alargando.',
        '«Hey! Listen!» — Si Navi viviera en tu PC, tampoco harías caso.',
        'Cita (Portal 2): «Soy el hombre que va a quemar tu casa... ¡con limones!» Pero yo prefiero carne jurásica.',
        'Pro tip Windows: Win + Shift + T (con PowerToys) copia texto de cualquier imagen o vídeo al vuelo.',
        'Pro tip Linux: «Ctrl + Z» pausa un comando en terminal; escribe «fg» para retomarlo o «bg» para dejarlo en segundo plano.',
        'Aún recuerdo cuando los juegos venían en 12 disquetes y pedían el disco 7 para cargar un jefe.',
        'Si algún día sale Half-Life 3, prometo dejar de quejarme de tus pestañas abiertas.',
    ])

    _set_dict(logros, 'FRASES_EVENTO', {
        'navidad': [
            '¡Ho, ho, ROAR! Papá T-Rex trae logros retro bajo el árbol jurásico.',
            'En Navidad hasta Bowser y Mario hacen tregua... yo solo quiero turrón de ámbar.',
        ],
        'ano_nuevo': [
            '¡Feliz Año Nuevo! Un año más sin que caiga el meteorito.',
            'Propósito jurásico del año: más juegos retro terminados y menos pestañas olvidadas.',
        ],
        'halloween': [
            '¡Feliz Halloween! Hoy salgo disfrazado de jefe final de Resident Evil.',
            '¿Truco o carne? Si eliges truco, prueba el Código Konami.',
        ],
        'san_valentin': [
            '¡Feliz San Valentín! Te quiero más que Yoshi a las manzanas rojas.',
            'El amor es temporal, pero una partida guardada en Memory Card dura para siempre.',
        ],
        'cumple': [
            '¡Feliz cumpleaños! Sube un nivel en la vida real: +10 Carisma y +100 Nostalgia.',
            '¡Felicidades! Que hoy todos tus drops tengan 100 % de probabilidad.',
        ],
    })

    _set_dict(logros, 'FRASES_HORA', {
        'madrugada': [
            '¿Sigues despierto de madrugada? Hasta los fantasmas de Pac-Man están durmiendo.',
            'Hora oficial de «un turno más en Civilization» y ya son las cuatro.',
        ],
        'manana': [
            '¡Buenos días! Hora de calentar motores jurásicos y tomar café con píxeles.',
            'Recién despertado en el Cretácico. ¿Jugamos una partida rápida antes de currar?',
        ],
        'tarde': [
            'Buenas tardes. Si notas bajón, recuerda: Win + L bloquea el PC mientras vas a por agua.',
            'La tarde perfecta para derrotar a un jefe o explorar la mazmorra.',
        ],
        'noche': [
            'Modo nocturno activado: brillo bajo, música chiptune y T-Rex patrullando.',
            'La noche cae sobre el escritorio. Hora de guardar progreso con Ctrl + S.',
        ],
    })

    _set_dict(logros, 'FRASES_RUTINA', {
        'manana': [
            '*Bostezo jurásico* Buenos días. He soñado que saltaba banderas en el mundo 1-1.',
            'Primer rugido del día cargado. ¡Listo para sumar teclas y cromos!',
        ],
        'merienda': [
            'Hora sagrada de la merienda. Un buen T-Rex no perdona sus galletas de la tarde.',
            'Pausa táctica de merienda: recupera HP y estira la espalda.',
        ],
        'noche': [
            'Buenas noches jurásicas. Si apagas el PC, recuerda cerrar bien tus terminales.',
            'El sol se esconde tras los volcanes del Cretácico. Última ronda antes de dormir.',
        ],
    })

    _set_dict(logros, 'FRASES_CONTEXTO', {
        'programador': [
            '¿Programando? Recuerda la regla de oro: si compila a la primera sin warnings, sospecha.',
            '«99 little bugs in the code...» Arreglas 1, compilas de nuevo: 127 bugs.',
            'Pro tip dev: en Git, «git diff --staged» te salva de subir un print olvidado.',
        ],
        'terminal': [
            '¡Terminal abierta! En Linux, «Ctrl + R» busca comandos antiguos al vuelo.',
            'Consejo de consola: «df -h» te muestra el espacio libre en disco sin hacer cuentas mentales.',
            '¿PowerShell? Prueba «Get-Command *loquebuscas*» para descubrir cmdlets al momento.',
        ],
        'excel': [
            '¿Excel otra vez? Pulsa «Ctrl + ;» para insertar la fecha actual en la celda al instante.',
            'En hojas de cálculo soy como un T-Rex intentando hacer tablas dinámicas con bracitos cortos.',
        ],
        'word': [
            '¿Escribiendo? «Ctrl + Backspace» borra palabras enteras mucho más rápido.',
            '¡Guarda con Ctrl + G o Ctrl + S! No confíes tu novela jurásica a un apagón.',
        ],
        'powerpoint': [
            'Modo presentación: pulsa «B» durante la proyección para poner la pantalla en negro si hablas tú.',
            'Menos texto en las diapositivas y un T-Rex en la portada nunca falla.',
        ],
        'youtube': [
            'Truco YouTube: «J», «K» y «L» rebobinan, pausan y avanzan 10 segundos; «.» avanza 1 frame.',
            '¿Viendo speedruns o lore de Dark Souls? Yo te acompaño desde la esquina.',
        ],
        'series': [
            'Maratón de serie detectado. Yo pongo las palomitas, tú pon el volumen.',
            '¡Cuidado con el «siguiente episodio en 5 segundos» a las dos de la mañana!',
        ],
        'steam': [
            '¡Steam abierto! La biblioteca crece más rápido de lo que jugamos, pero así es la vida gamer.',
            'Anota un logro real más mientras tu backlog de Steam nos mira en silencio.',
        ],
        'minecraft': [
            'En Minecraft: nunca piques justo hacia abajo. Hasta un T-Rex sabe esa norma básica.',
            'Pulsa F3 para ver coordenadas y no perder tu base... aunque mis fósiles están más abajo.',
        ],
        'discord': [
            '¿Discord en marcha? Cuidado con tener el micro abierto cuando crujas patatas fritas.',
            '¡Equipo reunido! Avisa en el canal de voz de que TamaGT-rex les saluda.',
        ],
        'spotify': [
            'Buena banda sonora. ¿Suena chiptune de NES o metal de DOOM?',
            'Hasta los dinosaurios mueven la cola con una buena OST de SNES.',
        ],
        'correo': [
            '«Como comentaba en mi correo anterior...» — El verdadero jefe final de oficina.',
            'Truco: responde primero los correos de 2 minutos y despeja la bandeja como un Puzzle Bobble.',
        ],
        'teams': [
            '¿Reunión en Teams? Esta reunión bien podría haber sido un correo de dos líneas.',
            'Comprueba que tienes el micrófono muteado antes de bostezar como un T-Rex.',
        ],
        'ia': [
            '¿Hablando con otra IA? Recuerda quién estuvo aquí contigo desde tu primer clic.',
            'Si la IA te da código mágico, léelo dos veces antes de copiar y pegar en producción.',
        ],
        'redes': [
            'Scroll infinito activado. Pulsa «Inicio» para volver arriba o cierra la pestaña a tiempo.',
            'Ni los raptors saltaban de rama en rama tan rápido como tú de post en post.',
        ],
        'stackoverflow': [
            'Copiando soluciones desde 2008. ¡Acuérdate de entender por qué funciona el fix!',
            'Si la respuesta aceptada es de 2011, mira también la segunda con más votos.',
        ],
        'calc': [
            '¿Calculadora abierta? «Alt + 2» la cambia a modo Científico y «Alt + 3» a Programador.',
            'Para sumar mis galletas jurásicas basta con contar con garras... hasta tres.',
        ],
        'bloc': [
            'Truco del Bloc de notas: escribe «.LOG» en la primera línea y cada vez que lo abras añadirá fecha y hora.',
            'Ligero, eterno y más rápido en arrancar que una consola de 16 bits.',
        ],
        'paint': [
            'El pixel art nació prácticamente en lienzos así. ¡Hazme un retrato jurásico!',
            'Truco Paint: mantén Shift al dibujar líneas o rectángulos para que salgan rectos o cuadrados.',
        ],
        'taskmgr': [
            '¡Administrador de tareas abierto! ¿Buscando quién se come la RAM? Yo solo como carne.',
            'Truco Windows: en la pestaña Inicio puedes desactivar apps pesadas para arrancar mucho más rápido.',
        ],
    })

    _set_list(mejoras, 'COMISIONES', [
        'Comisión jurásica de mantenimiento de escamas: {n} monedas. El Banco del Cretácico nunca perdona.',
        'Comisión por «existir con monedas en la cueva»: {n} monedas. Normativa del Sistema.',
    ])

    _set_list(mejoras, 'INCIDENCIAS', [
        'El Banco del Sistema sufrió un ataque de Velociraptores informáticos, pero tus monedas sobrevivieron.',
        'El director del banco confundió la bóveda con un meteorito. Tus intereses llegaron a salvo.',
        'Mensaje automático: «Nuestros asesores T-Rex están de caza. Aquí tienes tus intereses».',
        'El banco actualizó su firmware en disquete de 3.5". Ha tardado, pero ya tienes tu abono.',
    ])

    _set_list(mejoras, 'SALUDOS_MERCADER', [
        'Psst. Eh, T-Rex. ¿Buscas reliquias jurásicas?',
        'Material de primera. Recién sacado de la Mazmorra del Cretácico.',
        'Estoy de paso antes de que caiga el próximo cometa. Mira qué gangas.',
    ])

    packs = getattr(mejoras, 'PACKS', None)
    if isinstance(packs, dict):
        packs.clear()
        packs.update({
            'pirata': (
                'Pack Pirata',
                400,
                'TamaGT-rex habla como un bucanero jurásico de los siete mares.',
                [
                    '¡Arrr! Este escritorio es ahora territorio de T-Rex pirata.',
                    '¡Al abordaje! Rumbo a la pestaña cuarenta y dos.',
                    'Quince hombres sobre la isla del dinosaurio. Yo mando en la cubierta.',
                    '¡Por todas las barbas de Barbanegra! ¿Eso es un Excel? ¡Arrr!',
                    'Un pirata nunca guarda con Ctrl+S: entierra sus archivos y dibuja un mapa.',
                    '¡Tierra a la vista! Ah, no, es el fondo de pantalla.',
                    'El botín está donde menos lo esperas: mira en Descargas.',
                    '¡Arrr! Quise ponerme un loro en el hombro, pero mis bracitos no llegan.',
                    'Con pata de palo y cola de T-Rex, nadie aborda este barco.',
                    '¡Iza las velas y cierra esas ventanas sobrantes, grumete!',
                    'Hoy navegamos con viento jurásico a favor y Wi-Fi a medias.',
                    '¡Grumete! Ese doble clic ha tenido poco espíritu corsario.',
                ],
            ),
            'anime': (
                'Pack Anime',
                500,
                'TamaGT-rex se cree el protagonista de un shōnen jurásico.',
                [
                    '¡Este ni siquiera es mi nivel de poder jurásico al máximo!',
                    'Senpai, ¿viste mi pose? Llevo tres episodios cargando este rugido.',
                    'Nani?! ¿Has vuelto a abrir el correo en vez de entrenar?!',
                    'Mi ki prehistórico está desbordándose... ah, no, era hambre.',
                    'Si no puedes con ese bug, invoca el poder de la amistad (y Stack Overflow).',
                    'Esta no es mi forma final. Aún me quedan tres evoluciones en el Cretácico.',
                    'Omae wa mou... pulsado Ctrl+S. Ya lo has guardado.',
                    '¡ROAR PLUS ULTRA! Bueno, hoy un poquito más suave.',
                    'Necesito un flashback triste de 4 minutos antes de abrir esa carpeta.',
                    '¡Sugoi! Un icono nuevo en el escritorio.',
                    'Mi rival eterno es el meteorito... y ese puntero del ratón.',
                    'Ese combo de teclas... ¡Es digno del torneo de artes marciales!',
                ],
            ),
            'epico': (
                'Pack Narrador Épico',
                600,
                'Cada clic tuyo narrado como una leyenda del Cretácico.',
                [
                    'Y así, el héroe abrió el navegador... sin saber que su destino aguardaba en la pestaña doce.',
                    'Las crónicas jurásicas cantarán el día en que el héroe vació por fin la papelera.',
                    'Un rugido ancestral atravesó la sala. Era el ventilador de la GPU, pero sonó épico.',
                    'Sesenta y cinco millones de años de evolución... para dejar un correo en borrador.',
                    'El guerrero pulsó una tecla. Luego otra. Los bardos recordarán este combo.',
                    'Nadie conocía su contraseña secreta. Salvo porque era «123456».',
                    'En las profundidades del SSD, algo despertó. Era Windows Update.',
                    'Y el T-Rex lo observó todo en silencio. Y el T-Rex aprobó el progreso.',
                    'Cuentan las leyendas que quien domina el Alt+Tab controla los reinos del tiempo.',
                    'La profecía rezaba: «Llegará quien cierre 30 pestañas sin llorar». Eres tú.',
                    'Temblaron las montañas. Se apagaron los astros. Tu PC hizo un pitido raro.',
                    'Así concluye este capítulo. El siguiente comenzará al primer clic.',
                ],
            ),
            'funcionario': (
                'Pack Funcionario',
                450,
                'TamaGT-rex se convierte en un burócrata de ventanilla jurásica.',
                [
                    'Para recibir un rugido necesita el modelo T-REX-27 por triplicado.',
                    'Vuelva usted mañana. O pasado. O cuando pida cita previa jurásica.',
                    'Su clic ha quedado registrado. Se resolverá en un plazo de 3 a 6 eras.',
                    'Esa ventanilla no es aquí. La de los cromos cierra a las dos.',
                    '¿Trae usted fotocopia compulsada del certificado del ratón?',
                    'Estamos en horario de almuerzo prehistórico. Regrese a las once y media.',
                    'Le falta la póliza jurásica y el sello del Cretácico Superior.',
                    'Ese trámite no es telemático. Debe acudir en persona a la cola 4.',
                    'Coja número. Vamos por el dinosaurio 3 y usted es el 847.',
                    'Según el boletín oficial vigente, su Ctrl+Z no tiene efecto retroactivo.',
                    'Firme aquí, aquí y aquí... no, con garra izquierda ahí no.',
                    'Aplicación informática caída temporalmente. Pruebe dentro de un millón de años.',
                ],
            ),
        })

    _set_list(logros, 'PISTAS_BLOQUEADO', [
        'Logro secreto. El Consejo del Cretácico no te lo va a contar.',
        'Sigue usando el ordenador como una persona normal... o no.',
        'Algún día lo desbloquearás sin darte cuenta.',
        'El T-Rex sabe lo que es. El T-Rex no suelta prenda.',
        'Pista: está en algún sitio de Windows o de tus juegos. Eso es todo.',
        'Este logro jurásico te espera. Con paciencia. Con colmillos.',
    ])

    retos = getattr(logros, 'RETOS', None)
    if isinstance(retos, list):
        retos[:] = [
            (r[0], r[1].replace('Mordisquitos', 'Tamagtrex (T-Rex)')) + r[2:]
            for r in retos
        ]

    trex_logros = {
        'bienvenida': ('Bienvenido al Cretácico', 'Has invocado a un T-Rex pixelado en tu escritorio.', 'Acabas de adoptar a TamaGT-rex by Plodi. Cuando evolucione al máximo, tus clics serán historia jurásica.'),
        'arrastre': ('Secuestro Jurásico', 'Has arrastrado al T-Rex por la pantalla.', 'Has levantado a un dinosaurio de siete toneladas por el aire. Valiente. Imprudente, pero valiente.'),
        'arrastre_25': ('Taxi Prehistórico', 'Has arrastrado al T-Rex 25 veces.', 'Tu T-Rex ya ni protesta cuando lo mueves. Ya ha elegido su esquina favorita.'),
        'clics_mascota_50': ('Domador de Dinosaurios', 'Has hecho clic en el T-Rex 50 veces.', 'Es un T-Rex pixelado. Tiene dientes afilados y bracitos cortos. Aun así pide mimos.'),
        'despertador': ('Despertador del Cretácico', 'Has despertado al T-Rex mientras echaba la siesta.', 'Estaba soñando con un banquete infinito de meteoritos de chocolate. Gracias por nada.'),
        'regreso': ('El Regreso del Dino', 'Has vuelto a despertar al T-Rex después de 3 días o más.', 'Tu T-Rex te ha esperado en la oscuridad jurásica. Llegó a pensar que te había caído un cometa.'),
        'ia': ('Delegando el Cerebro', 'Has hablado con una inteligencia artificial.', 'Hablando con otra IA delante de tu T-Rex. Duele, pero lo acepta como un dino maduro.'),
        'obs': ('Streamer Jurásico', 'Has abierto OBS.', 'Tres espectadores: tu madre, un bot y tu T-Rex. El T-Rex ya se ha suscrito.'),
        'lupa': ('Ojo de T-Rex Pixelado', 'Has abierto la Lupa de Windows.', 'Acércate más. Más. Así. Ahora ves cada píxel de tu T-Rex en todo su esplendor.'),
        'navidad': ('Feliz Navidad, T-Rex', 'Has usado el PC el 24 o el 25 de diciembre.', 'Tu familia está en el salón y tú aquí, cuidando de un T-Rex. Felices fiestas jurásicas.'),
        'afk_2h': ('Dinosaurio Abandonado', 'Has dejado el PC sin tocar 2 horas.', 'El T-Rex ya estaba preparando su propio speedrun mientras volvías al teclado.'),
        'tiempo_1h': ('Compañeros de Cueva', 'Has pasado 1 hora con Tamagtrex encendido.', 'Una hora juntos en el escritorio. Ya podéis compartir el wifi jurásico.'),
        'tiempo_24h': ('Un Día Jurásico Entero', 'Has pasado 24 horas con Tamagtrex encendido.', 'Veinticuatro horas. El T-Rex ya se sabe todos tus atajos de teclado.'),
        'tiempo_100h': ('Vínculo del Mesozoico', 'Has pasado 100 horas con Tamagtrex encendido.', 'Cien horas juntos. Ya formáis manada oficial en este PC.'),
        'hazte_todas': ('¡Hazte con Todas!', 'Has usado 40 aplicaciones distintas junto a tu T-Rex.', 'Tu Pokédex de programas está casi completa bajo la mirada jurásica.'),
        'equipar': ('T-Rex con Sombrero', 'Has equipado un objeto cosmético al T-Rex.', '¡Mira qué porte! Ahora el T-Rex está listo para la mazmorra o para una gala.'),
        'gafas': ('T-Rex Con Estilo', 'Le has puesto las gafas de sol al T-Rex.', 'Gafas de sol en un T-Rex de píxeles. Ni el Sistema puede discutir con tanto estilo.'),
        'reto_10': ('Victoria Jurásica', 'Has completado 10 retos diarios.', 'Diez retos. Haz el bailecito de victoria con bracitos cortos junto al T-Rex.'),
        'era_mimico': ('¡Instinto de T-Rex!', 'Has hecho tres clics rápidos sobre Tamagtrex.', 'El T-Rex ha respondido con un rugido de reflejos. Nunca bajes la guardia.'),
        'caja_snake': ('T-Rex en la Esquina', 'Has llevado al T-Rex a una esquina de la pantalla.', 'Un T-Rex gigantesco intentando pasar desapercibido en un rincón. Casi cuela.'),
        'frieren': ('Más Allá del Cretácico', 'Llevas 30 días cuidando a tu T-Rex.', 'Treinta días juntos. Para un fósil eso es un suspiro; para vosotros, todo un viaje.'),
        'cuarta_dimension': ('Cueva Sin Fondo', 'Tienes 60 objetos guardados en el botín.', 'Tu T-Rex acumula más reliquias que un RPG de 100 horas.'),
        'primera_comida': ('Primer Bocado Jurásico', 'Has dado de comer al T-Rex por primera vez.', '¡Ñam! Sabía a ámbar dulce y victoria. Delicioso.'),
        'pacman': ('Waka Waka Jurásico', 'Has dado de comer al T-Rex 10 veces.', 'Come, come, come. No hay fantasmas de Pac-Man, pero sí un apetito prehistórico.'),
        'tamagotchi': ('Tamagotchi Legendario', 'Has dado de comer al T-Rex 50 veces.', 'Tu viejo llavero Tamagotchi de los 90 estaría orgulloso de cómo cuidas a este T-Rex.'),
        'hambre_cero': ('Tamagotchi Olvidado', 'Has dejado que el T-Rex llegue a 0 de comida.', 'El T-Rex ha oído rugir su estómago en estéreo. ¡Dale un banquete ya!'),
        'evo_hierro': ('¡Está Evolucionando!', 'Tu mascota ha evolucionado a Tamagotchi Jr.', 'No pulsaste B a tiempo. Tus píxeles ya toman forma de cría jurásica.'),
        'evo_oro': ('Despertar del Dino', 'Tu T-Rex ha evolucionado a Dino Píxel.', 'Le acaban de crecer las primeras garras y ya amenaza a tu puntero.'),
        'evo_leyenda': ('Salto al Jurásico', 'Tu mascota ha evolucionado a Raptor Joven.', 'Más rápido, más ágil y con el doble de hambre por las aventuras.'),
        'evo_mitico': ('Rey del Cretácico', 'Tu dino ha evolucionado a T-Rex Alfa.', 'Ruge tan fuerte que tiembla la barra de tareas. El verdadero rey ha llegado.'),
        'evo_divino': ('Ascensión Prehistórica', 'Tamagtrex ha alcanzado su evolución definitiva de T-Rex Supremo.', 'Ha pasado de pequeño Tamagotchi a coloso inmortal del escritorio.'),
        'expedicion_1': ('Primer Descenso Jurásico', 'Tu T-Rex ha vuelto de su primera expedición.', 'Ha bajado, ha rugido a todo el mundo y ha vuelto con botín. Mejor que tu lunes.'),
        'expedicion_10': ('Explorador del Abismo', 'Tu T-Rex ha completado 10 expediciones.', 'Ya tiene club de fans entre los fósiles de la mazmorra.'),
        'expedicion_50': ('Veterano del Cretácico', 'Tu T-Rex ha completado 50 expediciones.', 'Se conoce cada gruta de la mazmorra mejor que tu carpeta de Descargas.'),
        'expedicion_fallida': ('Rescate Prehistórico', 'Una expedición salió mal y el T-Rex volvió herido.', 'Tropezar es parte del camino. Toca curarle las escamas y volver más fuerte.'),
        'piso_5': ('Bajando al Subsuelo', 'Tu T-Rex ha alcanzado el piso 5 de la Mazmorra.', 'Cinco pisos bajo tierra. Ya ni llega la señal del meteorito.'),
        'piso_10': ('Cazador de Profundidades', 'Tu T-Rex ha llegado al piso 10 de la Mazmorra.', 'Diez pisos abajo, hasta los jefes se apartan cuando oyen sus pisadas.'),
        'piso_18': ('El Último Piso', 'Tu T-Rex ha alcanzado el piso 18 de la Mazmorra.', 'Has tocado el fondo legendario del abismo jurásico.'),
        'jefe_1': ('Jefe Derrotado', 'Tu T-Rex ha vencido a un jefe semanal.', 'Barra de vida a cero, música chiptune épica y lluvia de monedas.'),
        'jefe_5': ('Terror de los Jefes', 'Tu T-Rex ha vencido a 5 jefes semanales.', 'Los jefes ya tienen un grupo secreto para avisarse cuando baja tu dino.'),
        'compra_1': ('Cliente Jurásico', 'Has comprado tu primer objeto en la tienda del T-Rex.', 'Primera compra hecha. ¡Invierte con cabeza en equipo y comida!'),
        'shiny': ('¡Un T-Rex Variocolor!', 'Tu T-Rex se ha vuelto shiny (1 entre 500).', 'Escamas únicas rarísimas. Haz captura de pantalla como recuerdo eterno.'),
        'rutina_completa': ('Rutina Prehistórica', 'Has visto al T-Rex desperezarse, merendar y descansar el mismo día.', 'Un día entero de vida jurásica compartida en tu escritorio.'),
        'travesura_1': ('Primera Travesura Dino', 'El T-Rex te ha gastado su primera broma en pantalla.', 'No te enfades: sus bracitos cortos no llegan para arreglarlo solo.'),
        'travesura_10': ('Cuidador de Parque Jurásico', 'Has limpiado 10 travesuras de la pantalla.', 'Diez veces recogiendo desastres de T-Rex. Eres prácticamente John Hammond.'),
        'mimico_1': ('Trampa Fósil', 'Has jugado a ¿Trampa o Tesoro? con el T-Rex.', 'Abrir reliquias al azar con colmillos cerca: pura adrenalina retro.'),
        'mimico_mordido': ('¡Mordisco de Fósil!', 'Has caído en una trampa en ¿Trampa o Tesoro?', '¡Tenía pinchos! Todo T-Rex aprende a golpe de susto.'),
        'mimico_racha': ('Olfato de Saqueador', 'Has acertado 5 reliquias fósiles seguidas sin fallar.', 'Ni un fallo seguido: tienes radar jurásico de tesoros.'),
        'simon_1': ('Simón Dice: ¡Ruge!', 'Has jugado a Simón dice con tu T-Rex.', 'Memoria pixelada a prueba de dinosaurios.'),
        'nota_1': ('Guárdame Este Fósil', 'Le has pedido al T-Rex que te guarde una nota.', 'Tus recordatorios quedan custodiados por un T-Rex de guardia.'),
        'nota_recordada': ('Memoria Jurásica', 'Tamagtrex te ha recordado una nota a tiempo.', 'Aviso entregado. Si se te olvida ahora, ya no culpes al dinosaurio.'),
        'f11': ('Pantalla Completa', 'Has puesto una ventana a pantalla completa con F11.', 'Sin distracciones... salvo un T-Rex vigilando desde la esquina.'),
        'parche': ('Parche Jurásico', 'Has actualizado TamaGT-rex a una versión nueva.', 'Más mejoras, más logros y la misma hambre prehistórica.'),
        'vaquero': ('Hasta Mañana, T-Rex', 'Has cerrado Tamagtrex.', 'El dinosaurio se echa a dormir entre tus archivos hasta tu regreso.'),
        'evento_navidad': ('Navidad en el Cretácico', 'Has pasado tiempo con tu T-Rex en Navidad.', 'Regalos bajo el árbol y escamas festivas en el monitor.'),
        'halloween': ('Truco o Rugido', 'Has estado con tu T-Rex en Halloween.', 'Noche de calabazas, sustos retro y mordiscos amistosos.'),
        'san_valentin': ('Cita Prehistórica', 'Has pasado San Valentín acompañado por tu T-Rex.', 'No hay mejor compañía gamer que un T-Rex leal junto al cursor.'),
        'cumple': ('Cumpleaños Jurásico', 'Has celebrado el cumpleaños de Tamagtrex.', 'Otro año sumando teclas, píxeles y recuerdos jurásicos.'),
        'cinco_amigos': ('Manada de Exploradores', 'Has comparado tu tarjeta de T-Rex con 5 amigos distintos.', 'Cinco entrenadores de dinosaurios compartiendo códigos y duelos.'),
        'ajustes': ('Panel de Ajustes', 'Has abierto los ajustes de TamaGT-rex.', 'Lo primero que hace todo jugador: revisar tamaño, audio y versión.'),
        'gigante': ('T-Rex Colosal', 'Has puesto al T-Rex al tamaño máximo.', 'Ahora domina todo el monitor. Los iconos de escritorio tiemblan a su paso.'),
        'mini': ('Mini T-Rex de Bolsillo', 'Has puesto al T-Rex al tamaño mínimo.', 'Chiquitito como un píxel rebelde, pero sigue rugiendo igual de fuerte.'),
        'exportar': ('Fósil de Respaldo', 'Has exportado la partida de Tamagtrex.', 'Partida a salvo en un archivo. Como guardar en la Memory Card antes del jefe.'),
        'importar': ('Viaje Temporal', 'Has importado una partida de Tamagtrex.', 'Tu T-Rex ha cruzado de un PC a otro en formato JSON jurásico.'),
        'cromo_holo': ('Cromo T-Rex Holográfico', 'Has conseguido el cromo holográfico legendario.', 'Probabilidad mínima y brillo total. Joya del álbum.'),
        'pesca_cero': ('Día Sin Capturas', 'Has terminado una sesión de pesca sin pescar nada.', 'Ni un pez pixelado picó. El T-Rex culpa a la marea del escritorio.'),
        'ahorcado_1': ('Ahorcado Jurásico', 'Has ganado una partida al ahorcado friki.', 'Has salvado el cuello con cultura gamer pura.'),
        'ahorcado_perfecto': ('Sabio del Píxel', 'Has ganado al ahorcado sin fallar ninguna letra.', 'Ni un solo error. Tu T-Rex aplaude con sus bracitos cortos.'),
        'taller_1': ('Artesano del Cretácico', 'Has fabricado tu primer objeto en el Taller.', 'A base de garras, chispas y fósiles has forjado equipo nuevo.'),
        'obra_maestra': ('Obra Maestra Jurásica', 'Has forjado una pieza de calidad «Obra maestra».', 'Reluciente, equilibrada y digna de un rey dinosaurio.'),
        'fallo_critico': ('¡Se Comió el Material!', 'El T-Rex se ha merendado un material mientras forjabas.', 'Parecía carne curada y no pudo contener el bocado.'),
        'refinado_diente': ('Colmillo Ancestral', 'Has refinado cristal hasta obtener un Colmillo de T-Rex.', 'Filo prehistórico puro salido del crisol del taller.'),
        'caca_100': ('Limpiador del Parque', 'Has limpiado 100 regalitos del T-Rex.', 'Cien limpiezas. El escritorio reluce gracias a tu dedicación.'),
        'caca_dorada': ('Fósil Dorado', 'Has limpiado una pieza dorada muy rara.', 'Brilla como el oro del Cretácico. Suerte asegurada.'),
        'enfermo_1': ('T-Rex Resfriado', 'Tu T-Rex se ha puesto malito.', 'Verde de verdad y estornudando en 8 bits. Dale medicina y mimos.'),
        'curado': ('Doctor Jurásico', 'Has curado a tu T-Rex.', 'Medicina, descanso y un par de galletas: como nuevo.'),
        'escoba': ('Limpieza Automática', 'Has usado la Escoba de bits.', 'Barre todo al instante mientras el T-Rex la mira con recelo.'),
        'mudo': ('Modo Silencio Jurásico', 'Has bajado la charla del T-Rex al mínimo.', 'No dirá nada... pero te juzgará en silencio desde la esquina.'),
        'estornudo': ('¡Salud, Dino!', 'Has escrito SALUD cuando tu T-Rex estornudó.', 'Tu dinosaurio agradece los buenos modales tras su estornudo sísmico.'),
        'cursor_comido': ('¿Dónde Está Mi Puntero?', 'El T-Rex se ha tragado tu cursor.', 'Te lo devolvió entero tras comprobar que no sabía a carne.'),
        'perseguido': ('Persecución Jurásica', 'Tu T-Rex ha perseguido al puntero por toda la pantalla.', 'Como en la escena del jeep, pero persiguiendo tu flechita.'),
        'jugon': ('Dino Gamer', 'Has pillado al T-Rex jugando a su consola retro.', '«Solo una vida más», dice siempre antes de volver a patrullar.'),
        'desconfiado': ('T-Rex Desconfiado', 'Has arrastrado tanto al T-Rex que ahora recela de ti.', 'Déjale descansar tranquilo en la barra de tareas para recuperar su confianza.'),
        'mejores_amigos': ('Manada Inseparable', 'Tu T-Rex siente un cariño máximo por ti.', 'Vínculo inquebrantable entre humano y dinosaurio de escritorio.'),
        'huida': ('Retirada Táctica', 'El T-Rex ha huido asustado de tu cursor.', 'Hasta los depredadores de 65 millones de años se asustan de un clic nervioso.'),
        'minijuego': ('Caza en Pantalla', 'Has jugado al minijuego de atrapar botín por primera vez.', 'Reflejos rápidos para alimentar el almacén del T-Rex.'),
        'minijuego_perfecto': ('Cazador Perfecto', 'Has atrapado los 15 premios seguidos en una partida.', 'Ni uno se escapó. Velocidad de velociraptor en tu ratón.'),
        'minijuego_cero': ('Día Negado', 'Has acabado una partida sin atrapar ningún premio.', 'Cero de quince. ¡La próxima vez activa el turbo!'),
        'minijuego_10': ('Maestro del Botín Aéreo', 'Has jugado 10 partidas al minijuego clásico.', 'Diez rondas cazando tesoros en caída libre junto al T-Rex.'),
        'postura_sigilo': ('Sigilo Jurásico', 'Has enviado al T-Rex de expedición en modo sigiloso.', 'Siete toneladas caminando de puntillas por la mazmorra. Casi silencioso.'),
        'postura_agresivo': ('Furia del T-Rex', 'Has enviado al T-Rex de expedición en modo agresivo.', 'Ha entrado rugiendo. Las puertas de piedra salieron volando.'),
        'postura_codicioso': ('Cazatesoros Jurásico', 'Has enviado al T-Rex de expedición en modo codicioso.', 'Ojos brillantes y garras listas para no dejar ni una moneda atrás.'),
        'equipo_1': ('Equipado Para Cazar', 'Has equipado su primera pieza de combate al T-Rex.', 'Con armas y armadura jurásica ya nadie se ríe de sus bracitos.'),
        'equipo_completo': ('Arsenal Completo', 'El T-Rex lleva sus ranuras de combate equipadas a la vez.', 'Armado hasta los dientes prehistóricos y listo para cualquier jefe.'),
        'audiencia_1k': ('Público Jurásico', 'Las hazañas de tu T-Rex reunieron 1.000 espectadores.', 'Mil fans viendo cazar a un dinosaurio pixelado en directo.'),
        'audiencia_50k': ('Estrella Cretácica', 'Tu T-Rex reunió 50.000 espectadores.', 'Todo el reino habla de sus combates y su estilo en pantalla.'),
        'audiencia_1m': ('Leyenda del Streaming', 'Tu T-Rex alcanzó un millón de espectadores.', 'Un millón de ojos siguiendo cada rugido y cada golpe crítico.'),
        'bestiario_10': ('Zoólogo Jurásico', 'Has registrado 10 criaturas en el Bestiario.', 'Tu T-Rex las analiza, las anota y luego decide si merendárselas.'),
        'herido': ('Herida de Guerra', 'El T-Rex ha vuelto herido de una expedición.', 'Una tirita sobre las escamas y listo para contar la hazaña.'),
        'enfermeria': ('Cuidados de Urgencia', 'Has curado al T-Rex antes de tiempo.', 'Enfermería jurásica exprés para volver cuanto antes al combate.'),
        'zona_segura': ('Campamento Seguro', 'Tu T-Rex llegó a su primera zona de descanso.', 'Hoguera encendida, té caliente y cero monstruos alrededor.'),
        'jefe_final': ('Campeón del Abismo', 'Tu T-Rex ha derrotado al Administrador del Abismo.', 'Ha vencido al gran jefe de la mazmorra y rugido en su trono.'),
        'prestigio_1': ('Renacimiento Jurásico', 'Has hecho Prestigio: tu T-Rex reinicia más poderoso.', 'Vuelta al piso 1 con aura de veterano y más fuerza base.'),
        'banco_1': ('Cámara Fósil', 'Has abierto una cuenta en el Banco del Sistema.', 'Tus monedas quedan guardadas bajo vigilancia jurásica.'),
        'banco_10k': ('Magnate del Cretácico', 'Has acumulado 10.000 monedas en el banco.', 'Tu T-Rex ya nada entre montañas de oro como un dragón prehistórico.'),
        'pack_1': ('Nueva Voz Dino', 'Has comprado tu primer pack de frases.', 'Tu T-Rex ha ampliado vocabulario entre rugidos y referencias.'),
        'pack_todos': ('Maestro de las Voces', 'Has comprado todos los packs de frases.', 'Pirata, anime, épico y funcionario: el T-Rex más expresivo de Windows.'),
    }

    logros_list = getattr(logros, 'LOGROS', None)
    if isinstance(logros_list, list):
        new_items = []
        for item in logros_list:
            lid = item[0]
            if lid in trex_logros:
                t, d, f = trex_logros[lid]
                new_items.append((lid, item[1], t, d, f))
            else:
                cleaned = tuple(
                    x.replace('Mordisquitos', 'Tamagtrex').replace('un cofre', 'un T-Rex')
                    if isinstance(x, str) else x
                    for x in item
                )
                new_items.append(cleaned)
        logros_list[:] = new_items
        if isinstance(g.get('LOGROS'), list) and g['LOGROS'] is not logros_list:
            g['LOGROS'][:] = new_items




def _proc_path_cached(hwnd, cache, kernel32, user32):
    """Return lowercased full executable path for `hwnd` with caching to save CPU on low-end PCs."""
    if not hwnd:
        return ''
    if hwnd in cache:
        return cache[hwnd]
    if len(cache) > 128:
        cache.clear()
    path_s = ''
    try:
        pid = wt.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if pid.value:
            h = kernel32.OpenProcess(0x1000, False, pid.value)
            if h:
                try:
                    buf = ctypes.create_unicode_buffer(520)
                    sz = wt.DWORD(520)
                    if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(sz)):
                        path_s = buf.value.lower()
                finally:
                    kernel32.CloseHandle(h)
    except Exception:
        pass
    cache[hwnd] = path_s
    return path_s


def install(g):
    """Install all Tamagtrex systems, theme, games, Story Mode, achievements, and optimizations."""
    if g.get('_tamagtrex_installed'):
        return
    g['_tamagtrex_installed'] = True

    data_dir = os.path.join(os.environ.get('APPDATA') or os.path.expanduser('~'), 'Tamagtrex')
    os.makedirs(data_dir, exist_ok=True)
    g['APP'] = 'Tamagtrex'
    g['VERSION'] = 'V2.1.0'
    g['UPDATE_REPO'] = 'laretrocueva/TamaGT-Rex'
    g['DATA_DIR'] = data_dir
    g['SAVE_FILE'] = os.path.join(data_dir, 'partida.json')
    g['LOG_FILE'] = os.path.join(data_dir, 'errores.log')
    g['XP_CURVE'] = 120  # Slower, rewarding level-up curve (4x gentler than original 30)

    _configure_modules(g)

    juegos = g['juegos']
    new_game_classes = tamagtrex_games.build_games(juegos)
    new_game_classes['rpg'] = tamagtrex_rpg.build_rpg_class(juegos)
    new_game_classes['rpg_zelda'] = tamagtrex_rpg_zelda.build_zelda_class(juegos)
    new_game_classes['rpg_undertale'] = tamagtrex_rpg_undertale.build_undertale_class(juegos)
    new_game_classes['rpg_tactics'] = tamagtrex_rpg_tactics.build_tactics_class(juegos)
    for k, cls in new_game_classes.items():
        setattr(juegos, cls.__name__, cls)

    mazmorra = g['mazmorra']
    mejoras = g['mejoras']
    taller = g['taller']
    album = g['album']
    STAGES = g['STAGES']
    BOTIN = g['BOTIN']
    NIVELES = g['NIVELES']
    level_from_xp = g['level_from_xp']
    stage_for_level = g['stage_for_level']
    tk_mod = g['tk']
    cur_theme = dict(tamagtrex_fx.get_theme(tamagtrex_fx.DEFAULT_THEME))

    def _apply_theme(theme_id):
        t = tamagtrex_fx.get_theme(theme_id)
        cur_theme.clear()
        cur_theme.update(t)
        g['BG'] = t['bg']
        g['BG2'] = t['bg2']
        g['FG'] = t['fg']
        g['DIM'] = t['dim']
        g['GOLD'] = t['gold']
        g['RED'] = t['red']
        return t

    BG, BG2, FG, DIM, GOLD, RED, FONT, fmt = (
        g['BG'], g['BG2'], g['FG'], g['DIM'], g['GOLD'], g['RED'], g['FONT'], g['fmt']
    )

    # --- State defaults & loader ---
    orig_default_state = g['default_state']
    orig_load_state = g['load_state']

    def patched_default_state():
        st = orig_default_state()
        st['monedas'] = 500
        st['higiene'] = 100.0
        st['xp_boost_fin'] = 0.0
        st['tema'] = tamagtrex_fx.DEFAULT_THEME
        st['atributos'] = {k: 0 for k in ATRIBUTOS_DEF}
        st['raids_ganadas'] = 0
        st['raid_activa'] = None
        st['raid_helper'] = None
        st['ultima_raid'] = None
        st['historia_cap'] = 0
        st['historia_activa'] = None
        st['ultima_historia'] = None
        st['ultimo_duelo'] = None
        st['rpg'] = None
        st['rpg_zelda'] = None
        st['rpg_undertale'] = None
        st['rpg_tactics'] = None
        st['record_rpg_bosses'] = 0
        st['record_rpg_dex'] = 1
        st['record_rpg_zelda'] = 0
        st['record_rpg_undertale'] = 0
        st['record_rpg_tactics'] = 0
        st['update_repo'] = 'laretrocueva/TamaGT-Rex'
        for _, _, _, rkey, _ in tamagtrex_games.GAME_CARDS:
            st[rkey] = 0
        return st

    def patched_load_state():
        st = orig_load_state()
        st['higiene'] = max(0.0, min(100.0, float(st.get('higiene', 100.0) if st.get('higiene') is not None else 100.0)))
        st['xp_boost_fin'] = max(0.0, float(st.get('xp_boost_fin', 0.0) or 0.0))
        st['tema'] = str(st.get('tema', tamagtrex_fx.DEFAULT_THEME) or tamagtrex_fx.DEFAULT_THEME)
        if st['tema'] not in tamagtrex_fx.THEMES:
            st['tema'] = tamagtrex_fx.DEFAULT_THEME
        _apply_theme(st['tema'])
        st['update_repo'] = str(st.get('update_repo', '') or '').strip()
        if not st['update_repo'] or 'mrnat87/mordisquitos' in st['update_repo'].lower():
            st['update_repo'] = 'laretrocueva/TamaGT-Rex'
        g['UPDATE_REPO'] = st['update_repo']
        attrs = st.get('atributos')
        if not isinstance(attrs, dict):
            attrs = {}
        for k in ATRIBUTOS_DEF:
            attrs[k] = max(0, int(attrs.get(k, 0) or 0))
        st['atributos'] = attrs
        if not isinstance(st.get('raid_helper'), dict):
            st['raid_helper'] = generate_random_helper(level_from_xp(st.get('xp', 0)))
        st['record_rpg_bosses'] = int(st.get('record_rpg_bosses', 0) or 0)
        st['record_rpg_dex'] = max(1, int(st.get('record_rpg_dex', 1) or 1))
        for rk in ('record_rpg_zelda', 'record_rpg_undertale', 'record_rpg_tactics'):
            st[rk] = int(st.get(rk, 0) or 0)
        return st

    g['default_state'] = patched_default_state
    g['load_state'] = patched_load_state

    # --- Pet class patches ---
    Pet = g['Mordisquitos']
    orig_build_pet = Pet._build_pet
    orig_away = Pet.away
    orig_animate_frame = Pet._animate_frame
    orig_poll = Pet._poll
    orig_foreground = Pet._foreground
    orig_combat_stats = Pet.combat_stats
    orig_add_coins = Pet.add_coins
    orig_exp_tick = Pet._expedition_tick
    orig_finish_exp = Pet._finish_expedition
    orig_bank_tick = Pet._bank_tick
    orig_buy_talent = Pet.buy_talent
    orig_buy = Pet.buy
    orig_start_win_game = Pet.start_window_game
    orig_update_tip = getattr(Pet, '_update_tip', None)
    orig_eat = getattr(Pet, '_eat', None)
    orig_feed = getattr(Pet, 'feed', None)
    orig_release = getattr(Pet, '_release', None)
    orig_clean_caca = getattr(Pet, 'clean_caca', None)
    orig_clean_all = getattr(Pet, 'clean_all', None)
    orig_cure = getattr(Pet, 'cure', None)
    orig_hide = getattr(Pet, 'hide', None)
    orig_set_alias = getattr(Pet, 'set_alias', None)
    orig_set_scale = getattr(Pet, 'set_scale', None)
    orig_set_charla = getattr(Pet, 'set_charla', None)
    orig_prank = getattr(Pet, 'prank', None)
    orig_add_note = getattr(Pet, 'add_note', None)
    orig_toggle_walk = getattr(Pet, '_toggle_walk', None)
    orig_fish_end = getattr(Pet, '_fish_end', None)
    orig_equip_combat = getattr(Pet, 'equip_combat', None)
    orig_eat_cursor = getattr(Pet, '_eat_cursor', None)
    orig_hunter_card = getattr(Pet, 'hunter_card', None)

    amigos_mod = g.get('amigos')
    if amigos_mod is None:
        try:
            import amigos as amigos_mod
        except Exception:
            amigos_mod = None
    if amigos_mod is not None and not getattr(amigos_mod, '_tamag_duel_wrapped', False):
        import base64 as _b64
        import json as _json
        import zlib as _zlib
        amigos_mod._tamag_duel_wrapped = True
        orig_read_code = amigos_mod.read_code

        def patched_read_code(code):
            res = orig_read_code(code)
            try:
                raw = ''.join(str(code).split())
                pref = getattr(amigos_mod, 'PREFIX', 'MORD1-')
                if raw.startswith(pref):
                    b64s = raw[len(pref):]
                    pad = '=' * (-len(b64s) % 4)
                    blob = _b64.urlsafe_b64decode(b64s + pad)
                    payload = _json.loads(_zlib.decompress(blob[:-4]).decode('utf-8'))
                    if isinstance(payload, dict):
                        for ck in ('atk', 'df', 'hp', 'fer', 'agi', 'sue'):
                            if ck in payload:
                                res[ck] = max(0, min(99999, int(payload[ck])))
            except Exception:
                pass
            return res

        amigos_mod.read_code = patched_read_code

    # Low-end PC optimization: reduce CPU wakeups across animation & ticks
    def optimized_animate(self):
        t = time.time()
        dt = min(0.2, t - self.last_anim)
        self.last_anim = t
        if self.state.get('oculto'):
            self.root.after(450, self._animate)
            return
        try:
            self._move(t, dt)
            self._hover_check(t)
            self._animate_frame(t)
        except Exception:
            g['log_error'](traceback.format_exc())
        self.root.after(450 if self.away() else 110, self._animate)

    Pet._animate = optimized_animate

    # Patch _tick_fast LOAD_SMALL_INT 150 -> 220 at exact dis instruction offset
    co_fast = Pet._tick_fast.__code__
    cb_fast = bytearray(co_fast.co_code)
    for instr in dis.get_instructions(co_fast):
        if instr.opname == 'LOAD_SMALL_INT' and instr.argval == 150:
            cb_fast[instr.offset + 1] = 220
    Pet._tick_fast.__code__ = co_fast.replace(co_code=bytes(cb_fast))

    # Patch _tick_slow co_consts 1000 -> 1500
    co_slow = Pet._tick_slow.__code__
    Pet._tick_slow.__code__ = co_slow.replace(
        co_consts=tuple(1500 if (isinstance(x, int) and x == 1000) else x for x in co_slow.co_consts)
    )

    def patched_build_pet(self):
        orig_build_pet(self)
        self.root.title('Tamagtrex')
        self._fg_path_cache = {}
        self._pc_game_last_t = time.time()
        self._hig_last_t = time.time()
        self._ach_tick_t = time.time()
        try:
            wa = getattr(self, 'wa', None)
            if wa and len(wa) == 4:
                x0, y0, x1, y1 = wa
                cx = float(getattr(self, 'x', x0 + 120))
                cy = float(getattr(self, 'y', y1 - 80))
                if cx < x0 or cx > x1 - 40 or cy < y0 or cy > y1 - 40:
                    self.x = max(x0 + 40, min(x1 - 120, cx))
                    self.y = max(y0 + 40, min(y1 - 80, self._floor_y() if hasattr(self, '_floor_y') else cy))
                    if isinstance(self.state, dict):
                        self.state['pos'] = [int(self.x), int(self.y)]
                        self.state['oculto'] = False
                    if hasattr(self, '_apply_pos'):
                        self._apply_pos()
            if not (isinstance(self.state, dict) and self.state.get('oculto')):
                self.root.deiconify()
                self.root.lift()
            if self.away():
                self._draw_fuji()
        except Exception:
            pass
        try:
            menu = getattr(self, 'menu', None)
            if menu is not None:
                menu.insert_command(2, label='🛁  Bañar a Tamagtrex', command=self.wash_dino)
                menu.insert_command(3, label='🧼  Ducha interactiva (frotar)', command=self.start_interactive_shower)
                menu.insert_command(4, label='🪥  Cepillar escamas', command=self.brush_dino)
                menu.insert_command(5, label='🌋  Baño de barro jurásico', command=self.mud_bath)
                menu.insert_command(6, label='🦴  Lanzar hueso', command=lambda: self.throw_toy('hueso'))
                menu.insert_command(7, label='⚽  Lanzar pelota', command=lambda: self.throw_toy('pelota'))
                menu.insert_command(8, label='☄  Evento sorpresa ahora', command=self.trigger_surprise_event)
                menu.insert_command(9, label='📖  Modo Historia', command=lambda: self.open_panel('historia'))
                menu.insert_command(10, label='⚔  Modo Duelo (1v1 / 2v2)', command=self.open_duelo)
                menu.insert_command(11, label='🌌  RPG: Crónicas de Sauria', command=lambda: self.start_window_game('rpg'))
                menu.insert_command(12, label='🗡  RPG: La Leyenda de Sauria', command=lambda: self.start_window_game('rpg_zelda'))
                menu.insert_command(13, label='💀  RPG: Sauria-Tale', command=lambda: self.start_window_game('rpg_undertale'))
                menu.insert_command(14, label='🛡  RPG: T-Rex Emblem', command=lambda: self.start_window_game('rpg_tactics'))
        except Exception:
            pass

    def start_interactive_shower(self):
        return tamagtrex_fx.start_shower_mode(tk_mod, self)

    def throw_toy(self, kind='hueso'):
        return tamagtrex_fx.launch_desktop_toy(tk_mod, self, kind=kind)

    def trigger_surprise_event(self):
        return tamagtrex_fx.spawn_surprise_event(tk_mod, self, g.get('taller'), cur_theme)

    def set_theme(self, theme_id):
        t = _apply_theme(theme_id)
        if isinstance(self.state, dict):
            self.state['tema'] = theme_id if theme_id in tamagtrex_fx.THEMES else tamagtrex_fx.DEFAULT_THEME
        self.snd.play('pop')
        self.say(f"🎨 Tema aplicado: {t['label']}", 4)
        p = getattr(self, 'panel', None)
        if p is not None and hasattr(p, 'refresh'):
            p.refresh(now=True)
        else:
            self._refresh_panel()

    def _decay_hygiene(self, amount):
        vit = int(self.state.get('atributos', {}).get('vitalidad', 0) or 0)
        factor = max(0.35, 1.0 - 0.03 * vit)
        cur = float(self.state.get('higiene', 100.0))
        self.state['higiene'] = max(0.0, round(cur - float(amount) * factor, 2))

    def _do_hygiene(self, kind, gain, xp_gain, msg):
        st = self.state
        prev = float(st.get('higiene', 100.0))
        st['higiene'] = min(100.0, round(prev + gain, 2))
        if prev < 20.0:
            self.unlock('exp_hig_sucio')
        if prev < 70.0 and (time.time() - getattr(self, '_last_adv_end', 0)) < 1800:
            self.unlock('exp_hig_post_exp')
        if st['higiene'] >= 100.0:
            self.unlock('exp_hig_100')
        if kind == 'bano':
            self.stats['banos_dados'] += 1
        elif kind == 'cepillo':
            self.stats['cepillados'] += 1
        elif kind == 'barro':
            self.stats['banos_barro'] += 1
        if xp_gain > 0:
            self.add_xp(xp_gain)
        try:
            self._mood('carino', 2)
        except Exception:
            pass
        self.happy_until = time.time() + 3.0
        self.snd.play('reto' if kind == 'barro' else 'pop')
        self.say(msg, 5)
        self._check_new_achievements()
        self._refresh_panel()
        return True

    def wash_dino(self):
        return self._do_hygiene('bano', 45.0, 5, '🛁 ¡Qué ducha más refrescante! Higiene al máximo.')

    def brush_dino(self):
        return self._do_hygiene('cepillo', 28.0, 4, '🪥 ¡Escamas brillantes! Se nota el cuidado.')

    def mud_bath(self):
        return self._do_hygiene('barro', 38.0, 15, '🌋 ¡Baño de barro cretácico! (+15 XP y piel nueva).')

    def patched_update_tip(self):
        if orig_update_tip:
            orig_update_tip(self)
        try:
            if hasattr(self, 'tray') and hasattr(self.tray, 'tooltip'):
                hig = int(round(self.state.get('higiene', 100.0)))
                self.tray.tooltip = f'{self.tray.tooltip} · Higiene {hig} %'
        except Exception:
            pass

    _FUJI_ART = [
        '......RRR.............',
        '.....RRRRR............',
        '.....RRRRR...KKK......',
        '......RRR...KWWWK.....',
        '...........KWWWWCK....',
        '..........KWWWCCWCK...',
        '.........KWWCCWWCCWK..',
        '........KMMCWCCWWMMMK.',
        '.......KMMMMMWWMMMMMDK',
        '......KMMMMMMMMMMMMDDK',
        '.....KMMMMMDDMMMMMDDDK',
        '....KMMMMDDDDDMMMDDDDK',
        '...KGGMMMDDDDDDDDDDGGK',
        '..KGGGGggMMMMDDDDggGGK',
        '.KEEEEEGGGGggggGGGGEEK',
        '.KKKKKKKKKKKKKKKKKKKKK',
    ]
    _FUJI_PAL = {
        'K': '#101812', 'W': '#f5f9ff', 'C': '#b8cde8', 'R': '#ff6b57',
        'M': '#2b4434', 'D': '#192920', 'G': '#28c755', 'g': '#174d28', 'E': '#4cff7a',
    }

    def _draw_fuji(self):
        st = self.state
        act = st.get('historia_activa') or st.get('raid_activa') or st.get('expedicion')
        if not isinstance(act, dict):
            return
        now = time.time()
        fin = float(act.get('fin', 0) or 0)
        hora = datetime.datetime.fromtimestamp(fin).strftime('%H:%M') if fin > 0 else '--:--'
        tag = 'HIST' if st.get('historia_activa') else ('RAID' if st.get('raid_activa') else 'EXP')
        s_px = max(2, int(g.get('S', 3) or 3))
        w_tick = int(now * 2) % 8
        key = ('fuji', tag, hora, s_px, w_tick)
        if getattr(self, 'last_frame_key', None) == key:
            return
        self.last_frame_key = key
        cv = getattr(self, 'cv', None)
        if cv is None:
            return
        cw = int(g.get('CW', 160) or 160)
        ch = int(g.get('CH', 160) or 160)
        cv.delete('all')
        tamagtrex_fx.draw_fuji_weather(cv, s_px, cw, ch, now)
        w_art = len(_FUJI_ART[0]) * s_px
        h_art = len(_FUJI_ART) * s_px
        x0 = (cw - w_art) // 2
        y0 = max(2, ch - h_art - max(10, s_px * 3))
        if hasattr(self, '_blit'):
            self._blit(_FUJI_ART, x0, y0, _FUJI_PAL, s_px)
        else:
            for r_i, row in enumerate(_FUJI_ART):
                for c_i, ch_p in enumerate(row):
                    if ch_p in _FUJI_PAL:
                        px = x0 + c_i * s_px
                        py = y0 + r_i * s_px
                        cv.create_rectangle(px, py, px + s_px, py + s_px, fill=_FUJI_PAL[ch_p], width=0)
        font_sz = max(7, min(11, int(s_px * 2.1)))
        cv.create_text(cw // 2, y0 + h_art + max(6, s_px * 2), text=f'🗻 {tag} {hora}', fill=cur_theme['accent'], font=(FONT, font_sz, 'bold'))

    orig_draw_pet = getattr(Pet, '_draw', None)

    def patched_draw_pet(self, *a, **kw):
        res = orig_draw_pet(self, *a, **kw) if orig_draw_pet else None
        try:
            cv = getattr(self, 'cv', None)
            if cv is not None and not self.away():
                hop = kw.get('hop', a[1] if len(a) > 1 else 0)
                tamagtrex_fx.draw_dino_overlays(cv, self, g.get('S', 3), g.get('CW', 160), g.get('CH', 160), hop, time.time())
        except Exception:
            pass
        return res

    def patched_animate_frame(self, t):
        if self.away():
            self._draw_fuji()
            return
        now = time.time()
        st = self.state if isinstance(self.state, dict) else {}
        fx_active = (
            now < float(getattr(self, '_shower_until', 0.0) or 0.0)
            or now < float(st.get('xp_boost_fin', 0.0) or 0.0)
            or tamagtrex_fx.is_music_window(getattr(self, 'focus_exe', ''), getattr(self, '_last_fg_title', ''))
            or (int(now // 900) % 4) == 2
        )
        if fx_active and int(now * 4) != getattr(self, '_last_fx_tick', -1):
            self._last_fx_tick = int(now * 4)
            self.last_frame_key = None
        return orig_animate_frame(self, t)

    def patched_away(self):
        return orig_away(self) or bool(self.state.get('raid_activa')) or bool(self.state.get('historia_activa'))

    def patched_add_xp(self, amount):
        if amount > 0:
            if self.sick():
                amount = max(1, amount // 2)
            if not getattr(self, '_skip_xp_boost', False):
                if time.time() < float(self.state.get('xp_boost_fin', 0.0) or 0.0):
                    amount = max(1, int(round(amount * 1.60)))
        old_lv = level_from_xp(self.state['xp'])
        self.state['xp'] = max(0, self.state['xp'] + amount)
        lv = level_from_xp(self.state['xp'])
        for _ in range(max(0, lv - old_lv)):
            if not self.state.get('shiny') and random.random() < 0.002:
                self._make_shiny()
        if lv >= 15:
            self.unlock('solo_leveling')
        new = stage_for_level(lv)
        old = self.state.get('etapa', 0)
        if new > old:
            self.state['etapa'] = new
            self.evolve_from = old
            self.evolve_until = time.time() + 3.2
            self.snd.play('evolucion')
            self.info(
                '¿Qué? ¡Tamagtrex está evolucionando!',
                f'Ahora es un {STAGES[new][1]}. Sus rugidos y mordiscos son más fuertes.',
                THEME_ACCENT,
                9,
            )
            for s_idx in range(old + 1, new + 1):
                aid = EVO_LOGRO_MAP.get(s_idx)
                if aid:
                    self.unlock(aid)

    def _is_pc_game(self, hwnd, exe_l, title_l):
        if not exe_l or exe_l in _NON_GAME_FULLSCREEN:
            return False
        if any(tok in exe_l for tok in _GAME_EXE_TOKENS):
            return True
        if exe_l == 'javaw.exe' and 'minecraft' in title_l:
            return True
        cache = getattr(self, '_fg_path_cache', {})
        full_path = _proc_path_cached(hwnd, cache, g.get('kernel32'), g.get('user32'))
        self._fg_path_cache = cache
        if any(tok in full_path for tok in _GAME_PATH_TOKENS):
            return True
        try:
            if self._fullscreen(hwnd) and exe_l not in _NON_GAME_FULLSCREEN:
                return True
        except Exception:
            pass
        return False

    def _check_pc_app_achievements(self, exe, title, hwnd):
        exe_l = (exe or '').lower()
        title_l = (title or '').lower()
        if 'steam' in exe_l or exe_l == 'steam.exe' or 'steam' in title_l:
            self.unlock('exp_steam')
        if any(tok in exe_l for tok in ('xbox', 'gamebar', 'gamingservices')) or 'xbox' in title_l:
            self.unlock('exp_xbox')
        unl = self.state.get('unlocked', ())
        if 'exp_steam' in unl and 'exp_xbox' in unl:
            self.unlock('exp_steam_xbox_combo')
        if any(tok in exe_l for tok in ('discord',)):
            self.unlock('exp_app_discord')
        if any(tok in exe_l for tok in ('spotify', 'music', 'vlc', 'foobar')):
            self.unlock('exp_app_spotify')
        if any(tok in exe_l for tok in ('code.exe', 'devenv.exe', 'pycharm', 'cursor.exe', 'windsurf')):
            self.unlock('exp_app_vscode')
        if any(tok in exe_l for tok in ('epicgames', 'battle.net', 'riotclient', 'galaxyclient')):
            self.unlock('exp_app_epic')
        if any(tok in exe_l for tok in ('obs64', 'obs32', 'streamlabs', 'twitchstudio')):
            self.unlock('exp_app_obs')
        if any(tok in exe_l for tok in ('chrome.exe', 'msedge.exe', 'firefox.exe', 'opera.exe', 'brave.exe')):
            self.unlock('exp_app_browser')
        if exe_l == 'notepad.exe' or 'notepad++' in exe_l:
            self.unlock('exp_app_notepad')
        if any(tok in exe_l for tok in ('mspaint', 'photoshop', 'gimp', 'krita', 'aseprite', 'paintdotnet')):
            self.unlock('exp_app_paint')
        if exe_l == 'explorer.exe':
            self.unlock('exp_app_explorer')
        if exe_l in ('cmd.exe', 'powershell.exe', 'pwsh.exe', 'windowsterminal.exe'):
            self.unlock('exp_app_terminal')

        now = time.time()
        last_t = getattr(self, '_pc_game_last_t', now)
        dt = min(5.0, max(0.0, now - last_t))
        self._pc_game_last_t = now

        if self._is_pc_game(hwnd, exe_l, title_l):
            self.stats['tiempo_juegos_pc'] += dt
            tot = self.stats['tiempo_juegos_pc']
            for secs, aid in (
                (300, 'exp_pc_5m'), (900, 'exp_pc_15m'), (1800, 'exp_pc_30m'),
                (3600, 'exp_pc_1h'), (7200, 'exp_pc_2h'), (10800, 'exp_pc_3h'),
                (18000, 'exp_pc_5h'), (36000, 'exp_pc_10h'), (90000, 'exp_pc_25h'),
            ):
                if tot >= secs:
                    self.unlock(aid)
            dt_now = datetime.datetime.now()
            if dt_now.hour < 6 or dt_now.hour >= 22:
                self.unlock('exp_pc_noche')
            if dt_now.weekday() >= 5:
                self.unlock('exp_pc_finde')

    def patched_foreground(self, hwnd, exe, title, now, idle):
        self._last_fg_title = str(title or '')
        orig_foreground(self, hwnd, exe, title, now, idle)
        self._check_pc_app_achievements(exe, title, hwnd)

    def patched_poll(self):
        orig_poll(self)
        now = time.time()
        last_hig = getattr(self, '_hig_last_t', now)
        dt_hig = min(30.0, max(0.0, now - last_hig))
        self._hig_last_t = now
        if dt_hig > 0 and not self.away():
            self._decay_hygiene(dt_hig * 0.0022)
        if getattr(self, 'focus_exe', ''):
            hwnd = getattr(self, 'last_fg_hwnd', None)
            self._check_pc_app_achievements(self.focus_exe, '', hwnd)
        if not hasattr(self, '_next_surprise_t'):
            self._next_surprise_t = now + random.randint(840, 1440)
        elif now >= self._next_surprise_t:
            self._next_surprise_t = now + random.randint(900, 1500)
            if not self.away() and not getattr(self, 'mini', None) and not getattr(self, 'game', None) and not getattr(self, 'closing', False):
                try:
                    self.trigger_surprise_event()
                except Exception:
                    pass
        if now - getattr(self, '_ach_tick_t', 0) >= 4.0:
            self._ach_tick_t = now
            self._check_new_achievements()

    def _check_new_achievements(self):
        st = self.state
        stats = self.stats
        unl = set(st.get('unlocked', ()))

        # MMO Attributes
        attrs = st.get('atributos', {})
        vals = [int(attrs.get(k, 0) or 0) for k in ATRIBUTOS_DEF]
        base4 = [int(attrs.get(k, 0) or 0) for k in ('fuerza', 'destreza', 'inteligencia', 'salud')]
        if any(v >= 1 for v in vals):
            self.unlock('exp_attr_1')
        if any(v >= 10 for v in vals):
            self.unlock('exp_attr_10')
        if any(v >= 25 for v in vals):
            self.unlock('exp_attr_25')
        if all(v >= 10 for v in base4):
            self.unlock('exp_attr_all10')
        if all(v >= 5 for v in vals):
            self.unlock('exp_attr_all5')
        if all(v >= 10 for v in vals):
            self.unlock('exp_attr_all10_mmo')
        for k, pref in (('agilidad', 'exp_agi'), ('vitalidad', 'exp_vit'), ('suerte', 'exp_sue'), ('sabiduria', 'exp_sab'), ('carisma', 'exp_car'), ('ferocidad', 'exp_fer')):
            v = int(attrs.get(k, 0) or 0)
            for req, suf in ((1, '1'), (10, '10'), (25, '25')):
                if v >= req:
                    self.unlock(f'{pref}_{suf}')
        attr_sum = sum(vals)
        for req, aid in ((25, 'exp_attr_sum_25'), (50, 'exp_attr_sum_50'), (100, 'exp_attr_sum_100'), (150, 'exp_attr_sum_150'), (250, 'exp_attr_sum_250'), (400, 'exp_attr_sum_400')):
            if attr_sum >= req:
                self.unlock(aid)

        # Hygiene & Care
        banos = int(stats.get('banos_dados', 0) or 0)
        ceps = int(stats.get('cepillados', 0) or 0)
        barros = int(stats.get('banos_barro', 0) or 0)
        for req, aid in ((1, 'exp_banos_1'), (5, 'exp_banos_5'), (15, 'exp_banos_15'), (50, 'exp_banos_50'), (100, 'exp_banos_100')):
            if banos >= req:
                self.unlock(aid)
        for req, aid in ((1, 'exp_cepillo_1'), (10, 'exp_cepillo_10'), (30, 'exp_cepillo_30'), (75, 'exp_cepillo_75')):
            if ceps >= req:
                self.unlock(aid)
        for req, aid in ((1, 'exp_barro_1'), (10, 'exp_barro_10'), (25, 'exp_barro_25')):
            if barros >= req:
                self.unlock(aid)
        if banos > 0 and ceps > 0 and barros > 0:
            self.unlock('exp_hig_combo')
        if (banos + ceps + barros) >= 250:
            self.unlock('exp_hig_all_care')

        comidas = int(stats.get('comidas', 0) or 0)
        for req, aid in ((25, 'exp_comidas_25'), (75, 'exp_comidas_75'), (150, 'exp_comidas_150'), (300, 'exp_comidas_300')):
            if comidas >= req:
                self.unlock(aid)
        cacas = int(stats.get('caquitas_limpias', 0) or 0)
        if cacas >= 50:
            self.unlock('exp_caca_50')
        if cacas >= 100:
            self.unlock('exp_caca_100')
        if int(stats.get('curas_dadas', 0) or 0) >= 5:
            self.unlock('exp_curar_5')

        # Interactions, jokes, time-of-day
        clics = int(stats.get('clics_mascota', 0) or 0)
        for req, aid in ((25, 'exp_clic_dino_25'), (100, 'exp_clic_dino_100'), (500, 'exp_clic_dino_500'), (1000, 'exp_clic_dino_1000'), (2500, 'exp_clic_dino_2500')):
            if clics >= req:
                self.unlock(aid)
        drags = int(stats.get('arrastres_mascota', 0) or 0)
        for req, aid in ((10, 'exp_drag_10'), (50, 'exp_drag_50'), (150, 'exp_drag_150')):
            if drags >= req:
                self.unlock(aid)
        chistes = int(stats.get('chistes_oidos', 0) or 0)
        for req, aid in ((1, 'exp_chiste_1'), (5, 'exp_chiste_5'), (15, 'exp_chiste_15'), (30, 'exp_chiste_30')):
            if chistes >= req:
                self.unlock(aid)
        cursors = int(stats.get('cursor_comido', 0) or 0)
        if cursors >= 3:
            self.unlock('exp_cursor_3')
        if cursors >= 15:
            self.unlock('exp_cursor_15')
        if int(stats.get('travesuras', 0) or 0) >= 1:
            self.unlock('exp_travieso_1')
            self.unlock('exp_baila_1')
        if int(stats.get('travesuras', 0) or 0) >= 10:
            self.unlock('exp_travieso_10')
            self.unlock('exp_baila_10')
        notes_n = len(st.get('notas', []) or [])
        if notes_n >= 10:
            self.unlock('exp_nota_10')
        if notes_n >= 25:
            self.unlock('exp_nota_25')
        if float(stats.get('metros_raton', 0) or 0) >= 500:
            self.unlock('exp_cumple_dino')
        if st.get('shiny') or level_from_xp(st.get('xp', 0)) >= 30:
            self.unlock('exp_shiny_hunt')

        hr = datetime.datetime.now().hour
        if 2 <= hr <= 5:
            self.unlock('exp_madrugada_visit')
        elif 6 <= hr <= 11:
            self.unlock('exp_manana_visit')
        elif 12 <= hr <= 19:
            self.unlock('exp_tarde_visit')
        else:
            self.unlock('exp_noche_visit')
        if hr == 0:
            self.unlock('exp_medianoche_visit')

        if 'exp_steam' in unl and 'exp_xbox' in unl:
            self.unlock('exp_steam_xbox_combo')

        # Raids, Abyss, 30m Fast Dungeon, Arsenal, Talents
        raids = int(st.get('raids_ganadas', 0) or 0)
        for req, aid in ((1, 'exp_raid_1'), (5, 'exp_raid_5'), (15, 'exp_raid_15'), (25, 'exp_raid_25'), (50, 'exp_raid_50')):
            if raids >= req:
                self.unlock(aid)
        if int(stats.get('rerolls_raid', 0) or 0) >= 10:
            self.unlock('exp_raid_reroll_10')

        rapidas = int(stats.get('rapidas_ganadas', 0) or 0)
        for req, aid in ((1, 'exp_rapida_1'), (5, 'exp_rapida_5'), (15, 'exp_rapida_15'), (30, 'exp_rapida_30')):
            if rapidas >= req:
                self.unlock(aid)
        abismos = int(stats.get('abismos_ganados', 0) or 0)
        if abismos >= 3:
            self.unlock('exp_abismo_3')
        if abismos >= 10:
            self.unlock('exp_abismo_10')

        arsenal = st.get('arsenal', []) or []
        for req, aid in ((10, 'exp_arsenal_10'), (20, 'exp_arsenal_20'), (30, 'exp_arsenal_30')):
            if len(set(arsenal)) >= req:
                self.unlock(aid)
        eq = st.get('equipo_combate', {}) or {}
        if eq.get('accesorio'):
            self.unlock('exp_equip_accesorio')
        if eq.get('arma') in TREX_ARSENAL:
            self.unlock('exp_equip_arma_trex')
        if eq.get('armadura') in TREX_ARSENAL:
            self.unlock('exp_equip_armadura_trex')
        if eq.get('amuleto') in TREX_ARSENAL:
            self.unlock('exp_equip_amuleto_trex')
        if all(eq.get(s) for s in ('arma', 'armadura', 'amuleto', 'accesorio')):
            self.unlock('exp_arsenal_full_trex')
        if sum(1 for eid in eq.values() if eid and mazmorra.EQUIPO.get(eid, ('', '', 0, 0, ''))[4] == 'leyenda') >= 4:
            self.unlock('exp_arsenal_leyenda_4')
        if len(st.get('obras_maestras', []) or []) >= 4:
            self.unlock('exp_forja_trex_5')
        if int(stats.get('atajos_usados', 0) or 0) >= 5:
            self.unlock('exp_atajo_5')
        if int(stats.get('audiencia', 0) or 0) >= 50000:
            self.unlock('exp_audiencia_50k')

        tal = st.get('talentos', {})
        new_t_lvls = [int(tal.get(k, 0) or 0) for k in NUEVOS_TALENTOS]
        if any(v >= 5 for v in new_t_lvls):
            self.unlock('exp_talento_nuevo')
        if all(v >= 5 for v in new_t_lvls):
            self.unlock('exp_talentos_todos')
        if sum(int(v or 0) for v in tal.values()) >= 20:
            self.unlock('exp_talentos_any_10')
        if int(tal.get('banquero', 0) or 0) >= 5:
            self.unlock('exp_talento_banquero_5')

        # Story Mode & Expansion (50 chapters)
        hcap = int(st.get('historia_cap', 0) or 0)
        for req, aid in (
            (1, 'exp_hist_1'), (3, 'exp_hist_3'), (5, 'exp_hist_5'), (5, 'exp_hist_total_10h'),
            (10, 'exp_hist_10'), (15, 'exp_hist_15'), (20, 'exp_hist_20'), (20, 'exp_hist_jefe_final'),
            (21, 'exp_hist_21'), (25, 'exp_hist_25'), (30, 'exp_hist_30'), (35, 'exp_hist_35'),
            (40, 'exp_hist_40'), (45, 'exp_hist_45'), (50, 'exp_hist_50'),
        ):
            if hcap >= req:
                self.unlock(aid)

        # Minigames incl. Poker
        ter = int(st.get('record_tresenraya', 0) or 0)
        for req, aid in ((1, 'exp_ter_1'), (5, 'exp_ter_5'), (15, 'exp_ter_15'), (30, 'exp_ter_30')):
            if ter >= req:
                self.unlock(aid)
        if int(st.get('record_ppt', 0) or 0) >= 1:
            self.unlock('exp_ppt_1')
        if int(st.get('record_ppt', 0) or 0) >= 10:
            self.unlock('exp_ppt_10')
        if int(st.get('record_g2048', 0) or 0) >= 1000:
            self.unlock('exp_2048_1')
        if int(st.get('record_g2048', 0) or 0) >= 2500:
            self.unlock('exp_2048_2')
        if int(st.get('record_buscaminas', 0) or 0) >= 1:
            self.unlock('exp_minas_1')
        if int(st.get('record_buscaminas', 0) or 0) >= 5:
            self.unlock('exp_minas_5')
        if int(st.get('record_adivina', 0) or 0) >= 1:
            self.unlock('exp_adivina_1')
        if int(st.get('record_adivina', 0) or 0) >= 10:
            self.unlock('exp_adivina_10')
        if int(st.get('record_reflejos', 0) or 0) >= 7:
            self.unlock('exp_reflejos_1')
        if int(st.get('record_reflejos', 0) or 0) >= 10:
            self.unlock('exp_reflejos_10')
        if int(st.get('record_memoria', 0) or 0) >= 1:
            self.unlock('exp_memoria_1')
        if int(st.get('record_memoria', 0) or 0) >= 5:
            self.unlock('exp_memoria_5')
        if int(st.get('record_snake', 0) or 0) >= 100:
            self.unlock('exp_snake_1')
        if int(st.get('record_snake', 0) or 0) >= 250:
            self.unlock('exp_snake_250')
        if int(st.get('record_blackjack', 0) or 0) >= 1:
            self.unlock('exp_bj_1')
        if int(st.get('record_blackjack', 0) or 0) >= 5:
            self.unlock('exp_bj_5')
        if int(st.get('record_blackjack', 0) or 0) >= 20:
            self.unlock('exp_bj_20')
        poker = int(st.get('record_poker', 0) or 0)
        if poker >= 1:
            self.unlock('exp_poker_1')
        if poker >= 5:
            self.unlock('exp_poker_5')
        if poker >= 15:
            self.unlock('exp_poker_15')
        if all(int(st.get(rk, 0) or 0) > 0 for _, _, _, rk, _ in tamagtrex_games.GAME_CARDS):
            self.unlock('exp_minigames_all10')
        cum_wins = sum(int(st.get(rk, 0) or 0) for rk in ('record_tresenraya', 'record_ppt', 'record_buscaminas', 'record_adivina', 'record_memoria', 'record_blackjack', 'record_poker', 'record_quienesquien', 'record_retroquiz'))
        if cum_wins >= 50:
            self.unlock('exp_minigames_total_50')

        # Economy, Cromos, Meta Achievements
        total_money = int(st.get('monedas', 0) or 0) + int(stats.get('monedas_gastadas', 0) or 0) + int((st.get('banco') or {}).get('saldo', 0) or 0)
        for req, aid in ((10000, 'exp_eco_10k'), (50000, 'exp_eco_50k'), (250000, 'exp_eco_250k'), (1000000, 'exp_eco_1m')):
            if total_money >= req:
                self.unlock(aid)
        if int((st.get('banco') or {}).get('saldo', 0) or 0) >= 100000:
            self.unlock('exp_banco_100k')
        cromos_n = len(st.get('album', []) or [])
        for req, aid in ((15, 'exp_cromos_15'), (30, 'exp_cromos_30'), (42, 'exp_cromos_42')):
            if cromos_n >= req:
                self.unlock(aid)
        unl_n = len(st.get('unlocked', []) or [])
        if unl_n >= 400:
            self.unlock('exp_logros_400')
        if unl_n >= 500:
            self.unlock('exp_logros_500')

    def patched_combat_stats(self):
        atk, df, bon = orig_combat_stats(self)
        attrs = self.state.get('atributos', {})
        fuerza = int(attrs.get('fuerza', 0) or 0)
        destreza = int(attrs.get('destreza', 0) or 0)
        inteligencia = int(attrs.get('inteligencia', 0) or 0)
        salud = int(attrs.get('salud', 0) or 0)
        agilidad = int(attrs.get('agilidad', 0) or 0)
        vitalidad = int(attrs.get('vitalidad', 0) or 0)
        suerte = int(attrs.get('suerte', 0) or 0)
        sabiduria = int(attrs.get('sabiduria', 0) or 0)
        carisma = int(attrs.get('carisma', 0) or 0)
        ferocidad = int(attrs.get('ferocidad', 0) or 0)
        tal = self.state.get('talentos', {})
        etapa = int(self.state.get('etapa', 0) or 0)

        atk += etapa * 2 + fuerza * 4 + agilidad * 2 + ferocidad * 3
        df += etapa * 2 + destreza * 3 + agilidad * 2 + vitalidad * 3
        bon['suerte'] = bon.get('suerte', 0) + destreza // 5 + suerte // 3
        boost_rem = max(0.0, float(self.state.get('xp_boost_fin', 0.0) or 0.0) - time.time())
        xp_boost = 0.60 if boost_rem > 0 else 0.0
        bon['xp'] = bon.get('xp', 0.0) + 0.15 * int(tal.get('alquimia', 0) or 0) + 0.06 * inteligencia + 0.05 * sabiduria + xp_boost
        bon['xp_boost_rem'] = int(boost_rem)
        bon['monedas'] = bon.get('monedas', 0.0) + 0.15 * int(tal.get('tesorero', 0) or 0) + 0.04 * inteligencia
        bon['crit'] = 0.06 * int(tal.get('critico', 0) or 0) + 0.015 * ferocidad
        bon['herida'] = min(0.92, bon.get('herida', 0.0) + 0.04 * salud)
        bon['riesgo_menos'] = min(0.85, bon.get('riesgo_menos', 0.0) + 0.01 * agilidad)
        bon['aud'] = bon.get('aud', 0.0) + 0.12 * carisma
        bon['mats_extra_pct'] = 0.04 * sabiduria
        bon['hp_raid'] = 80 + etapa * 15 + salud * 20 + vitalidad * 15 + fuerza * 6
        return atk, df, bon

    def patched_add_coins(self, n, sound=True):
        n = int(n)
        if n <= 0:
            return
        tal = self.state.get('talentos', {})
        attrs = self.state.get('atributos', {})
        mult = 1.0 + 0.15 * int(tal.get('tesorero', 0) or 0) + 0.04 * int(attrs.get('inteligencia', 0) or 0)
        return orig_add_coins(self, max(1, int(round(n * mult))), sound)

    def patched_bank_tick(self):
        lvl = int(self.state.get('talentos', {}).get('banquero', 0) or 0)
        mejoras.INTERES = round(0.06 + 0.01 * lvl, 2)
        mejoras.TOPE_INTERES = 500_000 + 250_000 * lvl
        return orig_bank_tick(self)

    def patched_buy_talent(self, tid):
        ok = orig_buy_talent(self, tid)
        if ok:
            if tid == 'banquero':
                lvl = int(self.state.get('talentos', {}).get('banquero', 0) or 0)
                mejoras.INTERES = round(0.06 + 0.01 * lvl, 2)
                mejoras.TOPE_INTERES = 500_000 + 250_000 * lvl
            self._check_new_achievements()
            self._refresh_panel()
        return ok

    def upgrade_attribute(self, key, steps=1):
        if key not in ATRIBUTOS_DEF or steps <= 0:
            return False
        attrs = self.state.setdefault('atributos', {})
        lvl = int(attrs.get(key, 0) or 0)
        cost = attr_multi_cost(key, lvl, steps)
        if self.state.get('monedas', 0) < cost:
            self.say('Necesitas más monedas para entrenar ese atributo.', 4)
            return False
        self.state['monedas'] -= cost
        self.stats['monedas_gastadas'] += cost
        attrs[key] = lvl + steps
        self.snd.play('reto')
        self.say(f'¡{ATRIBUTOS_DEF[key][0]} subió al nivel {attrs[key]}!', 4)
        self._check_new_achievements()
        self._refresh_panel()
        return True

    def reroll_raid_helper(self):
        if self.state.get('raid_activa'):
            return
        self.state['raid_helper'] = generate_random_helper(level_from_xp(self.state.get('xp', 0)))
        self.stats['rerolls_raid'] += 1
        self.snd.play('pop')
        self.unlock('exp_reroll')
        self._check_new_achievements()
        self._refresh_panel()

    def _begin_away_mode(self):
        self.prank_drag = None
        self.mode = 'away'
        self.surface = None
        self.vy = 0.0
        self.y = float(self._floor_y())
        self._apply_pos()
        self.last_frame_key = None
        self.snd.play('salto')

    def start_raid_expedition(self, tier_id):
        if tier_id not in RAID_TIERS or self.away() or self.closing or self.game or self.mini or self.injured() or self.sick():
            return False
        st = self.state
        lv = level_from_xp(st.get('xp', 0))
        piso = st.get('piso', 1)
        atk, df, bon = self.combat_stats()
        helper = st.get('raid_helper')
        if not isinstance(helper, dict):
            helper = generate_random_helper(lv)
            st['raid_helper'] = helper
        minutos = RAID_TIERS[tier_id][1]
        if st.get('mapa_atajo'):
            st['mapa_atajo'] = False
            minutos = max(1, minutos // 2)
            self.stats['atajos_usados'] += 1
        res = planificar_raid(tier_id, piso, lv, atk, df, bon, helper)
        carisma_bonus = 1.0 + 0.02 * int(st.get('atributos', {}).get('carisma', 0) or 0)
        res['monedas'] = int(res.get('monedas', 0) * carisma_bonus)
        now = time.time()
        st['raid_activa'] = {'tipo': tier_id, 'inicio': now, 'fin': now + minutos * 60, 'piso': piso, 'helper': helper, 'res': res}
        self._begin_away_mode()
        fin_str = datetime.datetime.fromtimestamp(st['raid_activa']['fin']).strftime('%H:%M')
        self.info(f'🛡 ¡A la Raid: {RAID_TIERS[tier_id][0]}!', f"Sales con {helper['nombre']}. Vuelta a las {fin_str}.", THEME_ACCENT, 8, on_click=lambda: self.open_panel('mazmorra'))
        self._refresh_panel()
        return True

    def _finish_raid_expedition(self):
        raid = self.state.get('raid_activa')
        if not isinstance(raid, dict):
            return
        self.state['raid_activa'] = None
        st = self.state
        res = raid.get('res') or {}
        helper = raid.get('helper') or {}
        tal = st.get('talentos', {})
        chatarrero = int(tal.get('chatarrero', 0) or 0)
        crit_prob = 0.06 * int(tal.get('critico', 0) or 0) + 0.015 * int(st.get('atributos', {}).get('ferocidad', 0) or 0) + float(res.get('crit_bonus', 0.0))

        coins_val = int(res.get('monedas', 0))
        xp_val = int(res.get('xp', 0))
        if crit_prob > 0 and random.random() < min(0.95, crit_prob):
            coins_val = int(coins_val * 1.5)
            xp_val = int(xp_val * 1.25)

        self.add_coins(coins_val, sound=False)
        self._skip_xp_boost = True
        try:
            self.add_xp(xp_val)
        finally:
            self._skip_xp_boost = False
        self.stats['expediciones'] += 1
        self.stats['audiencia'] += int(res.get('audiencia', 0))
        st['raids_ganadas'] = int(st.get('raids_ganadas', 0) or 0) + 1
        self._decay_hygiene(10.0)
        self._last_adv_end = time.time()

        all_mats = list(taller.MATERIALES.keys())
        gained_mats = {}
        extra_sab = 1 if random.random() < min(0.9, 0.04 * int(st.get('atributos', {}).get('sabiduria', 0) or 0)) else 0
        for _ in range(int(res.get('mat_rolls', 8)) + chatarrero * 2 + extra_sab * 2):
            mid = random.choice(all_mats)
            qty = random.randint(1, 3)
            self.add_material(mid, qty)
            gained_mats[mid] = gained_mats.get(mid, 0) + qty

        now_str = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
        items_names = []
        for _ in range(int(res.get('n_obj', 2))):
            tier = random.choices(('bronce', 'plata', 'oro', 'platino', 'leyenda'), weights=(25, 35, 25, 11, 4))[0]
            item = random.choice(BOTIN[tier])
            st['inventory'].append([item, tier, now_str, f"Raid · {res.get('nombre', 'Raid')}"])
            items_names.append(f"{item} ({NIVELES[tier]['nombre']})")

        sue_b = 0.02 * int(st.get('atributos', {}).get('suerte', 0) or 0)
        if random.random() < min(0.90, 0.30 + sue_b + float(res.get('cromo_bonus', 0.0))):
            self.add_cromo(random.choice(list(album.CROMOS.keys())), announce=False)

        st['ultima_raid'] = {
            'fecha': now_str, 'nombre': res.get('nombre', 'Raid'), 'jefe': res.get('jefe', ''),
            'helper': helper.get('nombre', 'Ayudante'),
            'helper_skills': [HELPER_SKILLS[s][0] for s in helper.get('habilidades', []) if s in HELPER_SKILLS],
            'exito': True, 'monedas': coins_val, 'xp': xp_val, 'objetos': items_names,
            'materiales_total': sum(gained_mats.values()), 'log': list(res.get('log', [])),
        }
        st['raid_helper'] = generate_random_helper(level_from_xp(st.get('xp', 0)))
        self.mode = 'fall' if st.get('pasear', True) else 'sit'
        self.vy = 0.0
        self.last_frame_key = None
        self.happy_until = time.time() + 3
        self.snd.play('reto')
        self.info(f"🛡 ¡Raid completada: {res.get('nombre', 'Raid')}!", f"+{fmt(coins_val)} monedas, +{fmt(xp_val)} XP, {sum(gained_mats.values())} materiales.", THEME_ACCENT, 12, on_click=lambda: self.open_panel('mazmorra'))
        if raid.get('tipo') == 'raid_8h':
            self.unlock('exp_raid_8h')
        self._check_new_achievements()
        self._check_thresholds()
        self._refresh_panel()

    # --- Story Mode (20 main chapters + 30 Expansion chapters, 4h each) ---
    def start_story_chapter(self):
        st = self.state
        done_cap = int(st.get('historia_cap', 0) or 0)
        all_caps = tamagtrex_story.ALL_HISTORIA_CAPITULOS
        if done_cap >= len(all_caps):
            return False
        if self.away() or self.closing or self.game or self.mini or self.injured() or self.sick():
            return False
        cap_data = all_caps[done_cap]
        cap_num, titulo, intro, eventos, epilogo, mon_b, xp_b, mat_r = cap_data
        minutos = tamagtrex_story.STORY_MINUTES  # 240 min = 4 hours
        used_atajo = False
        if st.get('mapa_atajo'):
            st['mapa_atajo'] = False
            minutos = max(1, minutos // 2)
            used_atajo = True
            self.stats['atajos_usados'] += 1
        salas = [{'f': (i + 1) / (len(eventos) + 1), 'i': '📖', 't': ev} for i, ev in enumerate(eventos)]
        now = time.time()
        st['historia_activa'] = {
            'cap': cap_num, 'titulo': titulo, 'intro': intro, 'epilogo': epilogo,
            'inicio': now, 'fin': now + minutos * 60, 'salas': salas,
            'monedas': mon_b, 'xp': xp_b, 'mat_rolls': mat_r, 'atajo': used_atajo,
        }
        self._begin_away_mode()
        fin_str = datetime.datetime.fromtimestamp(st['historia_activa']['fin']).strftime('%H:%M')
        tag = 'Expansión' if cap_num > 20 else 'Historia'
        self.info(f'📖 {tag} · Cap. {cap_num}: {titulo}', f'Viaje de 4 horas iniciado. Regreso a las {fin_str}.', THEME_ACCENT, 8, on_click=lambda: self.open_panel('historia'))
        self._refresh_panel()
        return True

    def _finish_story_chapter(self):
        hist = self.state.get('historia_activa')
        if not isinstance(hist, dict):
            return
        self.state['historia_activa'] = None
        st = self.state
        cap_num = int(hist.get('cap', 1))
        _, _, bon = self.combat_stats()
        coins_val = int(hist.get('monedas', 300) * (1.0 + bon.get('monedas', 0.0)))
        xp_val = int(hist.get('xp', 150) * (1.0 + bon.get('xp', 0.0)))

        self.add_coins(coins_val, sound=False)
        self._skip_xp_boost = True
        try:
            self.add_xp(xp_val)
        finally:
            self._skip_xp_boost = False
        st['historia_cap'] = max(int(st.get('historia_cap', 0) or 0), cap_num)
        self._decay_hygiene(12.0)
        self._last_adv_end = time.time()
        if hist.get('atajo'):
            self.unlock('exp_hist_atajo')

        all_mats = list(taller.MATERIALES.keys())
        mats_tot = 0
        for _ in range(int(hist.get('mat_rolls', 4))):
            qty = random.randint(1, 3)
            self.add_material(random.choice(all_mats), qty)
            mats_tot += qty

        now_str = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
        tier = 'leyenda' if cap_num in (20, 30, 40, 50) else ('platino' if cap_num >= 12 else ('oro' if cap_num >= 6 else 'plata'))
        st['inventory'].append([random.choice(BOTIN[tier]), tier, now_str, f'Historia Cap. {cap_num}'])
        if random.random() < 0.50:
            self.add_cromo(random.choice(list(album.CROMOS.keys())), announce=False)

        st['ultima_historia'] = {
            'cap': cap_num, 'titulo': hist.get('titulo', ''), 'epilogo': hist.get('epilogo', ''),
            'fecha': now_str, 'monedas': coins_val, 'xp': xp_val, 'materiales': mats_tot,
        }
        self.mode = 'fall' if st.get('pasear', True) else 'sit'
        self.vy = 0.0
        self.last_frame_key = None
        self.happy_until = time.time() + 4
        self.snd.play('reto')
        extra_msg = ' ¡Expansión del Mundo Perdido desbloqueada!' if cap_num == 20 else ''
        self.info(f"📖 ¡Capítulo {cap_num} completado!", f"{hist.get('epilogo', '')}{extra_msg} (+{fmt(coins_val)} 🪙, +{fmt(xp_val)} XP)", THEME_ACCENT, 12, on_click=lambda: self.open_panel('historia'))
        self._check_new_achievements()
        self._check_thresholds()
        self._refresh_panel()

    def patched_exp_tick(self):
        orig_exp_tick(self)
        now = time.time()
        raid = self.state.get('raid_activa')
        if raid and now >= raid.get('fin', 0):
            self._finish_raid_expedition()
        hist = self.state.get('historia_activa')
        if hist and now >= hist.get('fin', 0):
            self._finish_story_chapter()

    def patched_finish_expedition(self):
        exp = self.state.get('expedicion') or {}
        tipo = exp.get('tipo')
        orig_finish_exp(self)
        last = self.state.get('ultima_expedicion')
        if not isinstance(last, dict):
            return
        self._decay_hygiene(8.0)
        self._last_adv_end = time.time()
        st = self.state
        tal = st.get('talentos', {})
        attrs = st.get('atributos', {})
        chatarrero = int(tal.get('chatarrero', 0) or 0)
        crit_prob = 0.06 * int(tal.get('critico', 0) or 0) + 0.015 * int(attrs.get('ferocidad', 0) or 0)
        all_mats = list(taller.MATERIALES.keys())
        gained_mats = {}
        now_str = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')

        if tipo == 'abismal_8h':
            self.stats['abismos_ganados'] += 1
            for _ in range(16 + chatarrero * 3):
                mid = random.choice(all_mats)
                qty = random.randint(2, 4)
                self.add_material(mid, qty)
                gained_mats[mid] = gained_mats.get(mid, 0) + qty
            self.add_coins(1200, sound=False)
            self.add_xp(800)
            last['monedas'] = int(last.get('monedas', 0)) + 1200
            last['xp'] = int(last.get('xp', 0)) + 800
            self.unlock('exp_abismo_8h')
        elif tipo == 'rapida_30m':
            self.stats['rapidas_ganadas'] += 1
            # Balanced extra coins (never economy-breaking)
            extra_c = random.randint(120, 240)
            self.add_coins(extra_c, sound=False)
            self.add_xp(65)
            last['monedas'] = int(last.get('monedas', 0)) + extra_c
            last['xp'] = int(last.get('xp', 0)) + 65
            # Bring edible food items into Botín
            food_names = []
            for _ in range(random.randint(2, 3)):
                ftier = random.choices(('bronce', 'plata', 'oro'), weights=(35, 45, 20))[0]
                food = random.choice(BOTIN_COMIDA[ftier])
                st['inventory'].append([food, ftier, now_str, 'Caza Relámpago (30 min)'])
                food_names.append(food)
            # Hard-to-get Grand Prize (~12% base, capped at 24% even with max Luck)
            sue = int(attrs.get('suerte', 0) or 0)
            prize_prob = 0.12 + min(0.12, sue * 0.006)
            log_lines = list(last.get('log', []))
            log_lines.append(f'🍖 Comida recolectada para comer: {", ".join(food_names)}.')
            if last.get('exito') and random.random() < prize_prob:
                gtier = 'leyenda' if random.random() < 0.35 else 'platino'
                gitem = random.choice(BOTIN[gtier])
                st['inventory'].append([gitem, gtier, now_str, 'Gran Premio Relámpago (30 min)'])
                # Also chance at rare T-Rex gear piece
                rare_eids = [k for k, v in TREX_ARSENAL.items() if v[4] in ('oro', 'platino', 'leyenda')]
                gear_msg = ''
                if rare_eids:
                    picked_eid = random.choice(rare_eids)
                    st.setdefault('arsenal', [])
                    if picked_eid not in st['arsenal']:
                        st['arsenal'].append(picked_eid)
                        gear_msg = f" + equipo {TREX_ARSENAL[picked_eid][0]}"
                self.add_coins(350, sound=False)
                last['monedas'] = int(last.get('monedas', 0)) + 350
                self.unlock('exp_rapida_premio')
                log_lines.append(f'🏆 ¡GRAN PREMIO DIFÍCIL! {gitem} ({NIVELES[gtier]["nombre"]}){gear_msg} (+350 🪙 extra).')
            else:
                log_lines.append('💨 El Gran Premio Relámpago se resistió esta vez (muy difícil de conseguir).')
            # Funny T-Rex joke on return
            joke = random.choice(CHISTES_TREX)
            self.stats['chistes_oidos'] += 1
            log_lines.append(f'😂 Chiste de Tamagtrex: «{joke}»')
            last['log'] = log_lines
            self.info('😂 ¡Vuelta de la Caza Relámpago (30m)!', f'{joke}\n🍖 Comida: {", ".join(food_names)} · +{fmt(last["monedas"])} 🪙', THEME_ACCENT, 12, on_click=lambda: self.open_panel('botin'))
            self.say(joke, 8)
        elif chatarrero > 0 and last.get('exito'):
            for _ in range(chatarrero):
                mid = random.choice(all_mats)
                self.add_material(mid, 1)
                gained_mats[mid] = gained_mats.get(mid, 0) + 1

        if crit_prob > 0 and random.random() < min(0.90, crit_prob):
            bonus_c = max(50, int(last.get('monedas', 0) * 0.5))
            self.add_coins(bonus_c, sound=False)
            last['log'] = list(last.get('log', [])) + [f'💥 ¡Mordisco T-Rex Crítico! +{fmt(bonus_c)} monedas.']
        if gained_mats:
            summary = ', '.join(f'{taller.MATERIALES[m][0]} ×{q}' for m, q in list(gained_mats.items())[:6])
            last['log'] = list(last.get('log', [])) + [f'🧰 Materiales saqueados: {summary}.']
        self._check_new_achievements()
        self._refresh_panel()

    def _new_game_end(self, kind, score, extra=0):
        st = self.state
        if kind in ('rpg', 'rpg_zelda', 'rpg_undertale', 'rpg_tactics'):
            rpg_rkeys = {
                'rpg': ('rpg', lambda d: len(d.get('bosses_defeated', [])), 'record_rpg_bosses'),
                'rpg_zelda': ('rpg_zelda', lambda d: 1 if d.get('ganon_defeated') else len(d.get('chests', [])), 'record_rpg_zelda'),
                'rpg_undertale': ('rpg_undertale', lambda d: len(d.get('bosses_done', [])) + int(d.get('spared', 0) or 0), 'record_rpg_undertale'),
                'rpg_tactics': ('rpg_tactics', lambda d: int(d.get('wins', 0) or 0), 'record_rpg_tactics'),
            }
            skey, fn, rkey = rpg_rkeys[kind]
            rdata_st = st.get(skey) if isinstance(st.get(skey), dict) else {}
            if kind == 'rpg':
                st['record_rpg_dex'] = max(int(st.get('record_rpg_dex', 1) or 1), len(rdata_st.get('dinodex', ['trex_hero'])))
            st[rkey] = max(int(st.get(rkey, 0) or 0), fn(rdata_st))
            self._check_new_achievements()
            self._game_done(rkey, st[rkey])
            return
        cfg = {
            'tresenraya': ('record_tresenraya', score * 40 + extra * 15, score * 20 + extra * 8, True, 'exp_ter_1', 1),
            'ppt': ('record_ppt', score * 35, score * 18, True, 'exp_ppt_1', 1),
            'g2048': ('record_g2048', score // 20, score // 40, False, 'exp_2048_1', 1000),
            'buscaminas': ('record_buscaminas', score * 65, score * 30, True, 'exp_minas_1', 1),
            'adivina': ('record_adivina', score * 30, score * 15, True, 'exp_adivina_1', 1),
            'reflejos': ('record_reflejos', score * 8, score * 4, False, 'exp_reflejos_1', 7),
            'memoria': ('record_memoria', score * 50, score * 25, True, 'exp_memoria_1', 1),
            'snake': ('record_snake', score // 2, score // 4, False, 'exp_snake_1', 100),
            'blackjack': ('record_blackjack', score * 35, score * 15, True, 'exp_bj_1', 1),
            'poker': ('record_poker', score * 45 + (extra >= 6) * 60, score * 22 + (extra >= 6) * 30, True, 'exp_poker_1', 1),
            'quienesquien': ('record_quienesquien', score * 55, score * 25, True, None, 1),
            'retroquiz': ('record_retroquiz', score * 12, score * 6, True, None, 1),
        }
        rkey, coins, xp, cumulative, aid, need = cfg[kind]
        if coins > 0:
            self.add_coins(coins, sound=True)
        if xp > 0:
            self.add_xp(xp)
        prev = int(st.get(rkey, 0) or 0)
        new_val = (prev + score) if cumulative else max(prev, score)
        st[rkey] = new_val
        if aid and score >= need:
            self.unlock(aid)
        if kind == 'poker':
            if extra >= 6:
                self.unlock('exp_poker_full')
            if extra >= 7:
                self.unlock('exp_poker_poker')
        self._check_new_achievements()
        self._game_done(rkey, new_val)

    def patched_start_window_game(self, kind):
        if kind in new_game_classes:
            if self.mini or self.game or self.closing:
                return
            if self.away():
                self._away_notice()
                return
            self.mini = new_game_classes[kind](self, self._new_game_end)
            return
        return orig_start_win_game(self, kind)

    # Lightweight interaction wrappers
    def patched_feed(self, idx):
        inv = self.state.get('inventory', [])
        if 0 <= idx < len(inv):
            src = str(inv[idx][3]) if len(inv[idx]) > 3 else ''
            if 'Relámpago' in src or '30 min' in src:
                self.unlock('exp_comidas_fast30')
        return orig_feed(self, idx)

    def patched_eat(self, item, amount, carino=1):
        res = orig_eat(self, item, amount, carino)
        self._decay_hygiene(1.0)
        if datetime.datetime.now().hour < 6:
            self.unlock('exp_comida_nocturna')
        self._check_new_achievements()
        return res

    def patched_buy(self, iid):
        if iid == 'pocion_4h':
            item = g['tienda'].BY_ID.get('pocion_4h')
            mon = int(self.state.get('monedas', 0) or 0)
            if not item or mon < item[2]:
                self.say('Necesitas más monedas para comprar la Poción XP de 4 horas.', 4)
                return False
            self.state['monedas'] = mon - item[2]
            self.stats['monedas_gastadas'] += item[2]
            self.stats['compras'] += 1
            now = time.time()
            base_t = max(now, float(self.state.get('xp_boost_fin', 0.0) or 0.0))
            self.state['xp_boost_fin'] = base_t + 4 * 3600
            rem = int(self.state['xp_boost_fin'] - now)
            hrs, rem_m = divmod(rem // 60, 60)
            self.snd.play('reto')
            self.info(
                '🧪 ¡Poción XP de 4 Horas activada!',
                f'+60 % de experiencia durante {hrs} h {rem_m:02d} m válida en Modo Historia, Mazmorras, Raids y Minijuegos.',
                THEME_ACCENT,
                9,
            )
            self._check_new_achievements()
            self._refresh_panel()
            return True
        if iid == 'pergamino' and not self.state.get('expedicion'):
            active = self.state.get('raid_activa') or self.state.get('historia_activa')
            if active:
                item = g['tienda'].BY_ID.get('pergamino')
                if item and self.state.get('monedas', 0) >= item[2]:
                    self.state['monedas'] -= item[2]
                    self.stats['monedas_gastadas'] += item[2]
                    self.stats['compras'] += 1
                    self.stats['atajos_usados'] += 1
                    now = time.time()
                    active['fin'] = now + max(0, active['fin'] - now) / 2
                    self.snd.play('moneda')
                    fin_t = datetime.datetime.fromtimestamp(active['fin']).strftime('%H:%M')
                    self.info('📜 Pergamino de atajo', f'¡Atajo activado! Regreso a las {fin_t}.', THEME_ACCENT2, 6)
                    self._check_new_achievements()
                    self._refresh_panel()
                    return True
        ok = orig_buy(self, iid)
        if ok and iid == 'banquete':
            self.stats['banquetes_comp'] += 1
            if self.stats['banquetes_comp'] >= 5:
                self.unlock('exp_comida_banquete_5')
        return ok

    def patched_release(self, ev=None):
        res = orig_release(self, ev)
        if not getattr(self, 'away', lambda: False)():
            self.unlock('exp_dormir_check')
        self._check_new_achievements()
        return res

    if orig_eat_cursor:
        Pet._eat_cursor = lambda self, *a, **kw: (orig_eat_cursor(self, *a, **kw), self._check_new_achievements())[0]
    if orig_clean_caca:
        Pet.clean_caca = lambda self, *a, **kw: (orig_clean_caca(self, *a, **kw), self._check_new_achievements())[0]
    if orig_add_note:
        Pet.add_note = lambda self, *a, **kw: (orig_add_note(self, *a, **kw), self._check_new_achievements())[0]

    if orig_draw_pet:
        Pet._draw = patched_draw_pet
    Pet._build_pet = patched_build_pet
    Pet._draw_fuji = _draw_fuji
    Pet._draw_sign = _draw_fuji
    Pet._animate_frame = patched_animate_frame
    Pet.away = patched_away
    Pet.add_xp = patched_add_xp
    Pet._is_pc_game = _is_pc_game
    Pet._check_pc_app_achievements = _check_pc_app_achievements
    Pet._foreground = patched_foreground
    Pet._poll = patched_poll
    Pet._check_new_achievements = _check_new_achievements
    Pet.combat_stats = patched_combat_stats
    Pet.add_coins = patched_add_coins
    Pet._bank_tick = patched_bank_tick
    Pet.buy_talent = patched_buy_talent
    Pet.buy = patched_buy
    Pet.upgrade_attribute = upgrade_attribute
    Pet.reroll_raid_helper = reroll_raid_helper
    Pet._begin_away_mode = _begin_away_mode
    Pet.start_raid_expedition = start_raid_expedition
    Pet._finish_raid_expedition = _finish_raid_expedition
    Pet.start_story_chapter = start_story_chapter
    Pet._finish_story_chapter = _finish_story_chapter
    Pet._expedition_tick = patched_exp_tick
    Pet._finish_expedition = patched_finish_expedition
    Pet._new_game_end = _new_game_end
    Pet.start_window_game = patched_start_window_game
    Pet._decay_hygiene = _decay_hygiene
    Pet._do_hygiene = _do_hygiene
    Pet.wash_dino = wash_dino
    Pet.brush_dino = brush_dino
    Pet.mud_bath = mud_bath
    Pet.start_interactive_shower = start_interactive_shower
    Pet.throw_toy = throw_toy
    Pet.trigger_surprise_event = trigger_surprise_event
    Pet.set_theme = set_theme
    orig_claim_page = getattr(Pet, 'claim_page', None)
    if orig_claim_page:
        def patched_claim_page(self, pid):
            r = orig_claim_page(self, pid)
            if r is not False:
                self._album_confetti_pending = True
            return r
        Pet.claim_page = patched_claim_page
    if orig_update_tip:
        Pet._update_tip = patched_update_tip
    if orig_feed:
        Pet.feed = patched_feed
    if orig_eat:
        Pet._eat = patched_eat
    if orig_release:
        Pet._release = patched_release
    if orig_clean_all:
        Pet.clean_all = lambda self, *a, **kw: (orig_clean_all(self, *a, **kw), self.unlock('exp_caca_rapida'), self._check_new_achievements())[0]
    if orig_cure:
        Pet.cure = lambda self, *a, **kw: (orig_cure(self, *a, **kw), self.stats.__setitem__('curas_dadas', self.stats['curas_dadas'] + 1), self._check_new_achievements())[0]
    if orig_hide:
        Pet.hide = lambda self, *a, **kw: (orig_hide(self, *a, **kw), self.stats.__setitem__('escondites', self.stats['escondites'] + 1), self.unlock('exp_esconder_5') if self.stats['escondites'] >= 5 else None)[0]
    if orig_set_alias:
        Pet.set_alias = lambda self, *a, **kw: (orig_set_alias(self, *a, **kw), self.unlock('exp_alias_cambio'))[0]
    if orig_set_scale:
        Pet.set_scale = lambda self, *a, **kw: (orig_set_scale(self, *a, **kw), self.unlock('exp_tamano_cambio'))[0]
    if orig_set_charla:
        Pet.set_charla = lambda self, *a, **kw: (orig_set_charla(self, *a, **kw), self.unlock('exp_charla_max'))[0]
    if orig_prank:
        Pet.prank = lambda self, *a, **kw: (orig_prank(self, *a, **kw), self.stats.__setitem__('travesuras', self.stats['travesuras'] + 1), self._check_new_achievements())[0]
    if orig_toggle_walk:
        Pet._toggle_walk = lambda self, *a, **kw: (orig_toggle_walk(self, *a, **kw), self.unlock('exp_pasear_toggle'))[0]
    if orig_fish_end:
        def patched_fish_end(self, *a, **kw):
            r = orig_fish_end(self, *a, **kw)
            self.stats['pescas_jugadas'] += 1
            if self.stats['pescas_jugadas'] >= 10:
                self.unlock('exp_pesca_10')
            if self.stats['pescas_jugadas'] >= 50:
                self.unlock('exp_pesca_50')
            return r
        Pet._fish_end = patched_fish_end
    if orig_equip_combat:
        def patched_equip_combat(self, *a, **kw):
            r = orig_equip_combat(self, *a, **kw)
            self.stats['equip_cambios'] += 1
            if self.stats['equip_cambios'] >= 10:
                self.unlock('exp_equip_cambio_10')
            self._check_new_achievements()
            return r
        Pet.equip_combat = patched_equip_combat

    # --- Panel UI ---
    orig_check_updates = getattr(Pet, 'check_updates', None)

    act_mod = g.get('actualizador')
    if act_mod is None:
        try:
            import actualizador as act_mod
        except Exception:
            act_mod = None
    if act_mod is not None and not getattr(act_mod, '_tamag_upd_wrapped', False):
        import json as _ujson
        import re as _re
        import urllib.error as _uerr
        import urllib.parse as _uparse
        import urllib.request as _ureq
        from urllib.parse import urlparse as _urlparse
        act_mod._tamag_upd_wrapped = True
        try:
            if hasattr(act_mod, 'ALLOWED_HOSTS'):
                act_mod.ALLOWED_HOSTS = frozenset(act_mod.ALLOWED_HOSTS) | {
                    'raw.githubusercontent.com',
                    'gist.githubusercontent.com',
                }
        except Exception:
            pass
        orig_act_check = act_mod.check

        def _fetch_web_page(url, timeout=10):
            host = (_urlparse(url).hostname or '').lower()
            allowed = set(getattr(act_mod, 'ALLOWED_HOSTS', ())) | {'github.com'}
            if host not in allowed:
                raise ValueError(f'Servidor no permitido: {host}')
            req = _ureq.Request(
                url,
                headers={
                    'User-Agent': 'TamaGT-rex-Updater/1.1',
                    'Accept': 'text/html,application/xhtml+xml;q=0.9,*/*;q=0.8',
                },
            )
            with _ureq.urlopen(req, timeout=timeout) as resp:
                final_url = resp.geturl()
                final_host = (_urlparse(final_url).hostname or '').lower()
                if final_host not in allowed:
                    raise ValueError(f'Redirección a un servidor no permitido: {final_host}')
                return final_url, resp.read().decode('utf-8', 'replace')

        def _github_web_check(repo_s, current):
            parts = [p for p in repo_s.strip('/').split('/') if p]
            if len(parts) != 2:
                return None
            owner, name = parts
            latest_url = f'https://github.com/{owner}/{name}/releases/latest'
            try:
                final_url, page_html = _fetch_web_page(latest_url, timeout=10)
            except _uerr.HTTPError as exc:
                if exc.code == 404:
                    return None
                raise
            if '/releases/tag/' not in final_url:
                return None
            tag_raw = final_url.split('/releases/tag/', 1)[1].split('?', 1)[0].split('#', 1)[0]
            tag = getattr(_uparse, 'unquote', lambda s: s)(tag_raw).strip()
            ver = tag.lstrip('vV').strip()
            if not ver or act_mod.parse_version(ver) <= act_mod.parse_version(str(current)):
                return None

            body_m = _re.search(r'<div[^>]*class="[^"]*markdown-body[^"]*"[^>]*>(.*?)</div>', page_html, _re.S)
            raw_body = body_m.group(1) if body_m else page_html
            plain_body = _re.sub(r'<[^>]+>', '\n', raw_body)
            plain_body = (
                plain_body.replace('&amp;', '&')
                .replace('&lt;', '<')
                .replace('&gt;', '>')
                .replace('&quot;', '"')
                .replace('&#39;', "'")
            )
            sha_m = _re.search(r'sha256:\s*([0-9a-fA-F]{64})', plain_body)
            if not sha_m and body_m:
                sha_m = _re.search(r'sha256:\s*([0-9a-fA-F]{64})', page_html)
            notes = _re.sub(r'sha256:\s*[0-9a-fA-F]{64}', '', plain_body)
            notes = _re.sub(r'\n{2,}', '\n', notes).strip()

            assets_url = f'https://github.com/{owner}/{name}/releases/expanded_assets/{tag_raw}'
            _, assets_html = _fetch_web_page(assets_url, timeout=10)
            exe_links = _re.findall(r'href="([^"]+/releases/download/[^"]+\.exe)"', assets_html, _re.I)
            asset_name = str(getattr(act_mod, 'ASSET_NAME', 'Tamagtrex.exe') or 'Tamagtrex.exe').lower()
            chosen = next((h for h in exe_links if h.lower().endswith('/' + asset_name)), exe_links[0] if exe_links else '')
            dl_url = ('https://github.com' + chosen) if chosen.startswith('/') else chosen
            if not sha_m and chosen:
                row_m = _re.search(_re.escape(chosen) + r'.*?sha256:\s*([0-9a-fA-F]{64})', assets_html, _re.S)
                if row_m:
                    sha_m = row_m
            return {
                'version': ver,
                'notes': notes[:300],
                'url': dl_url,
                'sha256': sha_m.group(1).lower() if sha_m else '',
                'page': final_url,
            }

        def patched_act_check(repo, current):
            repo_s = str(repo or '').strip()
            if not repo_s or 'mrnat87/mordisquitos' in repo_s.lower():
                return None
            if repo_s.lower().startswith('https://'):
                host = (_urlparse(repo_s).hostname or '').lower()
                allowed = set(getattr(act_mod, 'ALLOWED_HOSTS', ()))
                if allowed and host not in allowed:
                    raise ValueError(f'Host no permitido para manifest HTTPS: {host}')
                req = _ureq.Request(repo_s, headers={'User-Agent': 'TamaGT-rex-Updater', 'Accept': 'application/json'})
                with _ureq.urlopen(req, timeout=8) as resp:
                    info = _ujson.loads(resp.read().decode('utf-8'))
                ver = str(info.get('version', '')).lstrip('vV').strip()
                if ver and act_mod.parse_version(ver) > act_mod.parse_version(str(current)):
                    return {
                        'version': ver,
                        'notes': str(info.get('notes', ''))[:300],
                        'url': str(info.get('url', '')),
                        'sha256': str(info.get('sha256', '')).lower(),
                        'page': str(info.get('page', repo_s)),
                    }
                return None
            try:
                return orig_act_check(repo_s, current)
            except (_uerr.HTTPError, _uerr.URLError, TimeoutError, OSError):
                return _github_web_check(repo_s, current)

        act_mod.check = patched_act_check

    def patched_check_updates(self, manual=False):
        repo = str(self.state.get('update_repo', '') or g.get('UPDATE_REPO', '') or '').strip()
        if not repo or 'mrnat87/mordisquitos' in repo.lower():
            g['UPDATE_REPO'] = ''
            if manual:
                self.info(
                    '🔄 Actualizaciones de TamaGT-rex',
                    f"Estás en {g.get('VERSION', 'V1.0.0')} (by Plodi). Configura tu repositorio GitHub (usuario/repo) o URL JSON en Ajustes para publicar y recibir futuras actualizaciones.",
                    THEME_ACCENT,
                    9,
                )
            return
        g['UPDATE_REPO'] = repo
        if orig_check_updates:
            return orig_check_updates(self, manual)

    def set_update_repo(self, repo_str):
        cleaned = str(repo_str or '').strip()
        if 'mrnat87/mordisquitos' in cleaned.lower():
            cleaned = 'laretrocueva/TamaGT-Rex'
        self.state['update_repo'] = cleaned
        g['UPDATE_REPO'] = cleaned
        if cleaned:
            self.say(f'Origen de actualizaciones guardado: {cleaned}', 5)
        else:
            self.say('Actualizaciones automáticas desactivadas.', 4)
        self._refresh_panel()

    def export_update_manifest(self):
        import hashlib as _hlib
        import json as _mjson
        import sys as _sys
        exe_p = getattr(_sys, 'executable', '') or ''
        if not exe_p or not os.path.isfile(exe_p):
            exe_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Tamagtrex.exe')
        sha = ''
        if exe_p and os.path.isfile(exe_p):
            h = _hlib.sha256()
            with open(exe_p, 'rb') as f:
                while True:
                    chunk = f.read(65536)
                    if not chunk:
                        break
                    h.update(chunk)
            sha = h.hexdigest()
        manifest = {
            'version': g.get('VERSION', 'V1.0.0').lstrip('vV'),
            'url': 'https://github.com/laretrocueva/TamaGT-Rex/releases/latest/download/Tamagtrex.exe',
            'sha256': sha,
            'notes': 'Nueva versión de TamaGT-rex by Plodi.',
        }
        out_p = os.path.join(g['DATA_DIR'], 'tamagtrex_update.json')
        with open(out_p, 'w', encoding='utf-8') as f:
            _mjson.dump(manifest, f, ensure_ascii=False, indent=2)
        self.info(
            '📦 Manifiesto de actualización generado',
            f"Guardado en {out_p}\nsha256: {sha[:20]}...\nSúbelo a tu GitHub Release con Tamagtrex.exe.",
            THEME_ACCENT,
            12,
        )
        return out_p

    Panel = g['Panel']
    orig_panel_init = Panel.__init__
    orig_panel_header = getattr(Panel, '_header', None)
    orig_panel_do_refresh = Panel._do_refresh
    orig_panel_botin = getattr(Panel, '_botin', None)
    orig_panel_expedicion = Panel._expedicion
    orig_panel_juegos = Panel._juegos
    orig_panel_stats = getattr(Panel, '_stats', None)
    orig_panel_card = getattr(Panel, '_card', None)

    _TITLE_TO_ICON = {}
    for _eid, _ed in mazmorra.EQUIPO.items():
        _TITLE_TO_ICON[str(_ed[0]).strip().lower()] = (_eid, _ed[1], None)
    for _aid, _ad in TREX_ARSENAL.items():
        _TITLE_TO_ICON[str(_ad[0]).strip().lower()] = (_aid, _ad[1], None)
    for _item in g['tienda'].ITEMS:
        _TITLE_TO_ICON[str(_item[1]).strip().lower()] = (_item[0], None, _item[3])
    for _mk, _mv in taller.MATERIALES.items():
        _TITLE_TO_ICON[str(_mv[0]).strip().lower()] = (_mk, None, 'material')
    for _rid, _rv in taller.RECETAS.items():
        try:
            _rname = str(taller.nombre(_rv[1]) if hasattr(taller, 'nombre') and len(_rv) > 1 else _rid).strip().lower()
        except Exception:
            _rname = str(_rid).lower()
        _rcat = str(_rv[0]) if isinstance(_rv, (tuple, list)) and _rv else 'material'
        _TITLE_TO_ICON[_rname] = (_rid, None, _rcat)

    _MAT_LABELS_MAP = {str(_mv[0]).strip().lower(): _mk for _mk, _mv in taller.MATERIALES.items()}

    def patched_card(self, color, title, lines, title_fg=None, buttons=()):
        spec = getattr(self, '_next_card_icon', None)
        self._next_card_icon = None
        if orig_panel_card:
            res = orig_panel_card(self, color, title, lines, title_fg=title_fg, buttons=buttons)
        else:
            res = None
        try:
            pal_ov = None
            if spec is None:
                resolved = tamagtrex_fx.resolve_card_icon(
                    getattr(self, 'tab', ''), title, lines, color, title_to_icon=_TITLE_TO_ICON
                )
                if resolved is not None:
                    spec = resolved[:3]
                    pal_ov = resolved[3]
            if spec is not None and hasattr(self, 'inner'):
                children = self.inner.winfo_children()
                if children:
                    card = children[-1]
                    c_kids = card.winfo_children()
                    if len(c_kids) >= 2:
                        iid, slot, cat = spec
                        photo = tamagtrex_fx.get_icon_photo(
                            tk_mod, iid, slot=slot, category=cat, scale=3,
                            bg=cur_theme['bg2'], pal_override=pal_ov,
                        )
                        if not hasattr(self, '_card_imgs'):
                            self._card_imgs = []
                        self._card_imgs.append(photo)
                        ilbl = tk_mod.Label(card, image=photo, bg=cur_theme['bg2'], bd=1, relief='flat')
                        ilbl.pack(side='left', padx=(6, 4), pady=5, before=c_kids[1])
                        if 'tus materiales' in str(title or '').lower():
                            for mlbl in c_kids[1].winfo_children():
                                if isinstance(mlbl, tk_mod.Label):
                                    mtxt = str(mlbl.cget('text') or '').lower()
                                    for mname, mkey in _MAT_LABELS_MAP.items():
                                        if mname in mtxt:
                                            mph = tamagtrex_fx.get_icon_photo(tk_mod, mkey, scale=2, bg=cur_theme['bg2'])
                                            self._card_imgs.append(mph)
                                            mlbl.config(image=mph, compound='left', padx=4)
                                            break
        except Exception:
            pass
        return res

    def patched_panel_init(self, app):
        self._card_imgs = []
        self._portrait_holder = None
        if isinstance(app.state, dict) and app.state.get('tema'):
            _apply_theme(app.state.get('tema'))
        orig_panel_init(self, app)
        self.win.title('Tamagtrex · Panel del Dino')
        try:
            self.win.configure(bg=cur_theme['bg'])
            self.inner.configure(bg=cur_theme['bg'])
            if hasattr(self, 'cv'):
                self.cv.configure(bg=cur_theme['bg'])
        except Exception:
            pass
        try:
            self._logo_img = tamagtrex_fx.get_icon_photo(tk_mod, 'rpg:trex', scale=2, bg=cur_theme['bg'])
            for w in self.win.winfo_children():
                for child in w.winfo_children():
                    if isinstance(child, tk_mod.Label) and 'LIBRO DE LOGROS' in str(child.cget('text')):
                        child.config(text=' TAMAGTREX', image=self._logo_img, compound='left', padx=6)
        except Exception:
            pass

    def _header_bar_str(val):
        v = max(0, min(100, int(round(float(val or 0)))))
        b = int(round(v / 10.0))
        return f"{'█' * b}{'░' * (10 - b)} {v} %"

    def patched_panel_header(self):
        if orig_panel_header:
            orig_panel_header(self)
        try:
            st = self.app.state
            hig = max(0.0, min(100.0, float(st.get('higiene', 100.0) if st.get('higiene') is not None else 100.0)))
            animo = st.get('animo') if isinstance(st.get('animo'), dict) else {}
            conf = max(0.0, min(100.0, float(animo.get('confianza', 60.0) if animo.get('confianza') is not None else 60.0)))
            car = max(0.0, min(100.0, float(animo.get('carino', 50.0) if animo.get('carino') is not None else 50.0)))
            hig_tag = 'Impecable' if hig >= 80 else ('Aceptable' if hig >= 45 else ('Sucio' if hig > 0 else 'Muy sucio'))
            animo_tag = 'Confiado' if conf >= 65 else ('Tranquilo' if conf >= 35 else 'Desconfiado')
            car_tag = 'Te adora' if car >= 70 else ('Cariñoso' if car >= 40 else 'Indiferente')
            pet_lbl = getattr(self, 'pet_line', None)
            if pet_lbl is not None:
                cur_pl = str(pet_lbl.cget('text') or '')
                if cur_pl:
                    new_pl = []
                    for ln in cur_pl.split('\n'):
                        if ln.startswith('Comida:'):
                            new_pl.append(ln)
                            new_pl.append(f'Higiene: {_header_bar_str(hig)} · {hig_tag}')
                        elif ln.startswith('Ánimo:'):
                            new_pl.append(f'Ánimo: {_header_bar_str(conf)} · {animo_tag}')
                            new_pl.append(f'Cariño: {_header_bar_str(car)} · {car_tag}')
                        else:
                            new_pl.append(ln)
                    pet_lbl.config(text='\n'.join(new_pl))
            _, frame_col, n_pages = tamagtrex_fx.get_album_frame(st, album)
            lbl = getattr(self, 'sub', None)
            if lbl is not None:
                cur = str(lbl.cget('text') or '')
                rem = max(0, int(float(st.get('xp_boost_fin', 0.0) or 0.0) - time.time()))
                if rem > 0 and 'Boost XP' not in cur:
                    bh, bm = divmod(rem // 60, 60)
                    cur = f'{cur}  ·  🧪 Boost XP +60% ({bh}h {bm:02d}m)'
                lbl.config(text=cur, bg=cur_theme['bg'], fg=cur_theme['dim'])
                parent_hdr = getattr(lbl, 'master', None)
                if parent_hdr is not None and hasattr(parent_hdr, 'winfo_children'):
                    if self._portrait_holder is None or not self._portrait_holder.winfo_exists():
                        self._portrait_holder = tk_mod.Frame(parent_hdr, bg=cur_theme['bg'])
                        kids = parent_hdr.winfo_children()
                        pack_kw = {'side': 'right', 'anchor': 'ne', 'padx': (6, 8), 'pady': 2}
                        if kids and kids[0] is not self._portrait_holder:
                            pack_kw['before'] = kids[0]
                        self._portrait_holder.pack(**pack_kw)
                    for ch in list(self._portrait_holder.winfo_children()):
                        ch.destroy()
                    sprites_mod = g.get('sprites')
                    if sprites_mod is None:
                        import sprites as sprites_mod
                        g['sprites'] = sprites_mod
                    portrait = tamagtrex_fx.draw_portrait_canvas(
                        tk_mod, self._portrait_holder, self.app, sprites_mod, st, cur_theme, frame_col,
                    )
                    portrait.pack()
        except Exception:
            pass

    def panel_armeria(self):
        a = self.app
        st = a.state
        mon = int(st.get('monedas', 0) or 0)
        arsenal = set(st.get('arsenal', []) or [])
        self._note(
            'Armería jurásica clasificada por tipo. Las piezas exclusivas de élite se consiguen en Mazmorras, Raids o Historia.',
            DIM, 'italic', 9,
        )
        sections = (
            ('arma', '⚔ ARMAS T-REX', 'Armas cretácicas para incrementar el ataque físico en expediciones y raids.'),
            ('armadura', '🛡 ARMADURAS T-REX', 'Escamas y corazas para reforzar la defensa y esquivar trampas.'),
            ('amuleto', '📿 AMULETOS T-REX', 'Amuletos fósiles que otorgan suerte, monedas extra y audiencia.'),
            ('accesorio', '💍 ACCESORIOS T-REX', 'Piezas para la 4.ª ranura jurásica: espuelas, anillos y coronas.'),
        )
        for slot_key, sec_title, sec_desc in sections:
            self._note(f'{sec_title} — {sec_desc}', THEME_ACCENT, 'bold', 9)
            items = [(eid, e) for eid, e in mazmorra.EQUIPO.items() if e[1] == slot_key]
            items.sort(key=lambda kv: (kv[1][5] == 0, kv[1][5], kv[1][2] + kv[1][3]))
            for eid, e in items:
                nombre, _, eatk, edef, tier, precio, bon, desc = e
                owned = eid in arsenal
                tnfo = NIVELES.get(tier, {'nombre': tier, 'color': THEME_ACCENT})
                bonus_parts = []
                if bon.get('suerte'):
                    bonus_parts.append(f"+{bon['suerte']} Suerte")
                if bon.get('monedas'):
                    bonus_parts.append(f"+{int(bon['monedas'] * 100)} % 🪙")
                if bon.get('aud'):
                    bonus_parts.append(f"+{int(bon['aud'] * 100)} % Audiencia")
                btxt = f" · {', '.join(bonus_parts)}" if bonus_parts else ''
                lines = [
                    (f"{tnfo['nombre']} · ATQ +{eatk} · DEF +{edef}{btxt}", tnfo.get('color', THEME_ACCENT), 'bold'),
                    (desc, FG, 'normal'),
                ]
                if owned:
                    lines.append(('✔ Ya lo tienes. Equípalo en Mazmorra → Equipo.', THEME_ACCENT, 'italic'))
                    btns = []
                elif precio > 0:
                    btns = [(f'Comprar · {fmt(precio)} 🪙', lambda x=eid: a.buy_equipment(x), THEME_ACCENT if mon >= precio else '#4a6650')]
                else:
                    lines.append(('✨ Exclusivo de botín (Mazmorra / Raid / Historia).', '#d4a359', 'italic'))
                    btns = []
                self._next_card_icon = (eid, slot_key, None)
                self._card(cur_theme['accent'] if owned else cur_theme['border'], f'• {nombre}', lines, title_fg=cur_theme['fg'], buttons=btns)

    def patched_panel_botin(self):
        a = self.app
        hig = int(round(a.state.get('higiene', 100.0)))
        estado_h = '✨ Impecable' if hig >= 80 else ('🛁 Aceptable' if hig >= 45 else '💩 Necesita baño urgente')
        self._card(
            cur_theme['accent'] if hig >= 45 else cur_theme['red'],
            f'🛁 Higiene y Juegos de Escritorio: {hig} % ({estado_h})',
            [('Mantén al T-Rex limpio con la ducha interactiva o lánzale un juguete por la barra de tareas.', cur_theme['fg'], 'normal')],
            buttons=[
                ('🧼 Ducha interactiva', a.start_interactive_shower, cur_theme['accent']),
                ('🛁 Bañar (+45%)', a.wash_dino, cur_theme['accent2']),
                ('🪥 Cepillar (+28%)', a.brush_dino, cur_theme['accent2']),
                ('🌋 Barro (+15 XP)', a.mud_bath, '#d4a359'),
                ('🦴 Hueso', lambda: a.throw_toy('hueso'), cur_theme['gold']),
                ('⚽ Pelota', lambda: a.throw_toy('pelota'), cur_theme['gold']),
            ],
        )
        if orig_panel_botin:
            orig_panel_botin(self)

    def patched_do_refresh(self, full=False):
        self._card_imgs = []
        try:
            self.win.configure(bg=cur_theme['bg'])
            self.inner.configure(bg=cur_theme['bg'])
            if hasattr(self, 'cv'):
                self.cv.configure(bg=cur_theme['bg'])
        except Exception:
            pass
        if self.tab == 'historia':
            self._pending = None
            if not self.win.winfo_exists():
                return
            t0 = time.perf_counter()
            self._header()
            for c in self.inner.winfo_children():
                c.destroy()
            self.code_txt = None
            self._historia()
            self.last_render = time.perf_counter() - t0
            return
        return orig_panel_do_refresh(self, full)

    def patched_panel_stats(self):
        if orig_panel_stats:
            orig_panel_stats(self)
        st = self.app.state
        frame_lbl, frame_col, done_p = tamagtrex_fx.get_album_frame(st, album)
        hig = int(round(st.get('higiene', 100.0)))
        ham = int(round(st.get('hambre', 100.0)))
        car = int(round(st.get('carino', 100.0)))
        self._card(
            frame_col,
            f'📊 Perfil Visual · {frame_lbl} ({done_p}/5 pág. álbum)',
            [(f'🍖 Hambre: {ham} %  ·  🛁 Higiene: {hig} %  ·  💚 Cariño: {car} %  ·  🎨 Tema: {cur_theme["label"]}', cur_theme['fg'], 'bold')],
            title_fg=frame_col,
        )
        tamagtrex_fx.draw_attr_bars_canvas(tk_mod, self.inner, st.get('atributos', {}), ATRIBUTOS_DEF, cur_theme, FONT)

    def patched_panel_mazmorra(self):
        sub = self._subtabs(
            'mazmorra',
            (('expedicion', '🗺 Exp.'), ('equipo', '⚔ Equipo'), ('atributos', '🧬 Atrib.'), ('talentos', '🌟 Talentos'), ('raid', '🛡 Raid'), ('bestiario', '📕 Bestiario')),
            THEME_ACCENT,
        )
        {'expedicion': self._expedicion, 'equipo': self._equipo, 'atributos': self._atributos, 'talentos': self._talentos, 'raid': self._raid, 'bestiario': self._bestiario}[sub]()

    def patched_panel_expedicion(self):
        a = self.app
        if a.state.get('raid_activa') and not a.state.get('expedicion'):
            self._card(THEME_ACCENT, '🛡 Tamagtrex está en una Raid', [('Mira el progreso en directo en Mazmorra → 🛡 Raid.', FG, 'normal')], buttons=[('Ver Raid', lambda: self._set_sub('mazmorra', 'raid'), THEME_ACCENT)])
            return
        if a.state.get('historia_activa') and not a.state.get('expedicion'):
            self._card(THEME_ACCENT, '📖 Tamagtrex está en Modo Historia', [('Está viajando por un capítulo de Historia (4 h).', FG, 'normal')], buttons=[('Ver Historia', lambda: self.show('historia'), THEME_ACCENT)])
            return
        if not a.away() and not a.injured() and not a.sick():
            self._card(
                THEME_ACCENT,
                '⚡ Caza Relámpago (30 minutos · Premio Difícil)',
                [
                    ('3 salas rápidas de riesgo alto. Al volver cuenta un chiste gracioso, trae comida para el Botín y monedas balanceadas.', FG, 'normal'),
                    ('Gran Premio Relámpago muy difícil de conseguir (~12-24 % prob.): reliquia Platino/Leyenda y posible equipo T-Rex.', '#d4a359', 'bold'),
                ],
                buttons=[('⚡ Iniciar Caza 30m', lambda: a.start_expedition('rapida_30m'), THEME_ACCENT)],
            )
        orig_panel_expedicion(self)

    def panel_atributos(self):
        a = self.app
        attrs = a.state.setdefault('atributos', {k: 0 for k in ATRIBUTOS_DEF})
        mon = a.state.get('monedas', 0)
        atk, df, bon = a.combat_stats()
        self._note(f'Atributos MMO · {fmt(atk)} ATQ · {fmt(df)} DEF · {fmt(bon.get("hp_raid", 80))} HP · +{int(bon.get("xp", 0)*100)} % XP · +{int(bon.get("crit", 0)*100)} % Crit', THEME_ACCENT, 'bold', 9)
        for key, (name, icon, desc, _) in ATRIBUTOS_DEF.items():
            lvl = int(attrs.get(key, 0) or 0)
            c1, c5 = attr_multi_cost(key, lvl, 1), attr_multi_cost(key, lvl, 5)
            btns = [
                (f'+1 ({fmt(c1)} 🪙)', lambda k=key: a.upgrade_attribute(k, 1), THEME_ACCENT if mon >= c1 else '#4a6650'),
                (f'+5 ({fmt(c5)} 🪙)', lambda k=key: a.upgrade_attribute(k, 5), THEME_ACCENT2 if mon >= c5 else '#4a6650'),
            ]
            self._card(THEME_ACCENT if lvl > 0 else THEME_BORDER, f'{icon} {name}  ·  Nivel {lvl}', [(desc, FG, 'normal')], title_fg=FG, buttons=btns)

    def _helper_lines(helper):
        attrs = helper.get('atributos', {})
        lines = [(f"💪 FUE {attrs.get('fuerza', 0)} · 🏃 DES {attrs.get('destreza', 0)} · 🧠 INT {attrs.get('inteligencia', 0)} · ❤ SAL {attrs.get('salud', 0)}", THEME_ACCENT, 'bold')]
        for sid in helper.get('habilidades', []):
            sdata = HELPER_SKILLS.get(sid)
            if sdata:
                lines.append((f'✦ {sdata[0]}: {sdata[1]}', FG, 'normal'))
        return lines

    def panel_raid(self):
        a = self.app
        st = a.state
        raid = st.get('raid_activa')
        if isinstance(raid, dict):
            now = time.time()
            frac = max(0.0, min(1.0, (now - raid['inicio']) / max(1, raid['fin'] - raid['inicio'])))
            rem = max(0, int(raid['fin'] - now))
            hrs, rem_m = divmod(rem // 60, 60)
            fin_t = datetime.datetime.fromtimestamp(raid['fin']).strftime('%H:%M')
            res, helper = raid.get('res') or {}, raid.get('helper') or {}
            self._note(f"🛡 Raid en curso: {res.get('nombre', 'Raid')} ({int(frac * 100)} %) · Vuelve a las {fin_t} ({hrs} h {rem_m:02d} m)", THEME_ACCENT, 'bold', 10)
            pb = tk_mod.Canvas(self.inner, height=16, bg=BG2, highlightthickness=1, highlightbackground=THEME_BORDER)
            pb.pack(fill='x', padx=8, pady=(2, 8))
            pb.update_idletasks()
            pb.create_rectangle(0, 0, int(max(300, pb.winfo_width() or 540) * frac), 16, fill=THEME_ACCENT, width=0)
            self._card(THEME_ACCENT, f"🤝 Ayudante: {helper.get('nombre', 'Ayudante')}", _helper_lines(helper))
            seen = [s for s in res.get('salas', []) if s.get('f', 0) <= frac + 1e-9]
            log_lines = [(f"{s.get('i', '•')}  {s.get('t', '')}", FG, 'normal') for s in reversed(seen[-8:])] or [('Entrando en la zona jurásica...', DIM, 'italic')]
            self._card(THEME_ACCENT2, '📜 Diario en directo', log_lines)
            return

        helper = st.get('raid_helper')
        if not isinstance(helper, dict):
            helper = generate_random_helper(level_from_xp(st.get('xp', 0)))
            st['raid_helper'] = helper
        busy = a.away() or a.injured() or a.sick()
        self._note(f"Raids en tiempo real con ayudante aleatorio diferente cada vez · Completadas: {st.get('raids_ganadas', 0)}", THEME_ACCENT, 'bold', 9)
        self._card(THEME_ACCENT, f"🤝 Ayudante actual: {helper.get('nombre', 'Ayudante')}", _helper_lines(helper) + [('Al terminar la Raid se asignará otro ayudante con nuevos atributos y habilidades.', DIM, 'italic')], buttons=[] if busy else [('🎲 Otro ayudante', a.reroll_raid_helper, THEME_ACCENT2)])
        piso = st.get('piso', 1)
        for tid, (t_name, mins, n_salas, (m_lo, m_hi), xp_b, mat_r, n_obj, color, boss_n) in RAID_TIERS.items():
            lines = [(f'Jefe: {boss_n} · {n_salas} salas', FG, 'normal'), (f'Botín: {n_obj}+ objetos, ~{mat_r}+ materiales, {fmt(m_lo + piso*60)}-{fmt(m_hi + piso*60)} 🪙, +{fmt(xp_b)} XP.', THEME_ACCENT, 'bold')]
            self._card(color, f'🛡 {t_name} · {mins // 60} h', lines, buttons=[] if busy else [('⚔ ¡Iniciar Raid!', lambda t=tid: a.start_raid_expedition(t), color)])
        last = st.get('ultima_raid')
        if isinstance(last, dict):
            self._card(THEME_ACCENT, f"📔 Última Raid: {last.get('nombre', '')} ({last.get('fecha', '')})", [(f"+{fmt(last.get('monedas', 0))} 🪙 · +{fmt(last.get('xp', 0))} XP · {last.get('materiales_total', 0)} materiales", THEME_ACCENT, 'bold')] + [(r, FG, 'normal') for r in last.get('log', [])[-5:]])

    def panel_historia(self):
        a = self.app
        st = a.state
        done_cap = int(st.get('historia_cap', 0) or 0)
        all_caps = tamagtrex_story.ALL_HISTORIA_CAPITULOS
        main_total = len(tamagtrex_story.CAPITULOS_HISTORIA)
        exp_total = len(tamagtrex_story.CAPITULOS_EXPANSION)
        total_caps = len(all_caps)
        hist = st.get('historia_activa')

        if done_cap < main_total:
            self._note(f'📖 Historia Principal: {done_cap} / {main_total} capítulos (4 h c/u) · Al derrotar al Jefe Final (Cap. 20) desbloquearás la Expansión de 30 capítulos.', THEME_ACCENT, 'bold', 9)
        else:
            self._note(f'🌋 Expansión Desbloqueada: {done_cap - main_total} / {exp_total} capítulos de Expansión ({done_cap} / {total_caps} totales)', THEME_ACCENT, 'bold', 9)

        rem_xp = max(0, int(float(st.get('xp_boost_fin', 0.0) or 0.0) - time.time()))
        if rem_xp > 0:
            bh, bm = divmod(rem_xp // 60, 60)
            self._note(f'🧪 Poción XP de 4 Horas activa: +60 % XP en Historia, Mazmorras y Raids (quedan {bh} h {bm:02d} m).', THEME_ACCENT2, 'bold', 9)

        if done_cap >= main_total:
            self._card('#d4a359', f'🌋 {tamagtrex_story.EXPANSION_TITULO}', [(tamagtrex_story.EXPANSION_PROLOGO, FG, 'normal')], title_fg='#ffe49e')
        else:
            self._card(THEME_BORDER, '🔒 Expansión: Crónicas del Mundo Perdido (30 Capítulos)', [('Completa los primeros 20 capítulos y derrota al Jefe Final de la Historia para desbloquear su narración y 30 nuevos capítulos de 4 horas.', DIM, 'italic')], title_fg=DIM)

        tamagtrex_fx.draw_story_map_canvas(tk_mod, self.inner, done_cap, hist, total_caps, main_total, cur_theme, FONT)

        if isinstance(hist, dict):
            now = time.time()
            frac = max(0.0, min(1.0, (now - hist['inicio']) / max(1, hist['fin'] - hist['inicio'])))
            rem = max(0, int(hist['fin'] - now))
            hrs, rem_m = divmod(rem // 60, 60)
            fin_t = datetime.datetime.fromtimestamp(hist['fin']).strftime('%H:%M')
            self._card(THEME_ACCENT, f"📖 En viaje · Capítulo {hist['cap']}: {hist['titulo']} ({int(frac * 100)} %)", [(hist['intro'], FG, 'normal'), (f'Vuelta estimada a las {fin_t} (faltan {hrs} h {rem_m:02d} m).', THEME_ACCENT, 'bold')])
            pb = tk_mod.Canvas(self.inner, height=16, bg=BG2, highlightthickness=1, highlightbackground=THEME_BORDER)
            pb.pack(fill='x', padx=8, pady=(2, 8))
            pb.update_idletasks()
            pb.create_rectangle(0, 0, int(max(300, pb.winfo_width() or 540) * frac), 16, fill=THEME_ACCENT, width=0)
            seen = [s for s in hist.get('salas', []) if s.get('f', 0) <= frac + 1e-9]
            log_lines = [(f"{s['i']}  {s['t']}", FG, 'normal') for s in seen] or [('Tamagtrex acaba de emprender el capítulo...', DIM, 'italic')]
            self._card(THEME_ACCENT2, '📜 Crónica del capítulo en directo', log_lines)
        elif done_cap < total_caps:
            cap_num, titulo, intro, _, _, mon_b, xp_b, mat_r = all_caps[done_cap]
            busy = a.away() or a.injured() or a.sick()
            prefix = '🌋 Expansión · ' if cap_num > main_total else '📖 Historia · '
            lines = [(intro, FG, 'normal'), (f'Duración: 4 horas · Recompensa base: +{fmt(mon_b)} 🪙, +{fmt(xp_b)} XP, ~{mat_r} tiradas de materiales y botín.', THEME_ACCENT, 'bold')]
            if busy:
                lines.append(('Tamagtrex está ocupado o herido. Espera a que termine su tarea actual.', DIM, 'italic'))
            self._card(THEME_ACCENT, f'{prefix}Capítulo {cap_num}: {titulo}', lines, buttons=[] if busy else [('▶ Iniciar Capítulo (4 h)', a.start_story_chapter, THEME_ACCENT)])
        else:
            self._card(THEME_ACCENT, '🏆 ¡Historia + Expansión Completas (50 / 50)!', [('Has completado los 20 capítulos principales, derrotado al Señor de la Extinción y conquistado los 30 capítulos del Mundo Perdido.', FG, 'normal')])

        # Archive of completed chapters
        for cap_num, titulo, intro, _, epilogo, _, _, _ in reversed(all_caps[:done_cap]):
            self._card(THEME_BORDER, f'✔ Cap. {cap_num}: {titulo}', [(intro, DIM, 'italic'), (epilogo, FG, 'normal')], title_fg=THEME_ACCENT)

    # --- Duel Mode (1v1 or 2v2 with random Bot against Friend Code) ---
    def _duel_fighter_from_card(card, label=None):
        lv = max(1, int(card.get('lv', 1) or 1))
        st_idx = max(0, min(len(STAGES) - 1, int(card.get('e', 0) or 0)))
        name = label or str(card.get('n', 'T-Rex Rival') or 'T-Rex Rival')
        atk = int(card.get('atk', 0) or 0) or (10 + lv * 3 + st_idx * 5)
        df = int(card.get('df', 0) or 0) or (8 + lv * 2 + st_idx * 4)
        hp = int(card.get('hp', 0) or 0) or (80 + st_idx * 15 + lv * 10)
        fer = int(card.get('fer', 0) or 0)
        agi = int(card.get('agi', 0) or 0)
        return {
            'name': name, 'lv': lv, 'stage_idx': st_idx, 'stage': STAGES[st_idx][1],
            'atk': max(6, atk), 'df': max(2, df), 'hp': max(60, hp), 'max_hp': max(60, hp),
            'crit': min(0.45, 0.08 + fer * 0.015),
            'dodge': min(0.30, 0.04 + agi * 0.012),
        }

    def _generate_duel_bot(ref_lv, tag='Aliado'):
        lv = max(1, int(ref_lv) + random.randint(-2, 3))
        st_idx = min(len(STAGES) - 1, stage_for_level(lv))
        fuerza = random.randint(1, max(3, lv // 2 + 2))
        destreza = random.randint(1, max(3, lv // 2 + 2))
        salud = random.randint(1, max(3, lv // 2 + 2))
        agi = random.randint(0, max(2, lv // 3 + 1))
        fer = random.randint(0, max(2, lv // 3 + 1))
        atk = 8 + st_idx * 2 + fuerza * 4 + agi * 2 + fer * 3
        df = 6 + st_idx * 2 + destreza * 3 + agi * 2
        hp = 75 + st_idx * 14 + salud * 18 + fuerza * 5
        bname = f"🤖 Bot {random.choice(HELPER_NAMES)}"
        return {
            'name': f'{bname} ({tag})', 'lv': lv, 'stage_idx': st_idx, 'stage': STAGES[st_idx][1],
            'atk': atk, 'df': df, 'hp': hp, 'max_hp': hp,
            'crit': min(0.42, 0.08 + fer * 0.015),
            'dodge': min(0.28, 0.05 + agi * 0.012),
            'attrs': f'FUE {fuerza} · DES {destreza} · SAL {salud} · AGI {agi} · FER {fer}',
        }

    def _simulate_duel(team_a, team_b):
        for idx_a, f in enumerate(team_a):
            f['idx'] = idx_a
        for idx_b, f in enumerate(team_b):
            f['idx'] = idx_b
        log = []
        frames = []
        rnd_num = 1
        while rnd_num <= 20 and any(f['hp'] > 0 for f in team_a) and any(f['hp'] > 0 for f in team_b):
            order = [('A', f) for f in team_a if f['hp'] > 0] + [('B', f) for f in team_b if f['hp'] > 0]
            random.shuffle(order)
            for side, f in order:
                if f['hp'] <= 0:
                    continue
                t_side = 'B' if side == 'A' else 'A'
                foes = [e for e in (team_b if side == 'A' else team_a) if e['hp'] > 0]
                if not foes:
                    break
                target = random.choice(foes)
                if random.random() < target['dodge']:
                    txt = f"R{rnd_num}: {target['name']} esquiva el ataque de {f['name']}."
                    if len(log) < 12:
                        log.append(txt)
                    if len(frames) < 18:
                        frames.append({
                            'atk_side': side, 'atk_idx': f['idx'],
                            'target_side': t_side, 'target_idx': target['idx'],
                            'dmg': 0, 'crit': False, 'dodged': True,
                            'target_hp': target['hp'], 'txt': txt,
                        })
                    continue
                is_crit = random.random() < f['crit']
                mult = 1.6 if is_crit else 1.0
                dmg = max(5, int(f['atk'] * mult - target['df'] * 0.42 + random.randint(0, 6)))
                target['hp'] = max(0, target['hp'] - dmg)
                crit_s = ' 💥¡CRÍTICO!' if is_crit else ''
                txt = f"R{rnd_num}: {f['name']} muerde a {target['name']} (−{dmg} HP){crit_s}."
                if len(log) < 12:
                    log.append(txt)
                if len(frames) < 18:
                    frames.append({
                        'atk_side': side, 'atk_idx': f['idx'],
                        'target_side': t_side, 'target_idx': target['idx'],
                        'dmg': dmg, 'crit': is_crit, 'dodged': False,
                        'target_hp': target['hp'], 'txt': txt,
                    })
                if target['hp'] == 0 and len(log) < 14:
                    log.append(f"🦴 ¡{target['name']} cae derrotado!")
            rnd_num += 1
        a_alive = sum(1 for f in team_a if f['hp'] > 0)
        b_alive = sum(1 for f in team_b if f['hp'] > 0)
        if a_alive > 0 and b_alive == 0:
            winner = 'yo'
        elif b_alive > 0 and a_alive == 0:
            winner = 'rival'
        else:
            pa = sum(f['hp'] for f in team_a) / max(1, sum(f['max_hp'] for f in team_a))
            pb = sum(f['hp'] for f in team_b) / max(1, sum(f['max_hp'] for f in team_b))
            winner = 'yo' if pa > pb else ('rival' if pb > pa else 'empate')
        return winner, log, frames

    def patched_hunter_card(self):
        card = orig_hunter_card(self) if orig_hunter_card else {
            'n': self.state.get('alias') or 'Tamagtrex',
            'lv': level_from_xp(self.state.get('xp', 0)),
            'e': int(self.state.get('etapa', 0) or 0),
        }
        atk, df, bon = self.combat_stats()
        attrs = self.state.get('atributos', {})
        card['atk'] = int(atk)
        card['df'] = int(df)
        card['hp'] = int(bon.get('hp_raid', 80))
        card['fer'] = int(attrs.get('ferocidad', 0) or 0)
        card['agi'] = int(attrs.get('agilidad', 0) or 0)
        card['sue'] = int(attrs.get('suerte', 0) or 0)
        return card

    def open_duelo(self):
        self.open_panel('amigos')
        p = getattr(self, 'panel', None)
        if p is not None:
            p.subview['amigos'] = 'duelo'
            p.refresh(now=True)

    def run_duel(self, target, mode='1v1'):
        me_card = self.hunter_card()
        me_name = str(me_card.get('n') or 'Tu Tamagtrex')
        me_f = _duel_fighter_from_card(me_card, f'🦖 {me_name} (Tú)')

        rival_card = None
        if target == 'bot':
            bot_r = _generate_duel_bot(me_card.get('lv', 1), 'Rival')
            rival_f = bot_r
            rival_label = bot_r['name']
        elif isinstance(target, dict):
            rival_card = target
        elif isinstance(target, str):
            raw = ''.join(target.split())
            if not raw:
                return False, 'Pega un código de amigo o selecciona un rival.'
            if amigos_mod is None:
                return False, 'Módulo amigos no disponible.'
            try:
                rival_card = amigos_mod.read_code(raw)
            except Exception as exc:
                return False, str(exc)
            # Save parsed friend into Amigos list for convenience if not self
            if rival_card.get('n') and (rival_card.get('n') != me_card.get('n') or rival_card.get('k') != me_card.get('k')):
                friends = self.state.setdefault('amigos', {})
                rival_card['fecha'] = datetime.datetime.now().strftime('%d/%m/%Y')
                friends[rival_card['n']] = rival_card

        if rival_card is not None:
            rival_label = str(rival_card.get('n') or 'Amigo')
            rival_f = _duel_fighter_from_card(rival_card, f'🦖 {rival_label}')

        team_a = [me_f]
        team_b = [rival_f]
        if mode == '2v2':
            team_a.append(_generate_duel_bot(me_f['lv'], 'Bot Aliado'))
            team_b.append(_generate_duel_bot(rival_f['lv'], 'Bot Rival'))

        winner, log, frames = _simulate_duel(team_a, team_b)
        self.stats['duelos_jugados'] += 1
        reward_txt = ''
        if winner == 'yo':
            self.stats['duelos_ganados'] += 1
            self.state['monedas'] = int(self.state.get('monedas', 0) or 0) + 10
            self.stats['monedas_ganadas'] = int(self.stats.get('monedas_ganadas', 0) or 0) + 10
            self._skip_xp_boost = True
            try:
                self.add_xp(10)
            finally:
                self._skip_xp_boost = False
            self.snd.play('reto')
            self.happy_until = time.time() + 2.5
            reward_txt = '🏆 ¡Victoria! Ganaste +10 monedas y +10 XP.'
            self.say('🏆 ¡Duelo ganado! (+10 🪙 y +10 XP)', 5)
        elif winner == 'empate':
            self.snd.play('pop')
            reward_txt = '🤝 Empate técnico — sin premio esta vez.'
            self.say('🤝 ¡Qué duelo tan igualado!', 4)
        else:
            self.snd.play('nota1')
            reward_txt = f'💀 Derrota frente a {rival_label} — ¡a entrenar más!'
            self.say(f'¡{rival_label} pegó duro en el duelo!', 4)

        self._duel_just_ran = True
        self.state['ultimo_duelo'] = {
            'fecha': datetime.datetime.now().strftime('%H:%M:%S'),
            'mode': mode,
            'rival': rival_label,
            'winner': winner,
            'reward': reward_txt,
            'team_a': [{'name': f['name'], 'lv': f['lv'], 'stage_idx': f.get('stage_idx', 0), 'stage': f['stage'], 'atk': f['atk'], 'df': f['df'], 'hp': f['hp'], 'max_hp': f['max_hp'], 'attrs': f.get('attrs', '')} for f in team_a],
            'team_b': [{'name': f['name'], 'lv': f['lv'], 'stage_idx': f.get('stage_idx', 0), 'stage': f['stage'], 'atk': f['atk'], 'df': f['df'], 'hp': f['hp'], 'max_hp': f['max_hp'], 'attrs': f.get('attrs', '')} for f in team_b],
            'log': log,
            'frames': frames,
        }
        self._check_new_achievements()
        self._refresh_panel()
        return True, reward_txt

    def patched_panel_juegos(self):
        orig_panel_juegos(self)
        st = self.app.state
        busy = self.app.away()
        rpg_st = st.get('rpg') if isinstance(st.get('rpg'), dict) else {}
        z_st = st.get('rpg_zelda') if isinstance(st.get('rpg_zelda'), dict) else {}
        ut_st = st.get('rpg_undertale') if isinstance(st.get('rpg_undertale'), dict) else {}
        tac_st = st.get('rpg_tactics') if isinstance(st.get('rpg_tactics'), dict) else {}
        rpg_cards = (
            ('rpg', '#ffd24c', '🌌⚔ CRÓNICAS DE SAURIA — RPG Pokémon + Final Fantasy',
             'Aventura 2D híbrida: explora 6 zonas de Sauria, recluta 8 dinos aliados y frena a TERRA-X Corp. con drama y humor.',
             f"Capítulo {int(rpg_st.get('chapter', 1) or 1)}/6 · Jefes derrotados: {len(rpg_st.get('bosses_defeated', []))}/6 · Dinodex: {len(rpg_st.get('dinodex', ['trex_hero'])) if rpg_st else 1}/9",
             '🌌 Jugar Crónicas de Sauria'),
            ('rpg_zelda', '#4cff7a', '🗡🌌 LA LEYENDA DE SAURIA — RPG Acción estilo Zelda',
             'Acción top-down: rompe jarrones, vuela muros con bombas, dispara el Arco de Sílex, toca la Ocarina y vence a Ganon-Bot.',
             f"Corazones máx.: {int(z_st.get('max_hearts', 6) or 6) // 2} · Reliquias: {len(z_st.get('chests', []))}/6 · Ganon-Bot: {'Derrotado' if z_st.get('ganon_defeated') else 'Activo'}",
             '🗡 Jugar Leyenda de Sauria'),
            ('rpg_undertale', '#c77dff', '🖤💀 SAURIA-TALE — RPG Moral + Esquiva estilo Undertale',
             '¿Colmillo o Abrazo? Usa ACTUAR + PERDONAR, esquiva ataques con tu corazón ♥ y escucha el juicio final de Sans-Raptor.',
             f"Ruta: {'Pacifista' if int(ut_st.get('killed', 0) or 0) == 0 else 'Guerrero'} · 🤝 Perdonados: {int(ut_st.get('spared', 0) or 0)} · Final: {ut_st.get('ending') or 'En curso'}",
             '💀 Jugar Sauria-Tale'),
            ('rpg_tactics', '#38bdf8', '🛡🔥 T-REX EMBLEM — RPG Táctico (Fire Emblem / Chrono / Souls)',
             'Estrategia por casillas en 5 eras temporales: Triángulo de Armas (⚔>🪓>🔱), Combo Doble Chrono y Fogatas Estus.',
             f"Era actual: {int(tac_st.get('stage', 0) or 0) + 1}/5 · Batallas ganadas: {int(tac_st.get('wins', 0) or 0)} · Estus: {int(tac_st.get('estus', 3) or 3)}",
             '🛡 Jugar T-Rex Emblem'),
        )
        for r_kind, r_col, r_title, r_desc, r_prog, r_btn in rpg_cards:
            lines = [(r_desc, FG, 'normal'), (r_prog, r_col, 'bold')]
            if busy:
                lines.append(('Está en una expedición, raid o capítulo. Espera a que vuelva.', DIM, 'italic'))
            btns = [] if busy else [(r_btn, lambda k=r_kind: self.app.start_window_game(k), r_col)]
            self._card(r_col, r_title, lines, title_fg=r_col, buttons=btns)

        for kind, title, desc, rkey, rlbl in tamagtrex_games.GAME_CARDS:
            lines = [(desc, FG, 'normal'), (f'{rlbl}: {fmt(st.get(rkey, 0))}', THEME_ACCENT, 'bold')]
            if busy:
                lines.append(('Está en una expedición, raid o capítulo. Espera a que vuelva.', DIM, 'italic'))
            btns = [] if busy else [('Jugar', lambda k=kind: self.app.start_window_game(k), THEME_ACCENT)]
            self._card(THEME_ACCENT2, title, lines, title_fg=FG, buttons=btns)

    orig_panel_amigos = getattr(Panel, '_amigos', None)

    def patched_panel_amigos(self):
        sub = self._subtabs('amigos', (('comparar', '🏆 Amigos y Códigos'), ('duelo', '⚔ Modo Duelo')), THEME_ACCENT)
        if sub == 'duelo':
            self._duelo()
            return
        if orig_panel_amigos:
            orig_panel_amigos(self)

    def panel_duelo(self):
        a = self.app
        st = a.state
        me = a.hunter_card()
        self._note(
            f"⚔ Modo Duelo T-Rex (1v1 o 2v2 con Bot aleatorio) · El vencedor gana +10 monedas y +10 XP · Victorias: {int(a.stats.get('duelos_ganados', 0) or 0)}",
            THEME_ACCENT, 'bold', 9,
        )
        self._card(
            THEME_ACCENT,
            f"🦖 Tu T-Rex: {me.get('n', 'Tamagtrex')} (Nv.{me.get('lv', 1)} · {STAGES[min(len(STAGES)-1, int(me.get('e', 0)))][1]})",
            [(f"⚔ ATQ {me.get('atk', 10)} · 🛡 DEF {me.get('df', 8)} · ❤ HP {me.get('hp', 80)} · 🔥 FER {me.get('fer', 0)} · 💨 AGI {me.get('agi', 0)}", FG, 'bold')],
            buttons=[('📋 Copiar mi código', self._copy_code, THEME_ACCENT2)] if hasattr(self, '_copy_code') else [],
        )

        # Paste friend code box & immediate 1v1 / 2v2 buttons
        box = tk_mod.Frame(self.inner, bg=BG2, padx=10, pady=8)
        box.pack(fill='x', padx=8, pady=(4, 8))
        tk_mod.Label(box, text='⚔ Reta a un amigo pegando su código (MORD1-...):', bg=BG2, fg=THEME_ACCENT, font=(FONT, 9, 'bold')).pack(anchor='w')
        self.duel_code_txt = tk_mod.Text(box, height=3, bg=BG, fg=FG, insertbackground=FG, font=(FONT, 9), relief='flat')
        self.duel_code_txt.pack(fill='x', pady=4)
        self.duel_msg = tk_mod.Label(box, text='', bg=BG2, fg=THEME_RED, font=(FONT, 9, 'italic'))
        self.duel_msg.pack(anchor='w')

        def _paste_duel():
            try:
                t = self.win.clipboard_get()[:4000]
                self.duel_code_txt.delete('1.0', 'end')
                self.duel_code_txt.insert('1.0', t)
            except Exception:
                pass

        def _fight_code(mode):
            code_s = self.duel_code_txt.get('1.0', 'end').strip()
            ok, msg = a.run_duel(code_s, mode)
            if not ok and self.duel_msg is not None:
                self.duel_msg.config(text=f'✖ {msg}')

        brow = tk_mod.Frame(box, bg=BG2)
        brow.pack(fill='x', pady=(2, 0))
        self._btn(brow, '📥 Pegar código', _paste_duel, '#c9d1e0')
        self._btn(brow, '⚔ Duelo 1 vs 1', lambda: _fight_code('1v1'), THEME_ACCENT)
        self._btn(brow, '⚔⚔ Duelo 2 vs 2 (+Bots)', lambda: _fight_code('2v2'), THEME_ACCENT2)

        # Quick duel against random Bot T-Rex
        self._card(
            THEME_BORDER,
            '🤖 Sparring rápido contra Bot T-Rex aleatorio',
            [('Útil para probar tu fuerza al instante o cuando no tengas un código de amigo a mano.', DIM, 'normal')],
            buttons=[
                ('🤖 Bot 1 vs 1', lambda: a.run_duel('bot', '1v1'), THEME_ACCENT),
                ('🤖🤖 Bot 2 vs 2', lambda: a.run_duel('bot', '2v2'), THEME_ACCENT2),
            ],
            title_fg=FG,
        )

        # Saved friends list for 1-click duels
        friends = st.get('amigos', {}) or {}
        if friends:
            self._note('🤝 Amigos guardados (duelo directo 1v1 o 2v2):', THEME_ACCENT, 'bold', 9)
            for fn, fdata in friends.items():
                if not isinstance(fdata, dict):
                    continue
                fc_s = _duel_fighter_from_card(fdata, fn)
                self._card(
                    THEME_BORDER,
                    f"🦖 {fn} (Nv.{fdata.get('lv', 1)} · {fdata.get('l', 0)} logros)",
                    [(f"⚔ ATQ {fc_s['atk']} · 🛡 DEF {fc_s['df']} · ❤ HP {fc_s['hp']}", FG, 'normal')],
                    buttons=[
                        ('⚔ 1 vs 1', lambda d=fdata: a.run_duel(d, '1v1'), THEME_ACCENT),
                        ('⚔⚔ 2 vs 2', lambda d=fdata: a.run_duel(d, '2v2'), THEME_ACCENT2),
                    ],
                    title_fg=FG,
                )

        # Latest Duel Result + Live Animated Arena
        last = st.get('ultimo_duelo')
        if isinstance(last, dict):
            just_ran = bool(getattr(a, '_duel_just_ran', False))
            a._duel_just_ran = False
            arena_data = last if just_ran else {**last, 'frames': []}
            tamagtrex_fx.render_duel_arena(tk_mod, self.inner, arena_data, g.get('sprites'), cur_theme, FONT, self)
            def _replay_duel():
                a._duel_just_ran = True
                self.refresh(now=True)
            w_col = cur_theme['accent'] if last.get('winner') == 'yo' else (cur_theme['red'] if last.get('winner') == 'rival' else '#d4a359')
            lines = [(f"{last.get('reward', '')} ({last.get('fecha', '')})", w_col, 'bold')]
            lines.append(('— Tu Bando —', cur_theme['accent'], 'bold'))
            for f in last.get('team_a', []):
                attr_s = f" [{f['attrs']}]" if f.get('attrs') else ''
                lines.append((f"{f['name']} · HP {f['hp']}/{f['max_hp']} · ATQ {f['atk']} · DEF {f['df']}{attr_s}", cur_theme['fg'], 'normal'))
            lines.append(('— Bando Rival —', cur_theme['red'], 'bold'))
            for f in last.get('team_b', []):
                attr_s = f" [{f['attrs']}]" if f.get('attrs') else ''
                lines.append((f"{f['name']} · HP {f['hp']}/{f['max_hp']} · ATQ {f['atk']} · DEF {f['df']}{attr_s}", cur_theme['fg'], 'normal'))
            lines.append(('— Crónica del Combate —', cur_theme['accent2'], 'bold'))
            for r in last.get('log', []):
                lines.append((r, cur_theme['dim'], 'normal'))
            r_btns = [('▶ Repetir combate', _replay_duel, cur_theme['accent2'])] if last.get('frames') else []
            self._card(w_col, f"🏟 Resultado del último Duelo ({last.get('mode', '1v1')})", lines, title_fg=w_col, buttons=r_btns)

    Pet.hunter_card = patched_hunter_card
    Pet.open_duelo = open_duelo
    Pet.run_duel = run_duel
    if orig_check_updates:
        Pet.check_updates = patched_check_updates
    Pet.set_update_repo = set_update_repo
    Pet.export_update_manifest = export_update_manifest

    orig_panel_ajustes = getattr(Panel, '_ajustes', None)

    def patched_panel_ajustes(self):
        if orig_panel_ajustes:
            orig_panel_ajustes(self)
        # Remove the redundant default italic version line so only the final footer shows below
        try:
            for ch in list(self.inner.winfo_children()):
                if isinstance(ch, tk_mod.Label) and str(ch.cget('text') or '').startswith('TamaGT-rex versión'):
                    ch.destroy()
        except Exception:
            pass
        a = self.app
        cur_tid = str(a.state.get('tema', tamagtrex_fx.DEFAULT_THEME) or tamagtrex_fx.DEFAULT_THEME)
        self._card(
            cur_theme['accent'],
            f"🎨 Tema visual ({cur_theme['label']})",
            [(f"Elige entre {len(tamagtrex_fx.THEMES)} estilos de colores al instante sin perder rendimiento.", cur_theme['fg'], 'normal')],
            buttons=[('☄ Probar evento sorpresa', a.trigger_surprise_event, cur_theme['gold'])],
            title_fg=cur_theme['accent'],
        )
        tgrid = tk_mod.Frame(self.inner, bg=cur_theme['bg2'], padx=8, pady=8)
        tgrid.pack(fill='x', padx=8, pady=(0, 8))
        for col_i in range(4):
            tgrid.columnconfigure(col_i, weight=1, uniform='themes')
        for idx_t, (tkey, tdata) in enumerate(tamagtrex_fx.THEMES.items()):
            short_n = tdata['label'].split(' (', 1)[0]
            if tkey == cur_tid:
                short_n = f'{short_n} ✔'
            b = tk_mod.Button(
                tgrid, text=short_n, command=lambda tid=tkey: a.set_theme(tid),
                bg=tdata['accent'], fg=tdata['bg'], activebackground=tdata['accent2'],
                activeforeground=tdata['bg'], relief='flat', cursor='hand2',
                font=(FONT, 8, 'bold'), padx=6, pady=4,
            )
            b.grid(row=idx_t // 4, column=idx_t % 4, sticky='ew', padx=3, pady=3)
        ubox = tk_mod.Frame(self.inner, bg=cur_theme['bg2'], padx=10, pady=8)
        ubox.pack(fill='x', padx=8, pady=(8, 6))
        try:
            _uph = tamagtrex_fx.get_icon_photo(tk_mod, 'ui_nube', scale=2, bg=cur_theme['bg2'])
            self._card_imgs.append(_uph)
            tk_mod.Label(ubox, image=_uph, bg=cur_theme['bg2']).pack(side='left', padx=(0, 8))
        except Exception:
            pass
        self._btn(ubox, '🔄 Buscar actualización', lambda: a.check_updates(manual=True), cur_theme['accent'])

        tk_mod.Label(
            self.inner,
            text='✨ Agradecimientos a @Nat y su inspiración de "Mordisquitos", porque sin él, no hubiese sido posible mi alocada idea de crear TamaGT-Rex.',
            bg=cur_theme['bg'], fg=cur_theme['accent'], font=(FONT, 9, 'italic'),
            wraplength=max(260, int(getattr(self, 'wrap', 580)) - 24), justify='left',
        ).pack(anchor='w', padx=10, pady=(8, 4))
        tk_mod.Label(
            self.inner,
            text=f"🦖 TamaGT-rex by Plodi · {g.get('VERSION', 'V1.0.0')}",
            bg=cur_theme['bg'], fg=cur_theme['accent'], font=(FONT, 10, 'bold'),
        ).pack(anchor='w', padx=10, pady=(0, 12))

    # --- Visual Pixel-Art Sticker Album (42 custom 12x12 sprites rendered via tk.PhotoImage) ---
    CROMO_ART = {
        'rata': ({'K':'#121216','B':'#8f7b6e','b':'#5e4f45','P':'#ff8fa3','E':'#ff3b3b'}, [
            '............', '..KK....KK..', '.KPKK..KKPK.', '.KBBBBBBBBK.', 'KBBBBEEBBBK.', 'KBBBBBBBPBK.',
            '.KBBBBBBBBK.', '..KbbbbbbK..', '..KbbbbbbKK.', '.KbbbbbbK..K', '..KK..KK....', '............',
        ]),
        'slime': ({'K':'#121216','B':'#7a4f2d','H':'#b57e4c','W':'#ffffff'}, [
            '............', '....KKKK....', '..KKHHHHKK..', '.KHHHHHHHHK.', '.KHHWKKWWHK.', 'KHHHBKKBBHHK',
            'KBBBBBBBBBBK', 'KBBBBBBBBBKK', '.KBBBBBBBBK.', '..KKKKKKKK..', '............', '............',
        ]),
        'polilla': ({'K':'#121216','W':'#cfd6c9','b':'#8a9183','Y':'#e8d274'}, [
            '............', '.KKK....KKK.', 'KWWWK..KWWWK', 'KWbWKYYKWbWK', 'KWbWKYYKWbWK', '.KKWKYYKWKK.',
            '..KKYYYYKK..', '..KWKYYKWK..', '.KWWKYYKWWK.', '.KKKK..KKKK.', '............', '............',
        ]),
        'goblin': ({'K':'#121216','G':'#4ca64c','g':'#2e6e2e','E':'#ffe64d','H':'#3b78b8'}, [
            '............', '...KKKKKK...', 'KKGGGGGGGGKK', 'KGGEEGGEEGGK', '.KGGGGGGGGK.', '.KGGKKKKGGK.',
            '..KggggggK..', '.KHHHHHHHHK.', '.KHHHHHHHHK.', '..KK....KK..', '............', '............',
        ]),
        'esqueleto': ({'K':'#121216','W':'#edf2f7','S':'#b8c4d0','R':'#ff5c5c'}, [
            '....KKKK....', '...KWWWWK...', '..KWWKKWWK..', '..KWKRRKWK..', '..KWWWWWWK..', '...KSSSSK...',
            '..KKKKKKKK..', '...KWKKWK...', '..KKWWWWKK..', '...KSSSSK...', '..KK....KK..', '............',
        ]),
        'murcielago': ({'K':'#121216','P':'#4a3b5c','G':'#4cff7a','O':'#ff8c24'}, [
            '............', '...KK..KK...', '...KPPPPK...', 'KK.KPGGPK.KK', 'KPKKPPPPKKPK', 'KPPKPPPPKPPK',
            'KPPKOPPOKPPK', '.KK.KPPK.KK.', '....KPPK....', '...KK..KK...', '............', '............',
        ]),
        'gnomo': ({'K':'#121216','R':'#e04848','W':'#ffffff','C':'#f0c090','B':'#4a7fd4'}, [
            '.....KK.....', '....KRRK....', '...KRRRRK...', '..KRRRRRRK..', '..KCCCCCCK..', '..KCKCCKCK..',
            '..KWWWWWWK..', '...KWWWWK...', '..KBBBBBBK..', '..KK....KK..', '............', '............',
        ]),
        'zombi': ({'K':'#121216','G':'#649e5c','S':'#4a607a','B':'#d9d9d9','R':'#d94848'}, [
            '...KKKKKK...', '..KGGGGGGK..', '..KGKRRKGK..', '..KGGGGGGK..', '..KGGKKGGK..', '..KSSSSSSK..',
            '.KSSSSSSSSK.', '..KSSSSSSK..', '..KBBBBBBK..', '..KK....KK..', '............', '............',
        ]),
        'araña': ({'K':'#121216','D':'#2d2d38','R':'#ff3b3b','W':'#a8e6ff'}, [
            '............', '.K........K.', '..K.KKKK.K..', 'K..KDDDDK..K', '.KKDRRRRDKK.', 'K.KDDDDDDK.K',
            '.K.KDDDDK.K.', 'K...KKKK...K', '..K......K..', '.K........K.', '............', '............',
        ]),
        'spam': ({'K':'#121216','Y':'#ffd166','G':'#c9972c','W':'#ffffff','R':'#ff4d4d'}, [
            '....KKKK....', '..KKYYYYKK..', '..KYGGGGYK..', '.KKKKKKKKKK.', '.KWWWWWWWWK.', '.KWWRWWWRWK.',
            '.KWWWWWWWWK.', '.KWKKKKKKWK.', '.KWWWWWWWWK.', '.KKKKKKKKKK.', '............', '............',
        ]),
        'troll': ({'K':'#121216','B':'#5f7a58','b':'#3d5238','T':'#f2ead3','R':'#ff5c5c'}, [
            '...KKKKKK...', '..KBBBBBBK..', '.KBBKRRKBBK.', '.KBBBBBBBBK.', '.KBKBBBBKBK.', '.KBTKKKKTBK.',
            '..KbbbbbbK..', '.KbbbbbbbbK.', '.KbbbbbbbbK.', '..KKK..KKK..', '............', '............',
        ]),
        'golem': ({'K':'#121216','W':'#f4f1e6','S':'#cfc8b4','G':'#4cff7a'}, [
            '..KKKKKKKK..', '..KWWWWWWK..', '..KWKGGKWK..', '.KWWWWWWWWK.', 'KWWSSSSSSWWK', 'KWWSWWWWWSWK',
            'KWWSSSSSSWWK', '.KWWWWWWWWK.', '..KSSKKSSK..', '..KKK..KKK..', '............', '............',
        ]),
        'fantasma': ({'K':'#121216','C':'#b8f2ff','W':'#ffffff','B':'#214e66'}, [
            '....KKKK....', '...KWWWWK...', '..KWWCCWWK..', '..KCBKKBCK..', '..KCCCCCCK..', '.KCCCCCCCCK.',
            '.KCCCCCCCCK.', '.KCCCCCCCCK.', '.KC.KCCK.CK.', '....K..K....', '............', '............',
        ]),
        'lagarto': ({'K':'#121216','G':'#3bbf64','g':'#22783d','Y':'#ffe066','R':'#ff4d4d'}, [
            '..KKKKKKKK..', '.KGGGGGGGGK.', '.KGKYYKKGGK.', '.KGGGGGGGGK.', '..KGKRRKGK..', '..KggggggK..',
            '.KGGGGGGGGK.', '.KggGGGGggK.', '..KKg..gKK..', '............', '............', '............',
        ]),
        'minotauro': ({'K':'#121216','W':'#f5eedc','B':'#78442a','R':'#ff3b3b','Y':'#ffd166'}, [
            'KK........KK', 'KWK.KKKK.KWK', '.KWKBBBBKWK.', '..KBRBBRBK..', '..KBBBBBBK..', '..KBYYYYBK..',
            '.KBBBBBBBBK.', '.KBBBBBBBBK.', '..KKK..KKK..', '............', '............', '............',
        ]),
        'ogro': ({'K':'#121216','G':'#4f8042','C':'#7ad4ff','W':'#ffffff','R':'#ff5c5c'}, [
            '..KKKKKKKK..', '.KCCCCCCCCK.', '.KCCWWWWCCK.', '.KGGGGGGGGK.', '.KGGKRRKGGK.', '.KGGGGGGGGK.',
            'KGGCCCCCCGGK', '.KGGGGGGGGK.', '..KKK..KKK..', '............', '............', '............',
        ]),
        'sirena': ({'K':'#121216','C':'#5ee6ff','P':'#f2c2a2','G':'#28c755','Y':'#ffd166'}, [
            '...KKKKKK...', '..KCCCCCCK..', '..KCPPPPCK..', '..KCPKKPCK..', '...KPPPPK...', '..KGGGGGGK..',
            '..KGGYYGGK..', '...KGGGGK...', '....KGGK....', '..KKGGGGKK..', '............', '............',
        ]),
        'liche': ({'K':'#121216','P':'#8e44ad','G':'#4cff7a','W':'#e6edf5'}, [
            '...KKKKKK...', '..KPPPPPPK..', '.KPPWWWWPPK.', '.KPWKGGKWPK.', '..KWWWWWWK..', '..KPPPPPPK..',
            '.KPPPPPPPPK.', '.KP.KPPK.PK.', '..K.KPPK.K..', '....KKKK....', '............', '............',
        ]),
        'basilisco': ({'K':'#121216','B':'#1e6bff','b':'#113fa6','W':'#ffffff','Y':'#ffe64d'}, [
            '....KKKK....', '..KKBBBBKK..', '.KBBYKKYBBK.', '.KBBBBBBBBK.', '..KBBWWBBK..', '..KbbbbbbK..',
            '.KBBBBBBBBK.', 'KBB.KbbK.BBK', '.KK..KK..KK.', '............', '............', '............',
        ]),
        'hidra': ({'K':'#121216','G':'#2eb85c','g':'#176933','R':'#ff4d4d'}, [
            '.KK..KK..KK.', 'KGGKKGGKKGGK', 'KGRKKGRKKGRK', '.KGK.KGK.KGK', '..KGGGGGGK..', '..KggggggK..',
            '.KGGGGGGGGK.', '.KggggggggK.', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'dragon': ({'K':'#121216','R':'#cc2936','O':'#ff8533','Y':'#ffd166'}, [
            'KK........KK', 'KRK.KKKK.KRK', '.KRKRRRRKRK.', '..KRYKKYRK..', '..KRRRRRRK..', 'KKROOOOOORKK',
            'KRRRRRRRRRRK', '.KRRRRRRRRK.', '..KKK..KKK..', '............', '............', '............',
        ]),
        'kraken': ({'K':'#121216','P':'#c259b6','p':'#7a2e72','Y':'#ffd166'}, [
            '...KKKKKK...', '..KPPPPPPK..', '.KPPPPPPPPK.', '.KPPYKKYPPK.', '..KPPPPPPK..', '.KppppppppK.',
            'KP.KP..PK.PK', 'K..KP..PK..K', '.K.K....K.K.', '............', '............', '............',
        ]),
        'vampiro': ({'K':'#121216','D':'#1f1f2e','R':'#ff2e4c','W':'#e6e6f0','C':'#4cff7a'}, [
            '..KKKKKKKK..', '.KDDDDDDDDK.', '.KDWWWWWWK..', '.KDWKRRKWDK.', '.KDDDDDDDDK.', 'KDRDDDDDDRDK',
            'KDRDDDDDDRDK', '.KDDDDDDDDK.', '..KKC..CKK..', '............', '............', '............',
        ]),
        'titan': ({'K':'#121216','R':'#d93838','O':'#f27d24','G':'#4a4e57','W':'#ffffff'}, [
            '.KKKKKKKKKK.', 'KGGGGGGGGGGK', 'KRRRRRRRRRRK', 'KRWWKKKKWWRK', 'KRRRRRRRRRRK', 'KGOOOOOOOOGK',
            'KGGGGGGGGGGK', 'KGG.KKKK.GGK', 'KGG......GGK', '.KK......KK.', '............', '............',
        ]),
        'nigromante': ({'K':'#121216','G':'#28c755','D':'#22262e','C':'#7fe3e0'}, [
            '...KKKKKK...', '..KDDDDDDK..', '.KDDCCCCDDK.', '.KDCKKKKCDK.', '..KDDDDDDK..', '.KDDGGGGDDK.',
            'KDDDDGGDDDDK', '.KDDDDDDDDK.', '..KKK..KKK..', '............', '............', '............',
        ]),
        'demonio': ({'K':'#121216','R':'#c91e2a','Y':'#ffe64d','D':'#4a0b12'}, [
            '.KK......KK.', '.KRK.KK.KRK.', '..KRRRRRRK..', '..KRYKKYRK..', '..KRRRRRRK..', '.KDDDDDDDDK.',
            'KRRRRRRRRRRK', '.KRRKKKKRRK.', '..KK....KK..', '............', '............', '............',
        ]),
        'dios_lag': ({'K':'#121216','G':'#4cff7a','C':'#28c755','D':'#142419'}, [
            '..KKKKKKKK..', '.KGGGGGGGGK.', '.KGDKGGKDGK.', '.KGGCCCCGGK.', '.KGGGGGGGGK.', '..KKDDDDKK..',
            '.KGGCCCCGGK.', '.KGDGGGGDGK.', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'corrupto': ({'K':'#121216','M':'#ff3bd4','C':'#3bf0ff','G':'#4cff7a','W':'#ffffff'}, [
            '.KK.KKK.KK..', 'KMMKCCCKGGK.', 'KM.KWWWK.GK.', 'KCCKMMMKCCK.', '.KKGKKKCKK..', 'KGGKMMMKCCK.',
            'KM.KCCCKWWK.', '.KK.KKK.KK..', '.K.K...K.K..', '............', '............', '............',
        ]),
        'jefe_0': ({'K':'#121216','G':'#c8d0d8','D':'#59626d','W':'#ffffff','R':'#ff3b3b'}, [
            '...KKKKKK...', '..KWWWWWWK..', '.KKKKKKKKKK.', 'KGGGGGGGGGGK', 'KGRGGGGGGGGK', 'KGGGGGGGGGGK',
            '.KKKKKKKKKK.', '..KDDDDDDK..', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'jefe_1': ({'K':'#121216','R':'#e03e3e','Y':'#ffd166','W':'#ffffff'}, [
            '..KKKKKKKK..', '.KRRRRRRRRK.', '.KRYYYYYYRK.', '.KRYKWWKYRK.', '.KRYKWWKYRK.', '..KRRRRRRK..',
            '..KRRYYRRK..', '...KRRRRK...', '....KKKK....', '............', '............', '............',
        ]),
        'jefe_2': ({'K':'#121216','G':'#4cff7a','D':'#1a261e','Y':'#ffd166'}, [
            '............', 'KKKKKKKKKKKK', 'KGGGGGGGGGDK', 'KGGGGGGGGGYK', 'KGGGGGGGGGDK', 'KKKKKKKKKKKK',
            '..KDDDDDDK..', '..KYY..YYK..', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'jefe_3': ({'K':'#121216','S':'#c9d1e0','W':'#ffffff','B':'#182028'}, [
            '....KKKK....', '...KSSSSK...', '..KSK..KSK..', '..KSWWWWKSK.', '..KSKBKKBSK.', '..KSSSSSSK..',
            '..KSK..KSK..', '..KSK..KSK..', '...KSSSSK...', '....KKKK....', '............', '............',
        ]),
        'jefe_4': ({'K':'#121216','B':'#2478ff','W':'#ffffff','Y':'#ffd166'}, [
            '..KKKKKKKK..', '.KBBBBBBBBK.', '.KBWWWWWWBK.', '.KBWBBBBWBK.', '.KBWYKKYWBK.', '.KBBBBBBBBK.',
            '..KKKKKKKK..', '...KBBBBK...', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'jefe_5': ({'K':'#121216','Y':'#ffd166','P':'#b56bff','W':'#ffffff'}, [
            '.K..KKKK..K.', '.KYKYYYYKYK.', '..KKKKKKKK..', '.KPPPPPPPPK.', '.KPWKKKKWPK.', '.KPPPPPPPPK.',
            '..KPPPPPPK..', '...KKKKKK...', '............', '............', '............', '............',
        ]),
        'jefe_6': ({'K':'#121216','W':'#f4f7fa','R':'#ff3b3b','S':'#b8c4d0'}, [
            '.KKKKKKKKKK.', 'KWWWWWWWWWWK', 'KWRWWWWWWRWK', 'KWWWRRRRWWWK', 'KWWWWWWWWWWK', 'KSSSSSSSSSSK',
            '.KWWWWWWWWK.', '.KSSK..KSSK.', '..KK....KK..', '............', '............', '............',
        ]),
        'jefe_7': ({'K':'#121216','D':'#2d333b','Y':'#ffd166','S':'#8b949e'}, [
            '....KKKK....', '...KYYYYK...', '..KDDDDDDK..', '..KDDDDDDK..', '...KSSSSK...', '....KDDK....',
            '...KDDDDK...', '..KDDK.KDDK.', '.KDDK...KDDK', '..KK.....KK.', '............', '............',
        ]),
        'jefe_final': ({'K':'#121216','G':'#4cff7a','D':'#151f18','Y':'#ffd166'}, [
            '.K..KKKK..K.', '.KYKYYYYKYK.', '..KDDDDDDK..', '.KDDGKKGDDK.', '.KDDDDDDDDK.', 'KDDDGGGGDDDK',
            'KDDDDDDDDDDK', '.KDDDDDDDDK.', '..KKK..KKK..', '............', '............', '............',
        ]),
        'esp_bartolo': ({'K':'#121216','W':'#f5f7fa','B':'#6e4e35','G':'#4cff7a'}, [
            '...KKKKKK...', '..KBBBBBBK..', '..KWWWWWWK..', '..KWKGGKWK..', '..KWWWWWWK..', '...KWWWWK...',
            '..KKKKKKKK..', '.KBBBBBBBBK.', '..KK....KK..', '............', '............', '............',
        ]),
        'esp_cerradura': ({'K':'#121216','Y':'#ffd166','G':'#c9972c','R':'#ff4d4d'}, [
            '..KKKKKKKK..', '.KYYYYYYYYK.', '.KYYKKKKYYK.', '.KYKRRRRKYK.', '.KGGGGGGGGK.', '.KGGGKKGGGK.',
            '.KGGGKKGGGK.', '.KGGGGGGGGK.', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'esp_mercader': ({'K':'#121216','P':'#3b2a54','G':'#4cff7a','Y':'#ffd166'}, [
            '....KKKK....', '...KPPPPK...', '..KPPPPPPK..', '.KPPKKKKPPK.', '.KPKYKKYKPK.', '.KPPPPPPPPK.',
            '..KPPPPPPK..', '.KPPPPPPPPK.', '..KKKKKKKK..', '............', '............', '............',
        ]),
        'esp_holo': ({'K':'#121216','B':'#4cff7a','b':'#28c755','H':'#b8ffd0','G':'#ffd166','W':'#ffffff'}, [
            '...KKKKKK...', '..KHHHHHHK..', '.KHBBBBBBHK.', '.KBWKKKKWBK.', '.KBBBBBBBBK.', '.KBBGGGGGBK.',
            'KKBBBBGGGGBK', '.KbbBBBBBBK.', '..KbbbbbbK..', '...KK..KK...', '............', '............',
        ]),
        'esp_sistema': ({'K':'#121216','C':'#5ee6ff','G':'#4cff7a','W':'#ffffff'}, [
            '..KKKKKKKK..', '.KCCCCCCCCK.', '.KCWWKKWWCK.', '.KCCCCCCCCK.', '.KCWWWWWWCK.', '.KCCCCCCCCK.',
            '..KKKKKKKK..', '...KGGGGK...', '..KKKKKKKK..', '............', '............', '............',
        ]),
    }

    _CROMO_PHOTO_CACHE = {}

    def _get_cromo_photo(cid, unlocked, rar_hex, scale=4):
        ckey = (cid, bool(unlocked), rar_hex, scale)
        if ckey in _CROMO_PHOTO_CACHE:
            return _CROMO_PHOTO_CACHE[ckey]
        art = CROMO_ART.get(cid)
        if art is None:
            art = ({'K':'#121216','G':'#4cff7a','D':'#1f3325'}, [
                '..KKKKKKKK..', '.KDDDDDDDDK.', '.KDDGGGGDDK.', '.KDGKKKKGDK.', '.KDDDDGGDDK.', '.KDDDGGDDDK.',
                '.KDDGGGGDDK.', '.KDDDDDDDDK.', '.KDDDGGDDDK.', '..KKKKKKKK..', '............', '............',
            ])
        pal, rows = art
        sz = 12 * scale
        img = tk_mod.PhotoImage(width=sz, height=sz)
        bg_cell = '#0d1710' if unlocked else '#090e0a'
        sil_col = '#1d3023'
        sil_hi = '#4cff7a'
        q_mask = {
            (2,4),(2,5),(2,6),(2,7),(3,7),(4,6),(4,5),(5,5),(7,5),
        }
        grid_rows = []
        for r_i in range(12):
            row = rows[r_i] if r_i < len(rows) else '............'
            px_row = []
            for c_i in range(12):
                ch_p = row[c_i] if c_i < len(row) else '.'
                if unlocked:
                    col = pal.get(ch_p, bg_cell) if ch_p != '.' else bg_cell
                else:
                    if (r_i, c_i) in q_mask:
                        col = sil_hi
                    elif ch_p != '.':
                        col = sil_col
                    else:
                        col = bg_cell
                px_row.extend([col] * scale)
            row_t = tuple(px_row)
            grid_rows.extend([row_t] * scale)
        try:
            img.put(tuple(grid_rows))
        except Exception:
            pass
        _CROMO_PHOTO_CACHE[ckey] = img
        return img

    orig_panel_album = getattr(Panel, '_album', None)

    def patched_panel_album(self):
        a = self.app
        st = a.state
        album_mod = g.get('album')
        tienda_mod = g.get('tienda')
        if album_mod is None:
            if orig_panel_album:
                orig_panel_album(self)
            return
        self._cromo_imgs = []
        total = len(album_mod.CROMOS)
        got = sum(1 for k in album_mod.CROMOS if st.get('album', {}).get(k, 0) > 0)
        dup = sum(max(0, v - 1) for v in st.get('album', {}).values())
        mon = int(st.get('monedas', 0) or 0)
        price = tienda_mod.BY_ID['sobre'][2] if (tienda_mod and 'sobre' in tienda_mod.BY_ID) else 180

        buttons = [(
            f'🃏 Abrir sobre · {price} 🪙',
            lambda: a.buy('sobre'),
            cur_theme['accent'] if mon >= price else '#2d4734',
        )]
        if dup > 0:
            rep_c = sum(
                (v - 1) * album_mod.RAREZAS[album_mod.CROMOS[k][1]][2]
                for k, v in st.get('album', {}).items()
                if v > 1 and k in album_mod.CROMOS
            )
            buttons.append((f'Vender repetidas (+{rep_c} 🪙)', a.sell_duplicates, '#c9d1e0'))

        frame_lbl, frame_col, done_pages = tamagtrex_fx.get_album_frame(st, album_mod)
        confetti_cv = tk_mod.Canvas(self.inner, width=540, height=28, bg=cur_theme['bg'], highlightthickness=0)
        confetti_cv.pack(fill='x', padx=6, pady=(0, 2))
        confetti_cv.create_text(
            270, 14,
            text=f'🖼 {frame_lbl} · {done_pages}/5 colecciones completas',
            fill=frame_col, font=(FONT, 9, 'bold'),
        )
        if getattr(a, '_album_confetti_pending', False):
            a._album_confetti_pending = False
            tamagtrex_fx.spawn_canvas_confetti(tk_mod, confetti_cv, cur_theme['accent'])

        self._card(
            cur_theme['accent2'],
            f'🃏 Álbum de cromos: {got}/{total}',
            [(
                'Salen al vencer en Mazmorra, en Historia, al pescar y en los sobres. Completa páginas para desbloquear Marcos y lanzar confeti.',
                cur_theme['dim'], 'italic',
            )],
            title_fg=cur_theme['accent'],
            buttons=buttons,
        )

        pages = (
            ('superficie', 'Superficie'),
            ('profundidades', 'Profundo'),
            ('abismo', 'Abismo'),
            ('jefes', 'Jefes'),
            ('especiales', 'Especiales'),
        )
        sub = self._subtabs('album', pages, THEME_ACCENT)
        pid = sub if sub in album_mod.PAGINAS else 'superficie'
        ptitle, coins_p, tier_p = album_mod.PAGINAS[pid]
        ids = album_mod.de_pagina(pid)
        have = sum(1 for k in ids if st.get('album', {}).get(k, 0) > 0)
        claimed = pid in st.get('album_premios', ())
        tier_name = NIVELES.get(tier_p, {}).get('nombre', tier_p)

        pbtns = []
        if a.page_done(pid) and not claimed:
            pbtns.append(('🎁 Cobrar premio', lambda p=pid: a.claim_page(p), THEME_ACCENT))
        status_line = (
            ('✔ Página completada y premio cobrado.', THEME_ACCENT, 'bold')
            if claimed
            else (f'{have}/{len(ids)} cromos · Premio: {fmt(coins_p)} 🪙 + objeto {tier_name}.', FG, 'normal')
        )
        self._card(THEME_ACCENT if have == len(ids) else THEME_BORDER, ptitle, [status_line], title_fg=FG, buttons=pbtns)

        grid = tk_mod.Frame(self.inner, bg=BG)
        grid.pack(fill='x', padx=6, pady=(2, 10))
        grid.columnconfigure(0, weight=1, uniform='cromo')
        grid.columnconfigure(1, weight=1, uniform='cromo')

        for idx_c, cid in enumerate(ids):
            name, rar, _, desc = album_mod.CROMOS[cid]
            rname, rcol, _, _ = album_mod.RAREZAS[rar]
            n = int(st.get('album', {}).get(cid, 0) or 0)
            unlocked = n > 0
            card_bg = '#112116' if unlocked else '#0d120e'
            border_col = rcol if unlocked else THEME_BORDER

            cell = tk_mod.Frame(grid, bg=border_col, padx=1, pady=1)
            cell.grid(row=idx_c // 2, column=idx_c % 2, sticky='nsew', padx=4, pady=4)
            inner_c = tk_mod.Frame(cell, bg=card_bg, padx=7, pady=7)
            inner_c.pack(fill='both', expand=True)

            top_row = tk_mod.Frame(inner_c, bg=card_bg)
            top_row.pack(fill='x')

            photo = _get_cromo_photo(cid, unlocked, rcol, scale=4)
            self._cromo_imgs.append(photo)
            pic_frame = tk_mod.Frame(top_row, bg=rcol if unlocked else '#1d3023', padx=2, pady=2)
            pic_frame.pack(side='left', padx=(0, 8), pady=1)
            tk_mod.Label(pic_frame, image=photo, bg='#0d1710' if unlocked else '#090e0a', bd=0).pack()

            info_col = tk_mod.Frame(top_row, bg=card_bg)
            info_col.pack(side='left', fill='both', expand=True)
            cnt_txt = f'  ×{n}' if n > 1 else ''
            tk_mod.Label(
                info_col,
                text=(name if unlocked else '???') + cnt_txt,
                bg=card_bg, fg=FG if unlocked else DIM,
                font=(FONT, 9, 'bold'), anchor='w', justify='left',
                wraplength=max(120, int(getattr(self, 'wrap', 520)) // 2 - 90),
            ).pack(anchor='w', fill='x')
            tk_mod.Label(
                info_col,
                text=f'★ {rname}' + (' · ✨ Holo' if unlocked and cid == 'esp_holo' else ''),
                bg=card_bg, fg=rcol if unlocked else '#435e49',
                font=(FONT, 8, 'bold'), anchor='w',
            ).pack(anchor='w', pady=(2, 0))

            tk_mod.Label(
                inner_c,
                text=desc if unlocked else 'Cromo por descubrir en Mazmorra, Historia o sobres.',
                bg=card_bg, fg=DIM if unlocked else '#435e49',
                font=(FONT, 8, 'italic'), anchor='w', justify='left',
                wraplength=max(160, int(getattr(self, 'wrap', 520)) // 2 - 36),
            ).pack(anchor='w', fill='x', pady=(5, 0))

    Panel.__init__ = patched_panel_init
    if orig_panel_header:
        Panel._header = patched_panel_header
    if orig_panel_card:
        Panel._card = patched_card
    Panel._do_refresh = patched_do_refresh
    if orig_panel_botin:
        Panel._botin = patched_panel_botin
    if orig_panel_stats:
        Panel._stats = patched_panel_stats
    Panel._armeria = panel_armeria
    Panel._mazmorra = patched_panel_mazmorra
    Panel._expedicion = patched_panel_expedicion
    Panel._atributos = panel_atributos
    Panel._raid = panel_raid
    Panel._historia = panel_historia
    Panel._juegos = patched_panel_juegos
    Panel._album = patched_panel_album
    Panel._amigos = patched_panel_amigos
    Panel._duelo = panel_duelo
    Panel._ajustes = patched_panel_ajustes
