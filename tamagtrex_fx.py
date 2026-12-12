"""Visual pixel-art, themes, duel arena, story map, and interactive desktop FX for TamaGT-Rex."""
import datetime
import math
import random
import time

# ---------------------------------------------------------------------------
# 1. Retro Themes
# ---------------------------------------------------------------------------
DEFAULT_THEME = 'matrix'

THEMES = {
    'matrix': {
        'label': '🟢 Matrix Jurásico (Negro & Verde)',
        'bg': '#090d0a',
        'bg2': '#111a13',
        'fg': '#e4f7e7',
        'dim': '#7aa884',
        'accent': '#4cff7a',
        'accent2': '#28c755',
        'border': '#1d3322',
        'gold': '#4cff7a',
        'red': '#ff5c5a',
    },
    'gameboy': {
        'label': '🎮 Game Boy Clásico (Olivo Retro)',
        'bg': '#0f1d10',
        'bg2': '#1c331c',
        'fg': '#dff6c6',
        'dim': '#89b372',
        'accent': '#9bbc0f',
        'accent2': '#8bac0f',
        'border': '#306230',
        'gold': '#c7eb46',
        'red': '#ff754a',
    },
    'ambar': {
        'label': '🟠 Fósforo Ámbar (Monitor CRT)',
        'bg': '#120b04',
        'bg2': '#211407',
        'fg': '#ffe8c2',
        'dim': '#b88b4a',
        'accent': '#ffb000',
        'accent2': '#e08900',
        'border': '#4a2e0e',
        'gold': '#ffd24c',
        'red': '#ff5c4d',
    },
    'synthwave': {
        'label': '🟣 Neón Synthwave (Cyber Retro)',
        'bg': '#0d0818',
        'bg2': '#18102b',
        'fg': '#f3e8ff',
        'dim': '#a58cc7',
        'accent': '#ff4fd8',
        'accent2': '#00e5ff',
        'border': '#36215c',
        'gold': '#ffe66d',
        'red': '#ff4d6d',
    },
    'ciberazul': {
        'label': '🔵 Ciberpunk Hielo (Azul Neón)',
        'bg': '#060e18',
        'bg2': '#0d1c2e',
        'fg': '#dff2ff',
        'dim': '#729ec2',
        'accent': '#00d4ff',
        'accent2': '#3a86ff',
        'border': '#183554',
        'gold': '#70f8ff',
        'red': '#ff5470',
    },
    'volcan': {
        'label': '🌋 Magma Volcánico (Rojo & Lava)',
        'bg': '#140606',
        'bg2': '#260d0d',
        'fg': '#ffece6',
        'dim': '#bf7b73',
        'accent': '#ff5733',
        'accent2': '#ff8d1a',
        'border': '#4f1b18',
        'gold': '#ffb703',
        'red': '#ff3b3b',
    },
    'dorado': {
        'label': '👑 Dorado Faraón (Negro & Oro)',
        'bg': '#0c0b07',
        'bg2': '#1a170e',
        'fg': '#fff6db',
        'dim': '#b09d6b',
        'accent': '#ffd24c',
        'accent2': '#d4a017',
        'border': '#473a18',
        'gold': '#ffe47a',
        'red': '#ff6b57',
    },
    'sakura': {
        'label': '🌸 Sakura Retro (Rosa Suave)',
        'bg': '#170c14',
        'bg2': '#261421',
        'fg': '#ffeaf5',
        'dim': '#c48aa9',
        'accent': '#ff7ab8',
        'accent2': '#f4a2c8',
        'border': '#4c2640',
        'gold': '#ffd1e8',
        'red': '#ff4d6d',
    },
    'vampiro': {
        'label': '🧛 Vampiro Gótico (Morado Oscuro)',
        'bg': '#12101a',
        'bg2': '#1e1b2c',
        'fg': '#f0ecff',
        'dim': '#8e84ad',
        'accent': '#bd93f9',
        'accent2': '#ff79c6',
        'border': '#393254',
        'gold': '#f1fa8c',
        'red': '#ff5555',
    },
    'artico': {
        'label': '❄️ Ártico Nórdico (Hielo Suave)',
        'bg': '#10161e',
        'bg2': '#1a2330',
        'fg': '#ecf4ff',
        'dim': '#8ba1ba',
        'accent': '#88c0d0',
        'accent2': '#81a1c1',
        'border': '#2e3e52',
        'gold': '#ebcb8b',
        'red': '#bf616a',
    },
    'oceano': {
        'label': '🌊 Abismo Oceánico (Turquesa)',
        'bg': '#051417',
        'bg2': '#0b2429',
        'fg': '#dcfafc',
        'dim': '#6ea8b0',
        'accent': '#1de9b6',
        'accent2': '#00b8d4',
        'border': '#13444d',
        'gold': '#64ffda',
        'red': '#ff6e6e',
    },
    'bosque': {
        'label': '🌲 Bosque Jurásico (Musgo)',
        'bg': '#0b130b',
        'bg2': '#152414',
        'fg': '#e6f5de',
        'dim': '#83a677',
        'accent': '#76c84d',
        'accent2': '#4f9d3a',
        'border': '#294725',
        'gold': '#b5e48c',
        'red': '#ff6b57',
    },
    'monocromo': {
        'label': '🏁 Blanco & Negro (Alto Contraste)',
        'bg': '#0a0a0a',
        'bg2': '#171717',
        'fg': '#f5f5f5',
        'dim': '#9c9c9c',
        'accent': '#ffffff',
        'accent2': '#c4c4c4',
        'border': '#3a3a3a',
        'gold': '#e5e5e5',
        'red': '#ff5555',
    },
    'nes_retro': {
        'label': '🕹️ Consola 8-Bit (Rojo & Gris)',
        'bg': '#141416',
        'bg2': '#222228',
        'fg': '#f2f2f2',
        'dim': '#9e9ea8',
        'accent': '#e63946',
        'accent2': '#a8a8b4',
        'border': '#40404c',
        'gold': '#ffd166',
        'red': '#ff4d4d',
    },
    'toxico': {
        'label': '☣️ Tóxico UV (Lima & Violeta)',
        'bg': '#100918',
        'bg2': '#1b1128',
        'fg': '#f0ffe0',
        'dim': '#9880b5',
        'accent': '#b8ff00',
        'accent2': '#9d4edd',
        'border': '#3a2257',
        'gold': '#d4ff4d',
        'red': '#ff4d6d',
    },
    'sepia': {
        'label': '📜 Pergamino Sepia (Retro Clásico)',
        'bg': '#17110c',
        'bg2': '#261c14',
        'fg': '#f5e8d7',
        'dim': '#b0967b',
        'accent': '#e09f5a',
        'accent2': '#c27b38',
        'border': '#4a3525',
        'gold': '#f2c179',
        'red': '#e05a47',
    },
}


def get_theme(theme_id):
    """Return a theme dict, falling back cleanly to Matrix Jurásico."""
    return THEMES.get(str(theme_id or DEFAULT_THEME), THEMES[DEFAULT_THEME])


# ---------------------------------------------------------------------------
# 2. Extra T-Rex Wearables & Store Cosmetics
# ---------------------------------------------------------------------------
TREX_WEARABLES = {
    'Gorra Retro 8-Bit': {
        'slot': 'cabeza',
        'top': -3,
        'rows': [
            '.....RRRRRR.......',
            '....RRWWWRRR......',
            '...RRRRRRRRRRR....',
            '...KKKKKKKKKKKK...',
        ],
    },
    'Gafas Pixeladas Pro': {
        'slot': 'cara',
        'top': 4,
        'rows': [
            '...KKKKKKKKKKKK...',
            '...KCCKK..KCCKK...',
            '...KCCKK..KCCKK...',
            '...KKKK....KKKK...',
        ],
    },
    'Corona T-Rex Suprema': {
        'slot': 'cabeza',
        'top': -4,
        'rows': [
            '...Y...YY...Y.....',
            '...YY..YY..YY.....',
            '...YYYYYYYYYY.....',
            '...YYGYYYYGYY.....',
        ],
    },
    'Bufanda Jurásica': {
        'slot': 'cara',
        'top': 10,
        'rows': [
            '....RRRRRRRRRR....',
            '....RYYRRRRYYR....',
            '........RRR.......',
            '........RR........',
        ],
    },
}

TREX_COSMETIC_ITEMS = [
    ('gorra_retro', 'Gorra Retro 8-Bit', 280, 'ropa', 0, 'Gorra pixelada de arcade clásico para el T-Rex.'),
    ('gafas_pixel', 'Gafas Pixeladas Pro', 340, 'ropa', 0, 'Gafas cool de 8 bits para cazar sin deslumbrarse.'),
    ('corona_rex', 'Corona T-Rex Suprema', 750, 'ropa', 0, 'Corona dorada con esmeraldas digna del Rey Jurásico.'),
    ('bufanda_dino', 'Bufanda Jurásica', 240, 'ropa', 0, 'Bufanda abrigada para subir a la Montaña Fuji.'),
]


# ---------------------------------------------------------------------------
# 3. 12x12 Pixel-Art Icon Library (Shop, Armory, Workshop, Toys, FX)
# ---------------------------------------------------------------------------
_ICON_PAL_BASE = {
    'K': '#0f1410', 'W': '#f5f9ff', 'S': '#c4cfd6', 'D': '#6b7a85',
    'G': '#4cff7a', 'g': '#1d8f3c', 'E': '#00e5ff', 'e': '#127a96',
    'Y': '#ffd24c', 'y': '#b88414', 'R': '#ff5a5a', 'r': '#a62626',
    'O': '#ff9d3b', 'B': '#9e6b43', 'b': '#5c3b22', 'P': '#d57bff',
    'C': '#96f2ff', 'M': '#ff68b4', 'L': '#4cff7a', 'F': '#ffe0bd',
}

ICON_ART = {
    'arma_espada': [
        '.........KK.',
        '........KCCK',
        '.......KCCWK',
        '......KCCWK.',
        '.....KCCWK..',
        '.KK.KCCWK...',
        '.KYYKCWK....',
        '..KYYYK.....',
        '..KBYKYYK...',
        '.KBBK..KK...',
        '.KK.........',
        '............',
    ],
    'arma_hacha': [
        '.....KKKK...',
        '....KSSWWK..',
        '...KSSSSSWK.',
        '...KSSKKSSK.',
        '....KKBKKKK.',
        '.....KBBK...',
        '.....KBBK...',
        '....KBBK....',
        '...KBBK.....',
        '..KBBK......',
        '..KKK.......',
        '............',
    ],
    'arma_teclado': [
        '............',
        '.KKKKKKKKKK.',
        '.KDDDDDDDDK.',
        '.KDWSWSWSDK.',
        '.KDSSSSSSDK.',
        '.KDWGGGWWK..',
        '.KDDDDDDDDK.',
        '.KKKKKKKKKK.',
        '.....KK.....',
        '....KEEK....',
        '...KE..EK...',
        '............',
    ],
    'arma_laser': [
        '............',
        '..KKKKKK....',
        '.KDDDDDDKK..',
        '.KDGGGGGGGG.',
        '.KDDDDDDKK..',
        '..KKKYKK....',
        '..KBBK......',
        '.KBBK.......',
        '.KKK........',
        '............',
        '............',
        '............',
    ],
    'armadura': [
        '..KK....KK..',
        '.KSSKKKKSSK.',
        'KSSSSSSSSSSK',
        'KSSGGGGGGSSK',
        '.KSSGGGGSSK.',
        '.KSSGGGGSSK.',
        '.KSSSSSSSSK.',
        '.KSSSDDSSSK.',
        '..KSSSSSSK..',
        '..KSS..SSK..',
        '...KK..KK...',
        '............',
    ],
    'amuleto': [
        '....KKKK....',
        '...K....K...',
        '....KKKK....',
        '...KYYYYK...',
        '..KYGGGGYK..',
        '..KYGWWGYK..',
        '..KYGGGGYK..',
        '...KYYYYK...',
        '....KYYK....',
        '.....KK.....',
        '............',
        '............',
    ],
    'accesorio': [
        '............',
        '....KKKK....',
        '...KYWWYK...',
        '..KYGGGGYK..',
        '..KYYKKYYK..',
        '..KYK..KYK..',
        '..KYK..KYK..',
        '...KYYYYK...',
        '....KKKK....',
        '............',
        '............',
        '............',
    ],
    'comida': [
        '....KKKK....',
        '...KBBBBK...',
        '..KBBYYBBK..',
        '..KBRRBBBK..',
        '.KBBBBBBBBK.',
        '.KGGGGGGGGK.',
        '.KYYYYYYYYK.',
        '.KBBBBBBBBK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'caja': [
        '............',
        '..KKKKKKKK..',
        '.KYYYYYYYYK.',
        '.KYYKKKKYYK.',
        '.KBBBBBBBBK.',
        '.KBBKYYKBBK.',
        '.KBBKYYKBBK.',
        '.KBBBBBBBBK.',
        '.KbbbbbbbbK.',
        '..KKKKKKKK..',
        '............',
        '............',
    ],
    'pocion': [
        '....KKKK....',
        '....KBBK....',
        '.....KK.....',
        '....KCCK....',
        '...KCWWCK...',
        '..KCGGGGCK..',
        '..KGGGGGGK..',
        '..KGgGGgGK..',
        '..KGGGGGGK..',
        '...KKKKKK...',
        '............',
        '............',
    ],
    'pocion_4h': [
        '....KKKK....',
        '....KYYK....',
        '.....KK.....',
        '....KEEK....',
        '...KEWWEK...',
        '..KEPPPPEK..',
        '..KPPPPPPK..',
        '..KPYPPYPK..',
        '..KPPPPPPK..',
        '...KKKKKK...',
        '............',
        '............',
    ],
    'pergamino': [
        '..KKKKKKK...',
        '.KYYYYYYYK..',
        '.KYWWWWWYYK.',
        '..KYDDWWYYK.',
        '..KYWWWDDYK.',
        '..KYDDWWYYK.',
        '..KYYYYYYK..',
        '.KYYYYYYYK..',
        '.KKKKKKKK...',
        '............',
        '............',
        '............',
    ],
    'sobre': [
        '..KKKKKKKK..',
        '.KPPPPPPPPK.',
        '.KPPYYYYPPK.',
        '.KPYWWWWYPK.',
        '.KPYWGGWYPK.',
        '.KPYWWWWYPK.',
        '.KPPYYYYPPK.',
        '.KPPPPPPPPK.',
        '.KMMMMMMMMK.',
        '..KKKKKKKK..',
        '............',
        '............',
    ],
    'medicina': [
        '............',
        '..KKKKKKKK..',
        '.KWWWWWWWWK.',
        '.KWWWRRWWWK.',
        '.KWWWRRWWWK.',
        '.KWRRRRRRWK.',
        '.KWWWRRWWWK.',
        '.KWWWRRWWWK.',
        '.KWWWWWWWWK.',
        '..KKKKKKKK..',
        '............',
        '............',
    ],
    'ropa': [
        '....KKKK....',
        '...KRRRRK...',
        '..KRRWWRRK..',
        '.KRRRRRRRRK.',
        '.KKKKKKKKKK.',
        '..KYYYYYYK..',
        '...KYYYYK...',
        '....KKKK....',
        '............',
        '............',
        '............',
        '............',
    ],
    'material': [
        '....KKKK....',
        '...KSSSSK...',
        '..KSWSSWSK..',
        '..KSSKKSSK..',
        '..KSK..KSK..',
        '..KSSKKSSK..',
        '..KSSSSSSK..',
        '...KSSSSK...',
        '....KKKK....',
        '............',
        '............',
        '............',
    ],
    'hueso': [
        '..KK....KK..',
        '.KWWK..KWWK.',
        '.KWWKKKKWWK.',
        '..KWWWWWWK..',
        '..KWWSSWWK..',
        '.KWWKKKKWWK.',
        '.KWWK..KWWK.',
        '..KK....KK..',
        '............',
        '............',
        '............',
        '............',
    ],
    'pelota': [
        '...KKKKKK...',
        '..KRRRRWWK..',
        '.KRRWWWWWWK.',
        '.KRRRRWWWWK.',
        '.KGGGGGGGGK.',
        '.KGGGGYYYYK.',
        '..KGGYYYYK..',
        '...KKKKKK...',
        '............',
        '............',
        '............',
        '............',
    ],
    'meteorito': [
        '.......KKK..',
        '......KOOOK.',
        '....KKOYYOK.',
        '...KOYYYYK..',
        '..KRRRRYYK..',
        '.KRBBBBORK..',
        '.KBBKKBBK...',
        '.KBBBBBKK...',
        '..KKKKKK....',
        '............',
        '............',
        '............',
    ],
    'ducha': [
        '....KKKK....',
        '...KCCCCK...',
        '..KCWWWWCK..',
        '..KCCCCCCK..',
        '...KKKKKK...',
        '..C..C...C..',
        '.C....C...C.',
        '..C..C..C...',
        '...C...C....',
        '............',
        '............',
        '............',
    ],
    'attr_fuerza': [
        '.KK......KK.',
        'KDDK....KDDK',
        'KSSKKKKKKSSK',
        'KDDKSSSSKDDK',
        '.KK......KK.',
        '...KYYYYK...',
        '..KYOOOYYK..',
        '..KYOOOOYK..',
        '...KYYYYK...',
        '....KKKK....',
        '............',
        '............',
    ],
    'attr_destreza': [
        '....KKK.....',
        '...KWWWK....',
        '..KWWCCWK...',
        '...KKCCWK...',
        '....KCCWK...',
        '..KKKEEEWK..',
        '.KEEEEEEEK..',
        '.KWWWWWWWK..',
        '.KKKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'attr_inteligencia': [
        '....KKKK....',
        '..KKCCCCKK..',
        '.KCCWWWWCCK.',
        '.KCWCCCCWCK.',
        '.KCCEEECCCK.',
        '..KCEEEECK..',
        '...KYYYYK...',
        '...KYYYYK...',
        '....KKKK....',
        '............',
        '............',
        '............',
    ],
    'attr_salud': [
        '............',
        '.KKKK..KKKK.',
        'KRRRRKKRRRRK',
        'KRWWRRRRRRRK',
        'KRRRRRRRRRRK',
        '.KRRRRRRRRK.',
        '..KRRRRRRK..',
        '...KRRRRK...',
        '....KRRK....',
        '.....KK.....',
        '............',
        '............',
    ],
    'attr_suerte': [
        '...KK..KK...',
        '..KGGKKGGK..',
        '..KGWGGGWK..',
        '.KKGGKKGGKK.',
        'KGGGGYYGGGGK',
        '.KKGGKKGGKK.',
        '..KGGGGGGK..',
        '...KKgKKK...',
        '.....KgK....',
        '.....KgK....',
        '......KK....',
        '............',
    ],
    'attr_sabiduria': [
        '...KKKKKK...',
        '..KPPPPPPK..',
        '.KPYYPPYYPK.',
        '.KPYWPPYWPK.',
        '.KPPPPPPPPK.',
        '..KPPYYPPK..',
        '..KBBBBBBK..',
        '...KBBBBK...',
        '....KKKK....',
        '............',
        '............',
        '............',
    ],
    'attr_ferocidad': [
        '.KK..KK..KK.',
        'KWWKKWWKKWWK',
        'KWWKKWWKKWWK',
        '.KRRKRRKRRK.',
        '.KROORROORK.',
        '..KROOOORK..',
        '...KRRRRK...',
        '....KKKK....',
        '............',
        '............',
        '............',
        '............',
    ],
    'attr_coraza': [
        '.KKKKKKKKKK.',
        'KSSSSSSSSSSK',
        'KSSGGGGGGSSK',
        'KSSGYWWYGSSK',
        'KSSGYYYYGSSK',
        '.KSSGGGGSSK.',
        '..KSSSSSSK..',
        '...KSSSSK...',
        '....KDDK....',
        '.....KK.....',
        '............',
        '............',
    ],
    'tal_monedas': [
        '...KKKKKK...',
        '..KYYYYYYK..',
        '.KYWWYYYYyK.',
        '.KYYYYYYYYK.',
        '.KKKKKKKKKK.',
        '..KYYYYYYK..',
        '.KYWWYYYYyK.',
        '.KYYYYYYYYK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'tal_carne': [
        '.....KKKKK..',
        '...KKOOOOOK.',
        '..KOOOOOWWOK',
        '.KOOOOOOOOK.',
        '.KBBBBBBBKK.',
        '..KBBBBBK...',
        '...KKBKK....',
        '....KWWK....',
        '...KWWWK....',
        '...KKKK.....',
        '............',
        '............',
    ],
    'tal_mochila': [
        '....KKKK....',
        '...KBBBBK...',
        '..KBBBBBBK..',
        '.KBBYYYYBBK.',
        '.KBGGGGGGbK.',
        '.KBGGGGGGbK.',
        '.KBBBBBBBBK.',
        '.KBBYYYYBBK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'tal_estrella': [
        '.....KK.....',
        '....KYYK....',
        '....KWWK....',
        '.KKKKYYKKKK.',
        'KYYYYWWYYYYK',
        '.KKYYYYYYKK.',
        '..KYYYYYYK..',
        '..KYYKKYYK..',
        '.KYKK..KKYK.',
        '.KK......KK.',
        '............',
        '............',
    ],
    'game_mando': [
        '............',
        '..KKKKKKKK..',
        '.KDDDDDDDDK.',
        'KDDWDDDDDRRK',
        'KDWWWDDRRYYK',
        'KDDWDDDDRRRK',
        'KDDDDDDDDDDK',
        '.KKKDDDDKKK.',
        '...KKKKKK...',
        '............',
        '............',
        '............',
    ],
    'game_huevo': [
        '....KKKK....',
        '...KWWWWK...',
        '..KWWGGWWK..',
        '.KWWGGGGWWK.',
        '.KWWWWWWWWK.',
        '.KWWYYWWGGK.',
        '.KWWYYWWGGK.',
        '..KWWWWWWK..',
        '...KKKKKK...',
        '............',
        '............',
        '............',
    ],
    'game_notas': [
        '......KKKKK.',
        '.....KEEEEK.',
        '.....KE...K.',
        '.....KE...K.',
        '..KKKKE..KK.',
        '.KEEEEK.KEEK',
        '.KEWWWK.KEWK',
        '..KKKK...KK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'game_pesca': [
        '.....KKK....',
        '....KCCCK...',
        '..KKCCCCCK..',
        '.KCCWCCCCCK.',
        'KCCCCCCCCCCK',
        '.KCCCCEEECK.',
        '..KKCEEEKK..',
        '....KKKK....',
        '......KYK...',
        '......KY....',
        '............',
        '............',
    ],
    'game_tablero': [
        '.KKKKKKKKKK.',
        '.KWWKRRKWWK.',
        '.KWWKRRKWWK.',
        '.KKKKKKKKKK.',
        '.KEEKEEKEEK.',
        '.KEEKEEKEEK.',
        '.KKKKKKKKKK.',
        '.KRRKWWKEEK.',
        '.KRRKWWKEEK.',
        '.KKKKKKKKKK.',
        '............',
        '............',
    ],
    'game_bomba': [
        '.......KKO..',
        '......KYY...',
        '.....KK.....',
        '...KKKKKK...',
        '..KDDDDDDK..',
        '.KDDWDDDDDK.',
        '.KDDDDDDDDK.',
        '.KDDDDDDDDK.',
        '..KDDDDDDK..',
        '...KKKKKK...',
        '............',
        '............',
    ],
    'game_serpiente': [
        '..KKKKKK....',
        '.KGGGGGGK...',
        '.KGWKGGGK...',
        '..KKGGGGK...',
        '....KGGGK...',
        '..KKGGGGKK..',
        '.KGGGGGGGGK.',
        '.KGGKKKKGGK.',
        '..KK..KKKK..',
        '..RR........',
        '.RRRR.......',
        '..RR........',
    ],
    'game_cartas': [
        '.KKKKKK.....',
        'KWWWWWWK....',
        'KWWRRWWKKK..',
        'KWRRRWWWWWk.',
        'KWWRRWWEEWK.',
        'KWWWWWEWWWK.',
        'KWWWWWWEEWK.',
        '.KKKKKKWWWK.',
        '.....KKKKK..',
        '............',
        '............',
        '............',
    ],
    'game_lupa': [
        '..KKKKKK....',
        '.KCCCCCCK...',
        'KCCWWWWCCK..',
        'KCCWWWWCCK..',
        '.KCCCCCCK...',
        '..KKKKKKYK..',
        '......KYYYK.',
        '.......KYYYK',
        '........KBBK',
        '.........KK.',
        '............',
        '............',
    ],
    'game_consola': [
        '.KKKKKKKKKK.',
        'KSSSSSSSSSSK',
        'KDDDDDDDDDDK',
        'KSSRRSSSSSSK',
        'KSSRRSSSSSSK',
        'KDDDDDDDDDDK',
        '.KSSWSSWSSK.',
        '.KKKKKKKKKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'rpg_zelda': [
        '.....KK.....',
        '....KYYK....',
        '...KYYYYK...',
        '..KKKKKKKK..',
        '.KYKGGGGKYK.',
        'KYYKGGGGKYYK',
        '.KKKKGGKKKK.',
        '....KGGK....',
        '....KGGK....',
        '.....KK.....',
        '............',
        '............',
    ],
    'rpg_undertale': [
        '............',
        '.KKKK..KKKK.',
        'KRRRRKKRRRRK',
        'KRWWRRKKRRWK',
        'KRRRRKKRRRRK',
        '.KRRRRRRRRK.',
        '..KRRRRRRK..',
        '...KRRRRK...',
        '....KRRK....',
        '.....KK.....',
        '............',
        '............',
    ],
    'rpg_tactics': [
        '..KKKKKKKK..',
        '.KEEEEEEEKK.',
        '.KEEYYYYEEK.',
        '.KEEYWWYEEK.',
        '.KEEYYYYEEK.',
        '..KEEEEEEK..',
        '...KEEEEK...',
        '....KEEK....',
        '.....KK.....',
        '............',
        '............',
        '............',
    ],
    'medal_reto': [
        '..KKKKKKKK..',
        '.KWWWWWWWWK.',
        '.KWWRRRRWWK.',
        '.KWWRYYRWWK.',
        '.KWWYYYYWWK.',
        '.KWWWWWWWWK.',
        '.KWWSSSSWWK.',
        '.KWWWWWWWWK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'medal_trofeo': [
        '.KKKKKKKKKK.',
        'KYYYYWWYYYYK',
        'KYYYYYYYYYYK',
        '.KKYYYYYYKK.',
        '...KYYYYK...',
        '....KYYK....',
        '....KYYK....',
        '..KKYYYYKK..',
        '.KBBBBBBBBK.',
        '.KKKKKKKKKK.',
        '............',
        '............',
    ],
    'medal_locked': [
        '....KKKK....',
        '...KSSSSK...',
        '..KSK..KSK..',
        '..KSK..KSK..',
        '.KKKKKKKKKK.',
        '.KDDDDDDDDK.',
        '.KDDWYYWDDK.',
        '.KDDDKKDDDK.',
        '.KDDDDDDDDK.',
        '.KKKKKKKKKK.',
        '............',
        '............',
    ],
    'story_libro': [
        '..KKKKKKKK..',
        '.KBBBBBBBBK.',
        'KBBWWWWWWBBK',
        'KBWCCCCCCWBK',
        'KBWGGGGGGWBK',
        'KBBWWWWWWBBK',
        '.KBBYYYYBBK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
        '............',
    ],
    'mat_tornillo': [
        '...KKKKKK...',
        '..KSSSSSSK..',
        '..KSOOOOSK..',
        '...KKKKKK...',
        '....KSSK....',
        '....KDDK....',
        '....KSSK....',
        '....KDDK....',
        '....KSSK....',
        '.....KK.....',
        '............',
        '............',
    ],
    'mat_cobre': [
        '..KKKKKKKK..',
        '.KOOOOOOOOK.',
        '.KOBBBBBBOk.',
        '.KOOOOOOOOK.',
        '.KOBBBBBBOK.',
        '.KOOOOOOOOK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
        '............',
        '............',
    ],
    'mat_placa': [
        '.KKKKKKKKKK.',
        'KggggggggggK',
        'KgYYYYYYYYgK',
        'KgYKKYYKKYgK',
        'KgYYYYYYYYgK',
        'KgGggggggGgK',
        'KYYYYYYYYYYK',
        '.KKKKKKKKKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'mat_cristal': [
        '.....KK.....',
        '....KCCK....',
        '...KCWWCK...',
        '..KCEEEECK..',
        '..KCEWWECK..',
        '...KCEECK...',
        '....KCCK....',
        '.....KK.....',
        '............',
        '............',
        '............',
        '............',
    ],
    'mat_engranaje': [
        '..KK....KK..',
        '.KSSKKKKSSK.',
        '..KSSSSSSK..',
        'KKSSKKKKSSKK',
        'KSSK....KSSK',
        'KKSSKKKKSSKK',
        '..KSSSSSSK..',
        '.KSSKKKKSSK.',
        '..KK....KK..',
        '............',
        '............',
        '............',
    ],
    'mat_fantasma': [
        '...KKKKKK...',
        '..KGGGGGGK..',
        '.KGKGGGGKGK.',
        '.KGGGGGGGGK.',
        '.KGCCCCCCGK.',
        '.KGGGGGGGGK.',
        '.KGGKGGKGGK.',
        '..KK.KK.KK..',
        '............',
        '............',
        '............',
        '............',
    ],
    'mat_chispa': [
        '.....KK.....',
        '....KYYK....',
        '...KYYPK....',
        '..KYYPPPK...',
        '.KYYYYEEEEK.',
        '.....KEEEK..',
        '....KEEK....',
        '...KEK......',
        '...KK.......',
        '............',
        '............',
        '............',
    ],
    'mat_abono': [
        '.....KK.....',
        '....KBBK....',
        '...KBBBBK...',
        '..KBBYYBBK..',
        '.KBBBBBBBBK.',
        '.KbbbbbbbbK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_mapa': [
        '.KKKKKKKKKK.',
        'KBBBBYYBBBBK',
        'KBGGGYYEEBBK',
        'KBGGYKKYEBK.',
        'KBBBBYYBBBBK',
        'KBBEEYYGGBBK',
        'KBBBBYYBBBBK',
        '.KKKKKKKKKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_nota': [
        '..KKKKKKKK..',
        '.KWWWWWWWWK.',
        '.KWSSSSSSWK.',
        '.KWWWWWWWWK.',
        '.KWSSSSSSWK.',
        '.KWWWWWWYYK.',
        '.KWSSSSKYYK.',
        '.KWWWWKBBK..',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'ui_grafica': [
        '.KKKKKKKKKK.',
        'KDDDDDDDDDDK',
        'KDDDDDDGGDDK',
        'KDDDDYYGGDDK',
        'KDDGGYYGGDDK',
        'KDGGGYYGGDDK',
        'KSSSSSSSSSSK',
        '.KKKKKKKKKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_tarjeta': [
        '............',
        '.KKKKKKKKKK.',
        'KSSGGSSSSSSK',
        'KSGGGGSWWSSK',
        'KSGGGGSSSSSK',
        'KSSSSSSYYSSK',
        'KSSSSSSSSSSK',
        '.KKKKKKKKKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_bocadillo': [
        '.KKKKKKKKKK.',
        'KWWWWWWWWWWK',
        'KWKKKKKKKKWK',
        'KWWWWWWWWWWK',
        'KWKKKKKKWWWK',
        'KWWWWWWWWWWK',
        '.KKKWWWWKKK.',
        '..KWWKK.....',
        '..KK........',
        '............',
        '............',
        '............',
    ],
    'ui_altavoz': [
        '......KK....',
        '.....KSSK...',
        '..KKKSSSK.E.',
        '.KDDKSSSK..E',
        '.KDDKSSSK.EE',
        '.KDDKSSSK..E',
        '..KKKSSSK.E.',
        '.....KSSK...',
        '......KK....',
        '............',
        '............',
        '............',
    ],
    'ui_monitor': [
        '.KKKKKKKKKK.',
        'KSSSSSSSSSSK',
        'KSDDDDDDDDSK',
        'KSDGWWGGGDSK',
        'KSDGGGGGGDSK',
        'KSSSSSSSSSSK',
        '..KKKKKKKK..',
        '....KDDK....',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
    ],
    'ui_disquete': [
        '.KKKKKKKKK..',
        'KEEKWWWWKEK.',
        'KEEKWWWWKEEK',
        'KEEEEEEEEEEEK'[:12],
        'KEEKSSSSKEEK',
        'KEEKSDDSKEEK',
        'KEEKSSSSKEEK',
        '.KKKKKKKKKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_ojo': [
        '............',
        '...KKKKKK...',
        '.KKWWWWWWKK.',
        'KWWCCEECCWWK',
        'KWCEKWWKECWK',
        'KWWCCEECCWWK',
        '.KKWWWWWWKK.',
        '...KKKKKK...',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_nube': [
        '....KKKK....',
        '..KKWWWWKK..',
        '.KWWWWWWWWK.',
        'KWWCCCCCCWWK',
        'KWWWWCCWWWWK',
        '.KKKKKKKKKK.',
        '....KGGK....',
        '...KGGGGK...',
        '.....KK.....',
        '............',
        '............',
        '............',
    ],
    'ui_paleta': [
        '...KKKKKK...',
        '.KKBBBBBBKK.',
        'KBRRBBYYBBBK',
        'KBYYBBBBEEBK',
        'KBBBBKKBBPBK',
        '.KBGGKBBBBK.',
        '..KKKKKKKK..',
        '............',
        '............',
        '............',
        '............',
        '............',
    ],
    'ui_banco': [
        '.....KK.....',
        '...KKYYKK...',
        '.KKYYYYYYKK.',
        'KSSSSSSSSSSK',
        '.KSSKSSKSSK.',
        '.KSSKYYKSSK.',
        '.KSSKSSKSSK.',
        'KSSSSSSSSSSK',
        'KKKKKKKKKKKK',
        '............',
        '............',
        '............',
    ],
}

_ICON_CACHE = {}


_MAT_KEY_MAP = {
    'tornillos': 'mat_tornillo',
    'cobre': 'mat_cobre',
    'oro_placa': 'mat_placa',
    'silicio': 'mat_cristal',
    'diente': 'hueso',
    'engranaje': 'mat_engranaje',
    'escama': 'game_pesca',
    'perla': 'amuleto',
    'ectoplasma': 'mat_fantasma',
    'papel': 'pergamino',
    'abono': 'mat_abono',
    'chispa': 'mat_chispa',
}


def resolve_item_icon(item_id, slot=None, category=None):
    """Pick the best pixel-art icon key for any item across Armería, Tienda, and Taller."""
    iid = str(item_id or '').lower()
    if iid in ICON_ART:
        return iid
    if iid in _MAT_KEY_MAP:
        return _MAT_KEY_MAP[iid]
    if slot == 'arma':
        if any(w in iid for w in ('hacha', 'martillo', 'maza', 'grapadora', 'garra', 'fémur', 'femur')):
            return 'arma_hacha'
        if any(w in iid for w in ('teclado', 'teclas', 'hdmi', 'canon', 'antena')):
            return 'arma_teclado'
        if any(w in iid for w in ('katana', 'fibra', 'arco', 'plasma', 'laser')):
            return 'arma_laser'
        return 'arma_espada'
    if slot == 'armadura':
        return 'armadura'
    if slot == 'amuleto':
        return 'amuleto'
    if slot == 'accesorio':
        return 'accesorio'
    if category == 'comida' or iid in ('galleta', 'bocadillo', 'banquete', 'o_banquete'):
        return 'comida'
    if category == 'caja' or iid in ('caja', 'o_caja'):
        return 'caja'
    if category == 'xp' or 'pocion' in iid or iid in ('o_energetica',):
        return 'pocion_4h' if '4h' in iid else 'pocion'
    if 'pergamino' in iid or iid in ('o_mapa', 'o_confeti'):
        return 'pergamino'
    if 'sobre' in iid:
        return 'sobre'
    if 'medicina' in iid or 'kit' in iid or 'escoba' in iid:
        return 'medicina'
    if category == 'ropa' or iid.startswith('r_') or iid in ('chef', 'pajarita', 'gato', 'cuernos', 'monoculo', 'gorra_retro', 'gafas_pixel', 'corona_rex', 'bufanda_dino'):
        return 'ropa'
    if iid.startswith('t_'):
        if any(w in iid for w in ('chaleco', 'gabardina', 'atx', 'escamas', 'traje', 'exo')):
            return 'armadura'
        if any(w in iid for w in ('llavero', 'abono', 'frasco', 'ventilador', 'brujula', 'perla', 'diente')):
            return 'amuleto'
        return 'arma_espada'
    return 'material'


_CLEAN_CARD_PREFIX = '•⚔🛡📿💍🍖📦🧪📜🃏💊🎩🔩✨🎮🧠🎲🎵🎣🪢⭕❌✊✋✌💥💣🔢🔍⚡🐍🂡🕵🕹🌌🗡🖤🔥📖⏳🏥🚑✔✓✗✦⚙★☆🔒💀🏆💬🎯👥🦕🔁💩💾🖥😈👁🔄🎨📝⏰🪪📋📥📤🗺🤒🩹🦴🎒🛠🔨🧰🌟♻📔📰🤖 '

_CARD_KW_RULES = (
    # Attributes
    (('fuerza',), 'attr_fuerza'),
    (('destreza', 'agilidad'), 'attr_destreza'),
    (('inteligencia',), 'attr_inteligencia'),
    (('salud', 'vitalidad'), 'attr_salud'),
    (('suerte',), 'attr_suerte'),
    (('sabiduría', 'sabiduria'), 'attr_sabiduria'),
    (('ferocidad',), 'attr_ferocidad'),
    (('coraza', 'ataque'), 'attr_coraza'),
    # Talents
    (('mandíbula', 'mandibula'), 'attr_ferocidad'),
    (('olfato', 'codicioso'), 'tal_monedas'),
    (('estómago', 'estomago'), 'tal_carne'),
    (('bolsillos', 'profundos'), 'tal_mochila'),
    (('carisma',), 'tal_estrella'),
    (('regeneración', 'regeneracion'), 'medicina'),
    (('alquimia',), 'pocion_4h'),
    (('chatarrero',), 'mat_tornillo'),
    (('buscatesoros',), 'caja'),
    # Games & RPGs
    (('crónicas de sauria', 'cronicas de sauria'), 'rpg:trex'),
    (('leyenda de sauria',), 'rpg_zelda'),
    (('sauria-tale',), 'rpg_undertale'),
    (('t-rex emblem',), 'rpg_tactics'),
    (('atrapa el botín', 'atrapa el botin'), 'game_mando'),
    (('trivia friki',), 'attr_inteligencia'),
    (('huevo o trampa',), 'game_huevo'),
    (('simón dice', 'simon dice'), 'game_notas'),
    (('pesca en la barra',), 'game_pesca'),
    (('ahorcado friki',), 'game_lupa'),
    (('tres en raya',), 'game_tablero'),
    (('piedra, papel',), 'arma_hacha'),
    (('2048',), 'tal_monedas'),
    (('buscaminas',), 'game_bomba'),
    (('adivina el número', 'adivina el numero'), 'game_lupa'),
    (('caza meteoros',), 'meteorito'),
    (('memoria jurásica', 'memoria jurasica'), 'game_cartas'),
    (('snake rex',), 'game_serpiente'),
    (('blackjack',), 'game_cartas'),
    (('póker', 'poker'), 'game_cartas'),
    (('quién es quién', 'quien es quien'), 'game_lupa'),
    (('retro consolas', 'retroquiz'), 'game_consola'),
    # Raids, Dungeons, Expedition, Bestiary
    (('raid jurásica', 'raid jurasica'), 'rpg:raptor'),
    (('asalto al cráter', 'asalto al crater'), 'rpg:trice'),
    (('incursión del meteorito', 'incursion del meteorito'), 'rpg:mecha'),
    (('incursión orbital', 'incursion orbital'), 'rpg:boss_omega'),
    (('caza relámpago', 'caza relampago'), 'tal_carne'),
    (('expedición abismal', 'expedicion abismal'), 'story_libro'),
    (('piso ', 'zona segura'), 'ui_mapa'),
    (('enfermería', 'enfermeria', 'herido', 'bartolo'), 'medicina'),
    (('diario:', 'crónica', 'cronica'), 'ui_nota'),
    # Story & Travel
    (('modo historia', 'en viaje', 'historia principal', 'expansión', 'expansion', 'capítulo', 'capitulo', 'cap.'), 'story_libro'),
    # Daily Challenge & Workshop
    (('reto de hoy',), 'medal_reto'),
    (('el taller de tamagtrex',), 'mat_engranaje'),
    (('tus materiales', 'desguazar', 'desguace'), 'mat_tornillo'),
    (('tus objetos',), 'tal_mochila'),
    (('equipo de combate',), 'arma_espada'),
    # Bank, Shop, Inventory, Duels, Friends, Armory Sections & Bestiary
    (('armas', 'espada', 'maza', 'garra', 'lanza'), 'arma_espada'),
    (('armadura', 'coraza', 'escudo', 'peto', 'capa'), 'armadura'),
    (('amuleto', 'collar', 'talismán', 'talisman', 'fósil', 'fosil'), 'amuleto'),
    (('accesorio', 'anillo', 'espuela', 'botas', 'casco'), 'accesorio'),
    (('banco', 'saldo', 'intereses', 'plazo fijo', 'tienes ', 'monedas'), 'ui_banco'),
    (('modo duelo', 'tu t-rex', 'tú contra', 'tu contra'), 'rpg:trex'),
    (('tarjeta de cazador', 'compararte con un amigo'), 'ui_tarjeta'),
    (('clasificación', 'clasificacion'), 'medal_trofeo'),
    # Bestiary / Monsters
    (('rata', 'goblin', 'troll', 'orco', 'lagarto'), 'rpg:raptor'),
    (('esqueleto', 'calavera'), 'hueso'),
    (('slime', 'limo', 'babosa'), 'mat_fantasma'),
    (('fantasma', 'espectro', 'sombra'), 'mat_fantasma'),
    (('dragón', 'dragon', 'wyvern'), 'rpg:carno'),
    (('golem', 'gólem', 'roca', 'centinela'), 'rpg:mecha'),
    (('robot', 'dron', 'mecha'), 'rpg:dron'),
    # Hygiene, Album, Settings, Notes, Reports, Stats
    (('perfil visual', 'datos', 'estadísticas', 'estadisticas'), 'ui_grafica'),
    (('higiene', 'ducha'), 'ducha'),
    (('álbum de cromos', 'album de cromos', 'marco '), 'game_cartas'),
    (('nombre de cazador',), 'ui_tarjeta'),
    (('tamaño de t-rex', 'tamano de t-rex'), 'rpg:trex'),
    (('cuánto habla', 'cuanto habla'), 'ui_bocadillo'),
    (('volumen', 'sonido'), 'ui_altavoz'),
    (('pantalla',), 'ui_monitor'),
    (('caquitas',), 'mat_abono'),
    (('partida en varios', 'exporta', 'copias'), 'ui_disquete'),
    (('modo travieso',), 'mat_fantasma'),
    (('qué vigila', 'que vigila'), 'ui_ojo'),
    (('actualiza',), 'ui_nube'),
    (('tema', 'color'), 'ui_paleta'),
    (('notas', 'guárdame una nota', 'guardame una nota', 'aviso'), 'ui_nota'),
    (('informe', 'resumen semanal'), 'ui_grafica'),
)

_TAB_FALLBACK_ICON = {
    'logros': 'medal_trofeo',
    'botin': 'caja',
    'tienda': 'ui_banco',
    'mazmorra': 'arma_espada',
    'taller': 'mat_engranaje',
    'juegos': 'game_mando',
    'notas': 'ui_nota',
    'album': 'game_cartas',
    'historia': 'story_libro',
    'datos': 'ui_grafica',
    'informe': 'ui_grafica',
    'amigos': 'ui_tarjeta',
    'ajustes': 'ui_monitor',
}


def resolve_card_icon(tab, title, lines=(), color='', title_to_icon=None):
    """Resolve `(art_key, slot, cat, pal_override)` for any Panel._card across all tabs."""
    raw_t = str(title or '').strip()
    low_t = raw_t.lower()
    if title_to_icon:
        clean_t = low_t.lstrip(_CLEAN_CARD_PREFIX).replace('✦ obra maestra', '').replace('[puesto]', '').split('·', 1)[0].strip()
        spec = title_to_icon.get(clean_t)
        if spec:
            return (spec[0], spec[1], spec[2], None)
        for known_name, sp_val in title_to_icon.items():
            if len(known_name) >= 5 and known_name in low_t:
                return (sp_val[0], sp_val[1], sp_val[2], None)

    if '🔒' in raw_t or 'confiscado' in low_t or 'por descubrir' in low_t:
        return ('medal_locked', None, None, None)

    if low_t.startswith('ayudante actual') or ('ayudante' in low_t and tab == 'mazmorra'):
        helper_key = 'rpg:trex'
        if 'raptor' in low_t or 'rex' in low_t:
            helper_key = 'rpg:raptor'
        elif 'triceratops' in low_t or 'triki' in low_t:
            helper_key = 'rpg:trice'
        elif 'ankylo' in low_t or 'titan' in low_t:
            helper_key = 'rpg:ankylo'
        elif 'ptero' in low_t or 'oráculo' in low_t or 'oraculo' in low_t:
            helper_key = 'rpg:ptero'
        elif 'spino' in low_t or 'kael' in low_t:
            helper_key = 'rpg:spino'
        elif 'stego' in low_t:
            helper_key = 'rpg:stego'
        return (helper_key, None, None, None)

    for kws, key in _CARD_KW_RULES:
        if any(kw in low_t for kw in kws):
            return (key, None, None, None)

    if tab == 'logros' or low_t.startswith('★') or 'logro' in low_t:
        all_txt = low_t + ' ' + ' '.join(str(x[0]).lower() for x in (lines or ()) if isinstance(x, (tuple, list)) and x)
        pal_ov = None
        if 'legendari' in all_txt or 'suprem' in all_txt:
            pal_ov = dict(_ICON_PAL_BASE, Y='#ff68b4', y='#a62666')
        elif 'platin' in all_txt:
            pal_ov = dict(_ICON_PAL_BASE, Y='#00e5ff', y='#127a96')
        elif 'plat' in all_txt:
            pal_ov = dict(_ICON_PAL_BASE, Y='#c4cfd6', y='#6b7a85')
        elif 'bronc' in all_txt:
            pal_ov = dict(_ICON_PAL_BASE, Y='#ff9d3b', y='#9e6b43')
        return ('medal_trofeo', None, None, pal_ov)

    # Generic fallback by tab / emoji so NO card in the entire UI is ever without pixel art!
    if tab in _TAB_FALLBACK_ICON:
        return (_TAB_FALLBACK_ICON[tab], None, None, None)
    return ('rpg:trex', None, None, None)


def photo_from_art(tk_mod, rows, pal, scale=3, bg='#0d1710'):
    """Build and cache a crisp tkinter PhotoImage from an ASCII sprite matrix."""
    h = len(rows)
    w = len(rows[0]) if h else 0
    key = (tuple(rows), tuple(sorted(pal.items())), int(scale), str(bg))
    cached = _ICON_CACHE.get(key)
    if cached is not None:
        return cached
    img = tk_mod.PhotoImage(width=w * scale, height=h * scale)
    for r_i, row in enumerate(rows):
        y0 = r_i * scale
        for c_i, ch in enumerate(row):
            col = pal.get(ch, bg)
            x0 = c_i * scale
            img.put(col, to=(x0, y0, x0 + scale, y0 + scale))
    _ICON_CACHE[key] = img
    return img


def get_icon_photo(tk_mod, item_id, slot=None, category=None, scale=3, bg='#0d1710', pal_override=None):
    """Return cached 12x12 pixel-art PhotoImage for a shop/armory/workshop/menu item."""
    if isinstance(item_id, str) and item_id.startswith('rpg:'):
        import tamagtrex_rpg_data as rdata
        sp_id = item_id[4:]
        rows = rdata.RPG_SPRITES.get(sp_id, rdata.RPG_SPRITES['trex'])
        return photo_from_art(tk_mod, rows, pal_override or _ICON_PAL_BASE, scale=scale, bg=bg)
    art_key = resolve_item_icon(item_id, slot=slot, category=category)
    rows = ICON_ART.get(art_key, ICON_ART['material'])
    return photo_from_art(tk_mod, rows, pal_override or _ICON_PAL_BASE, scale=scale, bg=bg)


# ---------------------------------------------------------------------------
# 4. Collector Frames (Album Completion Rewards) & Confetti
# ---------------------------------------------------------------------------
def get_album_frame(state, album_mod):
    """Return (label, border_hex, completed_pages) based on claimed or done album pages."""
    if not album_mod:
        return ('Marco Estándar', '#28c755', 0)
    claimed = set(state.get('album_premios', ()) or ())
    done_pages = set()
    alb = state.get('album', {}) or {}
    for pid in getattr(album_mod, 'PAGINAS', {}):
        ids = album_mod.de_pagina(pid)
        if ids and all(int(alb.get(k, 0) or 0) > 0 for k in ids):
            done_pages.add(pid)
    n = max(len(claimed), len(done_pages))
    if n >= 5:
        return ('👑 Marco Dorado Supremo', '#ffd24c', n)
    if n >= 3:
        return ('💎 Marco Cromo Esmeralda', '#00e5ff', n)
    if n >= 1:
        return ('🥉 Marco Coleccionista', '#ff9d3b', n)
    return ('Marco Estándar', '#28c755', 0)


def spawn_canvas_confetti(tk_mod, canvas, accent='#4cff7a'):
    """Launch lightweight pixel confetti across a canvas (safe if closed mid-flight)."""
    try:
        if not canvas or not canvas.winfo_exists():
            return
        w = max(240, int(canvas.winfo_width() or 500))
        h = max(80, int(canvas.winfo_height() or 120))
        colors = [accent, '#ffd24c', '#00e5ff', '#ff5a5a', '#ff68b4', '#ffffff']
        parts = []
        for _ in range(28):
            px = random.randint(12, w - 12)
            py = random.randint(4, 24)
            sz = random.choice((4, 5, 6))
            rid = canvas.create_rectangle(px, py, px + sz, py + sz, fill=random.choice(colors), width=0, tags=('confetti',))
            parts.append([rid, random.uniform(-1.8, 1.8), random.uniform(2.5, 5.2)])

        def _step(left=18):
            try:
                if not canvas.winfo_exists():
                    return
                if left <= 0:
                    canvas.delete('confetti')
                    return
                for p in parts:
                    canvas.move(p[0], p[1], p[2])
                canvas.after(45, lambda: _step(left - 1))
            except Exception:
                pass

        canvas.after(20, _step)
    except Exception:
        pass


# ---------------------------------------------------------------------------
# 5. Desktop Sprite Overlays & Mount Fuji Weather
# ---------------------------------------------------------------------------
_MINI_SWORD = ['...CC', '..CC.', '.CC..', 'YY...', 'B....']
_MINI_SHIELD = ['KKKK', 'KGGK', 'KSSK', '.KK.']
_MINI_LANTERN = ['.KK.', 'KYYK', 'KWWK', '.KK.']
_MINI_UMBRELLA = ['.BBBB.', 'BBBBBB', '..KK..', '..KK..']


def _blit_mini(cv, rows, x0, y0, pal, px):
    for ri, row in enumerate(rows):
        for ci, ch in enumerate(row):
            if ch in pal:
                x = x0 + ci * px
                y = y0 + ri * px
                cv.create_rectangle(x, y, x + px, y + px, fill=pal[ch], width=0)


def is_music_window(exe_name, title_txt=''):
    """Detect common media/music players lightly from already-polled window title/exe."""
    low = f'{exe_name} {title_txt}'.lower()
    return any(k in low for k in ('spotify', 'youtube', 'vlc', 'winamp', 'foobar', 'music', 'tidal', 'deezer', 'soundcloud', 'aimp'))


def draw_dino_overlays(cv, app, s_px, cw, ch, hop, now):
    """Draw equipped gear hints, XP aura, weather props, music notes, and shower bubbles."""
    st = getattr(app, 'state', None)
    if not isinstance(st, dict):
        return
    px = max(2, int(s_px or 3) - 1)
    y_base = ch - 12 * px - int(hop or 0)
    eq = st.get('equipo', {}) or {}
    pal = {'C': '#96f2ff', 'Y': '#ffd24c', 'B': '#8f5d38', 'K': '#101612', 'G': '#4cff7a', 'S': '#b4c2cc', 'W': '#ffffff'}

    # Equipped weapon & armor badges
    if eq.get('arma'):
        _blit_mini(cv, _MINI_SWORD, cw - 6 * px, max(4, y_base - 6), pal, px)
    if eq.get('armadura'):
        _blit_mini(cv, _MINI_SHIELD, 4, max(4, y_base - 2), pal, px)

    # 4h XP Potion aura sparkles
    if now < float(st.get('xp_boost_fin', 0.0) or 0.0):
        tick = int(now * 4) % 4
        pts = ((8, 12), (cw - 14, 16), (12, ch - 18), (cw - 16, ch - 22))
        for idx_p, (sx, sy) in enumerate(pts):
            col = '#4cff7a' if (idx_p + tick) % 2 == 0 else '#00e5ff'
            cv.create_rectangle(sx, sy, sx + px, sy + px, fill=col, width=0)

    # Music reaction notes
    if is_music_window(getattr(app, 'focus_exe', ''), getattr(app, '_last_fg_title', '')):
        dy = (int(now * 6) % 8)
        cv.create_text(cw - 14, max(12, 22 - dy), text='♪', fill='#4cff7a', font=('Segoe UI', max(9, px * 4), 'bold'))
        cv.create_text(14, max(12, 28 - ((dy + 4) % 8)), text='♫', fill='#ffd24c', font=('Segoe UI', max(8, px * 3), 'bold'))

    # Subtle day/night/rain prop
    hr = datetime.datetime.now().hour
    weather_slot = int(now // 900) % 4
    if weather_slot == 2:
        _blit_mini(cv, _MINI_UMBRELLA, 6, 6, {'B': '#3d8bff', 'K': '#c4cfd6'}, max(2, px))
    elif hr >= 21 or hr < 6:
        _blit_mini(cv, _MINI_LANTERN, 6, max(10, ch - 24), {'K': '#445448', 'Y': '#ffb000', 'W': '#fff7cc'}, max(2, px))

    # Interactive shower mode bubbles & hint
    if now < float(getattr(app, '_shower_until', 0.0) or 0.0):
        tick = int(now * 6)
        for i in range(7):
            bx = 18 + ((i * 23 + tick * 5) % max(40, cw - 36))
            by = max(16, ch - 20 - ((i * 19 + tick * 7) % max(36, ch - 34)))
            r = 4 + (i % 3) * 2
            cv.create_oval(bx - r, by - r, bx + r, by + r, outline='#96f2ff', fill='#1e4d5c', width=1)
        cv.create_text(cw // 2, 11, text='🧼 ¡Frota con el ratón!', fill='#96f2ff', font=('Segoe UI', 8, 'bold'))


def draw_fuji_weather(cv, s_px, cw, ch, now):
    """Overlay light day/night/firefly/snow pixels onto the Mount Fuji scene."""
    hr = datetime.datetime.now().hour
    px = max(2, int(s_px or 3))
    slot = int(now // 900) % 4
    if hr >= 21 or hr < 6:
        # Stars & twinkling fireflies
        for sx, sy in ((18, 12), (cw - 24, 14), (cw // 2 - 30, 8), (cw // 2 + 28, 10)):
            cv.create_rectangle(sx, sy, sx + 2, sy + 2, fill='#e6f2ff', width=0)
        blink = int(now * 2) % 2
        for idx_f, (fx, fy) in enumerate(((26, ch - 34), (cw - 28, ch - 28), (cw // 2 + 24, ch - 42))):
            if (idx_f + blink) % 2 == 0:
                cv.create_rectangle(fx, fy, fx + px, fy + px, fill='#a8ff4c', width=0)
    elif 7 <= hr <= 8 or 18 <= hr <= 20:
        # Warm retro sunset sun
        cv.create_oval(cw - 28, 8, cw - 10, 26, fill='#ff8c42', outline='#ffd24c', width=1)
    if slot == 3:
        # Gentle pixel snow
        tick = int(now * 5)
        for i in range(6):
            sx = (14 + i * 27 + tick * 2) % max(40, cw - 10)
            sy = (8 + i * 17 + tick * 3) % max(40, ch - 18)
            cv.create_rectangle(sx, sy, sx + 2, sy + 2, fill='#ffffff', width=0)
    elif slot == 2:
        # Light rain drops
        tick = int(now * 8)
        for i in range(6):
            rx = (10 + i * 29) % max(40, cw - 10)
            ry = (6 + i * 21 + tick * 4) % max(40, ch - 18)
            cv.create_line(rx, ry, rx - 2, ry + 5, fill='#73c2ff', width=1)


# ---------------------------------------------------------------------------
# 6. Interactive Shower, Throwable Toy & Surprise Event
# ---------------------------------------------------------------------------
def start_shower_mode(tk_mod, app):
    """Enable 12s mouse-scrubbing bubble shower directly on the T-Rex sprite."""
    if app.away():
        app.say('¡Está de viaje! Espera a que vuelva para bañarlo.', 4)
        return False
    app._shower_until = time.time() + 12.0
    app._shower_scrubs = 0
    app._shower_last_xy = None
    app.say('🧼 ¡Pasa el ratón por encima del T-Rex para enjabonarlo!', 5)

    cv = getattr(app, 'cv', None)
    if cv is not None and not getattr(app, '_shower_bound', False):
        app._shower_bound = True

        def _on_scrub(ev):
            now = time.time()
            if now >= float(getattr(app, '_shower_until', 0.0) or 0.0):
                return
            last = getattr(app, '_shower_last_xy', None)
            if last is not None and abs(ev.x - last[0]) + abs(ev.y - last[1]) < 14:
                return
            app._shower_last_xy = (ev.x, ev.y)
            app._shower_scrubs = int(getattr(app, '_shower_scrubs', 0) or 0) + 1
            st = app.state
            st['higiene'] = min(100.0, round(float(st.get('higiene', 100.0)) + 5.0, 2))
            if app._shower_scrubs % 3 == 0:
                app.snd.play('pop')
            if app._shower_scrubs >= 12 or st['higiene'] >= 100.0:
                app._shower_until = 0.0
                app._do_hygiene('bano', 25.0, 12, '✨ ¡Ducha interactiva completada! (+12 XP y escamas relucientes)')
                spawn_canvas_confetti(tk_mod, cv)

        try:
            cv.bind('<Motion>', _on_scrub, add='+')
        except Exception:
            pass
    return True


def launch_desktop_toy(tk_mod, app, kind='hueso'):
    """Toss a tiny bouncing bone/ball along the taskbar; the T-Rex chases and catches it."""
    if app.away() or getattr(app, '_toy_win', None) is not None:
        return False
    wa = getattr(app, 'wa', (0, 0, 1280, 800))
    x0, _, x1, y1 = wa
    floor_y = int(app._floor_y() if hasattr(app, '_floor_y') else (y1 - 80))
    cur_x = float(getattr(app, 'x', x0 + 160))
    dir_x = 1 if (cur_x - x0) < (x1 - cur_x) else -1
    tx = max(x0 + 40, min(x1 - 60, cur_x + dir_x * random.randint(210, 340)))
    ty = floor_y + 18

    win = tk_mod.Toplevel(app.root)
    win.overrideredirect(True)
    try:
        win.wm_attributes('-topmost', True)
        win.wm_attributes('-transparentcolor', '#010101')
    except Exception:
        pass
    win.configure(bg='#010101')
    sz = 36
    cv = tk_mod.Canvas(win, width=sz, height=sz, bg='#010101', highlightthickness=0)
    cv.pack()
    photo = get_icon_photo(tk_mod, 'pelota' if kind == 'pelota' else 'hueso', scale=3, bg='#010101')
    win._photo = photo
    cv.create_image(sz // 2, sz // 2, image=photo)
    app._toy_win = win

    state = {'bx': cur_x + dir_x * 20, 'by': float(floor_y - 35), 'vx': (tx - cur_x) / 22.0, 'vy': -7.5, 'ticks': 0}

    def _cleanup():
        w = getattr(app, '_toy_win', None)
        app._toy_win = None
        if w is not None:
            try:
                w.destroy()
            except Exception:
                pass

    def _step():
        if getattr(app, 'closing', False) or getattr(app, '_toy_win', None) is not win:
            _cleanup()
            return
        try:
            if not win.winfo_exists():
                _cleanup()
                return
        except Exception:
            _cleanup()
            return

        state['ticks'] += 1
        if state['by'] < ty or state['vy'] < 0:
            state['bx'] = max(x0 + 20, min(x1 - 48, state['bx'] + state['vx']))
            state['by'] += state['vy']
            state['vy'] += 1.25
            if state['by'] >= ty:
                state['by'] = ty
                state['vy'] = -abs(state['vy']) * 0.45 if abs(state['vy']) > 2.5 else 0.0
                state['vx'] *= 0.4
        win.geometry(f'{sz}x{sz}+{int(state["bx"])}+{int(state["by"])}')

        # Pull T-Rex toward the toy
        pet_x = float(getattr(app, 'x', 0))
        dx = state['bx'] - pet_x
        if abs(dx) > 22:
            step_x = max(-11.0, min(11.0, dx * 0.25))
            app.x = pet_x + step_x
            app.facing = 1 if step_x >= 0 else -1
            if hasattr(app, '_apply_pos'):
                app._apply_pos()
        else:
            # Caught!
            _cleanup()
            reward_c = random.randint(4, 9)
            app.add_coins(reward_c)
            app.add_xp(6)
            try:
                app._mood('carino', 2)
            except Exception:
                pass
            app.happy_until = time.time() + 3.0
            app.snd.play('moneda')
            lbl = '⚽ ¡Pelota atrapada!' if kind == 'pelota' else '🦴 ¡Hueso cazado al vuelo!'
            app.say(f'{lbl} (+{reward_c} 🪙, +6 XP)', 4)
            return

        if state['ticks'] >= 130:
            _cleanup()
            return
        app.root.after(45, _step)

    app.say('🎾 ¡A por él!' if kind == 'pelota' else '🦴 ¡Ve a por el hueso!', 3)
    win.geometry(f'{sz}x{sz}+{int(state["bx"])}+{int(state["by"])}')
    app.root.after(30, _step)
    return True


def spawn_surprise_event(tk_mod, app, taller_mod=None, theme=None):
    """Spawn a clickable Meteorite / Raptor invasion surprise event in a corner."""
    if getattr(app, '_event_win', None) is not None:
        return False
    theme = theme or THEMES[DEFAULT_THEME]
    wa = getattr(app, 'wa', (0, 0, 1280, 800))
    x0, y0, x1, y1 = wa
    win = tk_mod.Toplevel(app.root)
    win.overrideredirect(True)
    try:
        win.wm_attributes('-topmost', True)
    except Exception:
        pass
    win.configure(bg=theme['border'])
    inner = tk_mod.Frame(win, bg=theme['bg2'], padx=8, pady=6)
    inner.pack(padx=2, pady=2)

    is_meteor = random.random() < 0.65
    title = '☄ Meteorito Jurásico' if is_meteor else '🦖 Raptor Invasor'
    tk_mod.Label(inner, text=title, bg=theme['bg2'], fg=theme['gold'], font=('Segoe UI', 9, 'bold')).pack()
    photo = get_icon_photo(tk_mod, 'meteorito' if is_meteor else 'sobre', scale=4, bg=theme['bg2'])
    win._photo = photo
    img_lbl = tk_mod.Label(inner, image=photo, bg=theme['bg2'], cursor='hand2')
    img_lbl.pack(pady=3)
    hp_lbl = tk_mod.Label(inner, text='¡Haz 5 clics! (5/5)', bg=theme['bg2'], fg=theme['accent'], font=('Segoe UI', 8, 'bold'))
    hp_lbl.pack()

    ev_st = {'hp': 5, 'dead': False, 'exp_at': time.time() + 10.0}

    def _close_ev():
        ev_st['dead'] = True
        w = getattr(app, '_event_win', None)
        app._event_win = None
        if w is not None:
            try:
                w.destroy()
            except Exception:
                pass

    def _hit(_=None):
        if ev_st['dead']:
            return
        ev_st['hp'] -= 1
        app.snd.play('pop')
        if ev_st['hp'] <= 0:
            _close_ev()
            coins = random.randint(35, 75)
            app.add_coins(coins)
            app.add_xp(25)
            mat_msg = ''
            mats = getattr(taller_mod, 'MATERIALES', None)
            if isinstance(mats, dict) and mats:
                mk = random.choice(list(mats.keys()))
                inv_m = app.state.setdefault('materiales', {})
                inv_m[mk] = int(inv_m.get(mk, 0) or 0) + 1
                mat_msg = f' + 1 {mats[mk][0]}'
            app.snd.play('reto')
            app.happy_until = time.time() + 3.0
            app.say(f'💥 ¡{title} destruido! +{coins} 🪙, +25 XP{mat_msg}', 6)
            if hasattr(app, '_refresh_panel'):
                app._refresh_panel()
            return
        try:
            hp_lbl.config(text=f"¡Haz clics rápidos! ({ev_st['hp']}/5)")
        except Exception:
            pass

    img_lbl.bind('<Button-1>', _hit)
    win.bind('<Button-1>', _hit)
    px = max(x0 + 20, x1 - 190) if random.random() < 0.5 else (x0 + 24)
    py = max(y0 + 30, y1 - 240)
    win.geometry(f'+{px}+{py}')
    app._event_win = win

    def _tick_ev():
        if ev_st['dead'] or getattr(app, 'closing', False):
            return
        rem = int(max(0, ev_st['exp_at'] - time.time()))
        if rem <= 0:
            _close_ev()
            app.say(f'💨 El {title} pasó de largo...', 3)
            return
        app.root.after(250, _tick_ev)

    app.root.after(250, _tick_ev)
    return True


# ---------------------------------------------------------------------------
# 7. Panel Visual Widgets (Portrait, Attribute Bars, Story Map, Duel Arena)
# ---------------------------------------------------------------------------
def draw_portrait_canvas(tk_mod, parent, app, sprites_mod, state, theme, frame_col):
    """Create a bordered 46x46 mini pixel portrait of the player's current T-Rex."""
    outer = tk_mod.Frame(parent, bg=frame_col, padx=2, pady=2)
    cv = tk_mod.Canvas(outer, width=44, height=44, bg=theme['bg2'], highlightthickness=0)
    cv.pack()
    try:
        etapa = int(state.get('etapa', 0) or 0)
        shiny = bool(state.get('shiny', False))
        pal = sprites_mod.palette_for_stage(etapa, shiny) if sprites_mod else {}
        rows = sprites_mod.build_sprite('open', 'closed', 0, 'normal') if sprites_mod else []
        if rows and pal:
            scale = 2
            x0 = max(0, (44 - len(rows[0]) * scale) // 2)
            y0 = max(2, 44 - len(rows) * scale - 2)
            for ri, row in enumerate(rows):
                for ci, ch in enumerate(row):
                    if ch in pal:
                        x = x0 + ci * scale
                        y = y0 + ri * scale
                        cv.create_rectangle(x, y, x + scale, y + scale, fill=pal[ch], width=0)
        else:
            cv.create_text(22, 22, text='🦖', fill=theme['accent'], font=('Segoe UI', 16))
    except Exception:
        cv.create_text(22, 22, text='🦖', fill=theme['accent'], font=('Segoe UI', 16))
    return outer


def draw_attr_bars_canvas(tk_mod, parent, attrs, attr_defs, theme, font_name):
    """Draw a compact visual horizontal bar chart of all 10 MMO attributes."""
    keys = list(attr_defs.keys())
    h = 16 + len(keys) * 20
    cv = tk_mod.Canvas(parent, width=520, height=h, bg=theme['bg2'], highlightthickness=1, highlightbackground=theme['border'])
    cv.pack(fill='x', padx=8, pady=(4, 8))
    max_v = max([10] + [int(attrs.get(k, 0) or 0) for k in keys])
    bar_cols = ('#ff5a5a', '#4cff7a', '#00e5ff', '#ff68b4', '#ffd24c', '#28c755', '#a8ff4c', '#9d7bff', '#ff9d3b', '#ff4d6d')
    for idx_k, k in enumerate(keys):
        name, icon, _, _ = attr_defs[k]
        val = int(attrs.get(k, 0) or 0)
        y = 10 + idx_k * 20
        col = bar_cols[idx_k % len(bar_cols)]
        cv.create_text(10, y + 6, text=f'{icon} {name[:12]}', anchor='w', fill=theme['fg'], font=(font_name, 8, 'bold'))
        cv.create_rectangle(140, y + 1, 440, y + 12, fill=theme['bg'], outline=theme['border'], width=1)
        fill_w = int(300 * min(1.0, val / max(1, max_v)))
        if fill_w > 0:
            cv.create_rectangle(141, y + 2, 141 + fill_w, y + 11, fill=col, width=0)
        cv.create_text(452, y + 6, text=f'Nv.{val}', anchor='w', fill=col, font=(font_name, 8, 'bold'))
    return cv


def draw_story_map_canvas(tk_mod, parent, done_cap, active_hist, total_caps, main_total, theme, font_name):
    """Render a retro node-and-path World Map for the 50 Story + Expansion chapters."""
    cv = tk_mod.Canvas(parent, width=540, height=130, bg=theme['bg2'], highlightthickness=1, highlightbackground=theme['border'])
    cv.pack(fill='x', padx=8, pady=(2, 8))

    cur = min(total_caps, done_cap + 1)
    in_exp = cur > main_total
    block_start = ((cur - 1) // 10) * 10 + 1
    block_end = min(total_caps, block_start + 9)
    act_title = (
        f'🌋 MAPA EXPANSIÓN (Caps. {block_start}-{block_end} / {total_caps})'
        if in_exp
        else f'🗺 MAPA HISTORIA PRINCIPAL (Caps. {block_start}-{block_end} / {main_total})'
    )
    cv.create_text(12, 14, text=act_title, anchor='w', fill=theme['accent'], font=(font_name, 9, 'bold'))

    # Overall act progress strip at bottom
    total_done_pct = int(round((done_cap / max(1, total_caps)) * 100))
    cv.create_text(528, 14, text=f'{total_done_pct}%', anchor='e', fill=theme['gold'], font=(font_name, 9, 'bold'))

    coords = []
    n_nodes = block_end - block_start + 1
    for i in range(n_nodes):
        nx = 34 + i * 52
        ny = 56 if i % 2 == 0 else 82
        coords.append((block_start + i, nx, ny))

    for i in range(len(coords) - 1):
        c1, x1, y1 = coords[i]
        _, x2, y2 = coords[i + 1]
        col = theme['accent'] if c1 <= done_cap else theme['border']
        cv.create_line(x1, y1, x2, y2, fill=col, width=3)

    for cap_n, nx, ny in coords:
        is_boss = (cap_n % 10 == 0)
        r = 12 if is_boss else 9
        if cap_n <= done_cap:
            fill_c, out_c, txt = theme['accent2'], theme['accent'], '✔'
        elif cap_n == cur:
            fill_c = theme['gold'] if isinstance(active_hist, dict) else '#264d32'
            out_c = theme['accent']
            txt = '🦖'
        else:
            fill_c, out_c, txt = theme['bg'], theme['border'], ('👑' if is_boss else str(cap_n))
        cv.create_oval(nx - r, ny - r, nx + r, ny + r, fill=fill_c, outline=out_c, width=2)
        cv.create_text(nx, ny, text=txt, fill=theme['bg'] if cap_n <= done_cap else theme['fg'], font=(font_name, 7, 'bold'))
        cv.create_text(nx, ny + r + 10, text=f'C{cap_n}', fill=theme['accent'] if cap_n == cur else theme['dim'], font=(font_name, 7))

    cv.create_rectangle(16, 114, 524, 122, fill=theme['bg'], outline=theme['border'], width=1)
    cv.create_rectangle(17, 115, 17 + int(506 * (done_cap / max(1, total_caps))), 121, fill=theme['accent'], width=0)
    return cv


def render_duel_arena(tk_mod, parent, duel_data, sprites_mod, theme, font_name, panel_obj=None):
    """Render an animated 1v1 / 2v2 Duel Arena canvas playing round-by-round events."""
    cv = tk_mod.Canvas(parent, width=540, height=176, bg=theme['bg2'], highlightthickness=1, highlightbackground=theme['border'])
    cv.pack(fill='x', padx=8, pady=(4, 4))

    team_a = duel_data.get('team_a', [])
    team_b = duel_data.get('team_b', [])
    frames = duel_data.get('frames', [])
    # Initial HP snapshot
    hp_map = {}
    max_map = {}
    for idx_a, f in enumerate(team_a):
        hp_map[('A', idx_a)] = int(f.get('max_hp', 80))
        max_map[('A', idx_a)] = max(1, int(f.get('max_hp', 80)))
    for idx_b, f in enumerate(team_b):
        hp_map[('B', idx_b)] = int(f.get('max_hp', 80))
        max_map[('B', idx_b)] = max(1, int(f.get('max_hp', 80)))

    skip_flag = {'done': not bool(frames)}

    def _draw_mini_dino(cx, cy, stage_idx, flip_x, alive=True, lunge=0):
        px = 2
        if not alive:
            cv.create_text(cx, cy, text='🦴', fill=theme['dim'], font=(font_name, 14))
            return
        pal = sprites_mod.palette_for_stage(stage_idx, False) if sprites_mod else {}
        rows = sprites_mod.build_sprite('open', 'open', 0, 'normal') if sprites_mod else []
        if not rows or not pal:
            cv.create_text(cx + lunge, cy, text='🦖', fill=theme['accent'], font=(font_name, 16))
            return
        w_r = len(rows[0])
        x0 = cx + lunge - (w_r * px) // 2
        y0 = cy - (len(rows) * px) // 2
        for ri, row in enumerate(rows):
            src = row[::-1] if flip_x else row
            for ci, ch in enumerate(src):
                if ch in pal:
                    px_x = x0 + ci * px
                    px_y = y0 + ri * px
                    cv.create_rectangle(px_x, px_y, px_x + px, px_y + px, fill=pal[ch], width=0)

    def _redraw(active_key=None, spark_key=None, spark_txt='', banner=''):
        try:
            if not cv.winfo_exists():
                return
        except Exception:
            return
        cv.delete('all')
        # Retro arena floor line
        cv.create_line(14, 142, 526, 142, fill=theme['border'], width=2)
        cv.create_text(270, 14, text=banner or '⚔ ARENA T-REX EN DIRECTO', fill=theme['gold'], font=(font_name, 9, 'bold'))

        pos_a = [(110, 92), (62, 114)]
        pos_b = [(430, 92), (478, 114)]

        for side, team, positions, flip in (('A', team_a, pos_a, True), ('B', team_b, pos_b, False)):
            for i, f in enumerate(team[:2]):
                cx, cy = positions[i]
                key = (side, i)
                cur_hp = max(0, hp_map.get(key, 0))
                mhp = max_map.get(key, 1)
                lunge = (18 if side == 'A' else -18) if active_key == key else 0
                st_idx = int(f.get('stage_idx', 1) or 1)
                _draw_mini_dino(cx, cy, st_idx, flip_x=flip, alive=(cur_hp > 0), lunge=lunge)
                # Name & HP bar above fighter
                short_n = str(f.get('name', 'Dino'))[:16]
                cv.create_text(cx, cy - 34, text=short_n, fill=theme['accent'] if side == 'A' else theme['red'], font=(font_name, 7, 'bold'))
                cv.create_rectangle(cx - 28, cy - 26, cx + 28, cy - 20, fill=theme['bg'], outline=theme['border'], width=1)
                bw = int(54 * (cur_hp / mhp))
                if bw > 0:
                    bcol = theme['accent'] if side == 'A' else theme['red']
                    cv.create_rectangle(cx - 27, cy - 25, cx - 27 + bw, cy - 21, fill=bcol, width=0)
                if spark_key == key and spark_txt:
                    cv.create_text(cx, cy - 4, text=spark_txt, fill=theme['gold'], font=(font_name, 9, 'bold'))

    def _finish_final():
        skip_flag['done'] = True
        for i, f in enumerate(team_a):
            hp_map[('A', i)] = int(f.get('hp', 0))
        for i, f in enumerate(team_b):
            hp_map[('B', i)] = int(f.get('hp', 0))
        _redraw(banner=duel_data.get('reward', 'Combate finalizado'))

    if skip_flag['done']:
        _finish_final()
        return cv

    state_anim = {'step': 0}

    def _play_next():
        if skip_flag['done']:
            return
        try:
            if not cv.winfo_exists():
                return
        except Exception:
            return
        idx = state_anim['step']
        if idx >= len(frames):
            _finish_final()
            return
        fr = frames[idx]
        tkey = (fr['target_side'], fr['target_idx'])
        akey = (fr['atk_side'], fr['atk_idx'])
        hp_map[tkey] = max(0, int(fr['target_hp']))
        spark = '💨 ¡Esquiva!' if fr.get('dodged') else (f"💥 -{fr['dmg']}" if fr.get('crit') else f"-{fr['dmg']}")
        _redraw(active_key=akey, spark_key=tkey, spark_txt=spark, banner=fr.get('txt', ''))
        state_anim['step'] += 1
        cv.after(380, _play_next)

    _redraw(banner='⚔ ¡Comienza el Duelo!')
    cv.after(260, _play_next)

    btn_row = tk_mod.Frame(parent, bg=theme['bg'])
    btn_row.pack(fill='x', padx=8, pady=(0, 6))
    tk_mod.Button(
        btn_row, text='⏩ Saltar animación', command=_finish_final,
        bg=theme['bg2'], fg=theme['accent'], relief='flat', cursor='hand2', font=(font_name, 8, 'bold'), padx=8, pady=2,
    ).pack(side='right')
    return cv
