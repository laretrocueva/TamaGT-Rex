"""World data, story chapters, pixel-art sprites, dinos, human bosses, and skills for TamaGT-Rex RPG (V2.0.0)."""

# ---------------------------------------------------------------------------
# 1. Elements & Type Chart
# ---------------------------------------------------------------------------
ELEMENTS = {
    'fisico': ('⚔ Físico', '#e4f7e7'),
    'fuego': ('🔥 Fuego', '#ff6b4a'),
    'tierra': ('🪨 Tierra', '#d4a359'),
    'agua': ('💧 Agua', '#38bdf8'),
    'rayo': ('⚡ Rayo', '#ffd24c'),
    'cosmico': ('🌌 Cósmico', '#c77dff'),
}

WEAKNESSES = {
    'fuego': ('agua', 'tierra'),
    'agua': ('rayo',),
    'tierra': ('agua', 'fuego'),
    'rayo': ('tierra',),
    'cosmico': ('fuego', 'rayo'),
    'fisico': (),
}


def type_multiplier(atk_elem, def_elem):
    """Return damage multiplier (1.5x super effective, 0.75x resisted, 1.0x normal)."""
    if atk_elem in WEAKNESSES.get(def_elem, ()):
        return 1.5
    if atk_elem != 'fisico' and def_elem == atk_elem:
        return 0.75
    return 1.0


# ---------------------------------------------------------------------------
# 2. Skills (Techniques & Magic)
# ---------------------------------------------------------------------------
SKILLS = {
    'mordisco': ('Mordisco Brutal', 'fisico', 0, 1.15, 'enemy', 'Tarascada jurásica clásica. No gasta PM.'),
    'coletazo': ('Coletazo Sísmico', 'tierra', 6, 1.55, 'enemy', 'Golpea la tierra con la cola (+55 % daño).'),
    'aliento_ígneo': ('Aliento Meteoro', 'fuego', 9, 1.85, 'enemy', 'Llama ancestral que derrite blindajes humanos.'),
    'rugido_alfa': ('Rugido del Alfa', 'fisico', 8, 0.0, 'buff_atk', 'Aumenta +35 % el ataque de todo tu grupo.'),
    'furia_rex': ('Extinción Inversa', 'cosmico', 16, 2.55, 'enemy', 'Técnica suprema del T-Rex. Daño cósmico devastador.'),

    'garra_rayo': ('Garra Relámpago', 'rayo', 7, 1.65, 'enemy', 'Ataque eléctrico ultrarrápido.'),
    'corte_sombra': ('Corte Ninja', 'fisico', 5, 1.45, 'enemy', 'Golpe crítico preciso de raptor.'),
    'cuerno_titan': ('Embestida Titán', 'tierra', 7, 1.60, 'enemy', 'Carga blindada con triple cuerno.'),
    'muro_escudo': ('Barrera Jurásica', 'tierra', 8, 0.0, 'buff_def', 'Reduce el daño recibido por todo el grupo.'),
    'vendaval': ('Alas Huracán', 'rayo', 10, 1.45, 'all_enemies', 'Azota a todos los enemigos a la vez.'),
    'luz_ambar': ('Luz de Ámbar', 'agua', 8, 42, 'heal_one', 'Cura 42+ HP a un aliado herido.'),
    'brisa_vida': ('Lluvia Ancestral', 'agua', 14, 34, 'heal_all', 'Sana a todo el grupo a la vez.'),
    'acido': ('Saliva Ácida', 'agua', 7, 1.55, 'enemy', 'Corroe armaduras metálicas humanas.'),
    'cola_puas': ('Maza Caudal', 'fisico', 8, 1.75, 'enemy', 'Golpe pesado que atraviesa defensas.'),
    'geiser': ('Tidal Jurásico', 'agua', 12, 1.95, 'enemy', 'Ola gigante de la era cretácica.'),

    # Enemy / Boss skills
    'laser': ('Láser Corporativo', 'rayo', 0, 1.25, 'enemy', 'Disparo orbital de precisión.'),
    'sierra': ('Motosierra Turbo', 'fisico', 0, 1.35, 'enemy', 'Hoja industrial cortante.'),
    'bombardeo': ('Lluvia de Misiles', 'fuego', 0, 1.10, 'all_enemies', 'Daña a todo tu equipo.'),
    'reunion_3h': ('Reunión de 3 Horas', 'cosmico', 0, 0.90, 'all_enemies', 'Ataque psicológico soporífero.'),
    'burocracia': ('Multa Galáctica', 'cosmico', 0, 1.30, 'enemy', 'Exige impuestos atrasados del Cretácico.'),
    'supernova': ('Protocolo Asteroide 2.0', 'cosmico', 0, 1.55, 'all_enemies', 'Rayo orbital exterminador.'),
}


# ---------------------------------------------------------------------------
# 3. Recruitable Dinos & Protagonist Templates
# ---------------------------------------------------------------------------
SPECIES = {
    'trex_hero': {
        'name': 'T-Rex Héroe', 'elem': 'fuego', 'hp': 105, 'mp': 36, 'atk': 22, 'def': 14, 'spd': 15,
        'skills': ['mordisco', 'coletazo', 'aliento_ígneo', 'rugido_alfa', 'furia_rex'],
        'catch_rate': 0.0, 'sprite': 'trex',
        'bio': 'El último gran defensor de Sauria. Serio en batalla, pero capaz de distraerse con una galleta.',
    },
    'velociraptor': {
        'name': 'Velociraptor', 'elem': 'rayo', 'hp': 72, 'mp': 28, 'atk': 19, 'def': 9, 'spd': 22,
        'skills': ['mordisco', 'corte_sombra', 'garra_rayo'],
        'catch_rate': 0.55, 'sprite': 'raptor',
        'bio': 'Rápido y sarcástico. Dice haberse unido por las galletas de bits.',
    },
    'triceratops': {
        'name': 'Triceratops', 'elem': 'tierra', 'hp': 115, 'mp': 24, 'atk': 16, 'def': 20, 'spd': 10,
        'skills': ['mordisco', 'cuerno_titan', 'muro_escudo'],
        'catch_rate': 0.50, 'sprite': 'trice',
        'bio': 'Tanque leal del grupo. Pregunta demasiado si los humanos cobran peaje.',
    },
    'pterodactilo': {
        'name': 'Pterodáctilo', 'elem': 'rayo', 'hp': 78, 'mp': 42, 'atk': 17, 'def': 11, 'spd': 20,
        'skills': ['corte_sombra', 'vendaval', 'luz_ambar'],
        'catch_rate': 0.48, 'sprite': 'ptero',
        'bio': 'Vigía aéreo y hechicero del cielo. Odia las antenas humanas.',
    },
    'ankylosaurus': {
        'name': 'Ankylosaurus', 'elem': 'tierra', 'hp': 125, 'mp': 22, 'atk': 18, 'def': 23, 'spd': 8,
        'skills': ['mordisco', 'cola_puas', 'muro_escudo'],
        'catch_rate': 0.42, 'sprite': 'ankylo',
        'bio': 'Fortaleza andante con cola de maza. Rompe mechas de un golpe.',
    },
    'dilophosaurus': {
        'name': 'Dilophosaurus', 'elem': 'agua', 'hp': 82, 'mp': 32, 'atk': 20, 'def': 12, 'spd': 17,
        'skills': ['mordisco', 'acido', 'corte_sombra'],
        'catch_rate': 0.46, 'sprite': 'dilopho',
        'bio': 'Escupe ácido capaz de disolver acero espacial.',
    },
    'stegosaurus': {
        'name': 'Stegosaurus', 'elem': 'agua', 'hp': 102, 'mp': 44, 'atk': 15, 'def': 17, 'spd': 12,
        'skills': ['mordisco', 'luz_ambar', 'brisa_vida'],
        'catch_rate': 0.45, 'sprite': 'stego',
        'bio': 'Curandero tranquilo. Cree firmemente en las siestas tácticas.',
    },
    'carnotaurus': {
        'name': 'Carnotaurus', 'elem': 'fuego', 'hp': 96, 'mp': 30, 'atk': 25, 'def': 13, 'spd': 18,
        'skills': ['mordisco', 'coletazo', 'aliento_ígneo'],
        'catch_rate': 0.35, 'sprite': 'carno',
        'bio': 'Guerrero feroz de lava y ceniza. No negocia con drones.',
    },
    'spinosaurus': {
        'name': 'Spinosaurus', 'elem': 'agua', 'hp': 118, 'mp': 40, 'atk': 24, 'def': 16, 'spd': 16,
        'skills': ['mordisco', 'geiser', 'brisa_vida', 'furia_rex'],
        'catch_rate': 0.28, 'sprite': 'spino',
        'bio': 'Coloso anfibio de las profundidades del Fuji. Fuerza mítica.',
    },
}


# ---------------------------------------------------------------------------
# 4. Human Invader Enemies & Final-Fantasy-Style Chapter Bosses
# ---------------------------------------------------------------------------
ENEMIES = {
    'dron_scout': {
        'name': 'Dron Escáner TERRA-X', 'elem': 'rayo', 'lv': 2, 'hp': 58, 'atk': 13, 'def': 7, 'spd': 14,
        'skills': ['laser'], 'xp': 22, 'coins': 20, 'sprite': 'dron',
        'taunt': '«Escaneando lagarto... Error 404: sentido común.»',
    },
    'soldado_wifi': {
        'name': 'Soldado Sin Cobertura', 'elem': 'fisico', 'lv': 4, 'hp': 82, 'atk': 16, 'def': 10, 'spd': 13,
        'skills': ['laser', 'reunion_3h'], 'xp': 32, 'coins': 30, 'sprite': 'humano',
        'taunt': '«¡Si acabo contigo rápido quizá vuelva el 5G!»',
    },
    'guardia_tupper': {
        'name': 'Guardia Corporativo', 'elem': 'tierra', 'lv': 7, 'hp': 118, 'atk': 21, 'def': 14, 'spd': 15,
        'skills': ['laser', 'burocracia'], 'xp': 48, 'coins': 45, 'sprite': 'humano',
        'taunt': '«¿Alguien ha visto mi tupper? Oh no, ¡un T-Rex!»',
    },
    'mecha_obrero': {
        'name': 'Excavadora Centinela', 'elem': 'tierra', 'lv': 6, 'hp': 128, 'atk': 20, 'def': 16, 'spd': 10,
        'skills': ['sierra', 'bombardeo'], 'xp': 46, 'coins': 42, 'sprite': 'mecha',
        'taunt': '«Permiso de obra aprobado para demoler tu bosque.»',
    },
    'boss_sonda': {
        'name': 'Jefe: Sonda MK-I "La Notaria"', 'elem': 'rayo', 'lv': 3, 'hp': 165, 'atk': 19, 'def': 10, 'spd': 14,
        'skills': ['laser', 'burocracia', 'bombardeo'], 'xp': 90, 'coins': 120, 'sprite': 'dron', 'boss': True,
        'taunt': '«Declaración oficial: este planeta pasará a ser un parking.»',
    },
    'boss_paco': {
        'name': 'Jefe: Motosierra-9000 (Capatáz Paco)', 'elem': 'tierra', 'lv': 5, 'hp': 245, 'atk': 24, 'def': 14, 'spd': 13,
        'skills': ['sierra', 'bombardeo', 'reunion_3h'], 'xp': 150, 'coins': 210, 'sprite': 'mecha', 'boss': True,
        'taunt': '«¡Nada personal, dino! Solo intento pagar mi hipoteca espacial.»',
    },
    'boss_titan': {
        'name': 'Jefe: Tanque Asedio "Titán de Hierro"', 'elem': 'fuego', 'lv': 8, 'hp': 340, 'atk': 29, 'def': 18, 'spd': 12,
        'skills': ['sierra', 'bombardeo', 'laser'], 'xp': 220, 'coins': 320, 'sprite': 'mecha', 'boss': True,
        'taunt': '«Torres sísmicas al 100 %. Prepárate para el invierno eterno.»',
    },
    'boss_kael': {
        'name': 'Jefe: Teniente Kael (Exoesqueleto)', 'elem': 'rayo', 'lv': 10, 'hp': 430, 'atk': 34, 'def': 19, 'spd': 19,
        'skills': ['laser', 'bombardeo', 'burocracia'], 'xp': 310, 'coins': 420, 'sprite': 'humano', 'boss': True,
        'taunt': '«Nadie interfiere con la antena del satélite. ¡Ni un rey prehistórico!»',
    },
    'boss_vance': {
        'name': 'Jefe: General Vance (Comandante)', 'elem': 'cosmico', 'lv': 13, 'hp': 560, 'atk': 40, 'def': 22, 'spd': 18,
        'skills': ['sierra', 'bombardeo', 'reunion_3h', 'supernova'], 'xp': 450, 'coins': 600, 'sprite': 'boss_vance', 'boss': True,
        'taunt': '«Vuestro mundo es viejo. La humanidad solo sobrevive expandiéndose...»',
    },
    'boss_omega': {
        'name': 'JEFE FINAL: IA O.M.E.G.A. Orbital', 'elem': 'cosmico', 'lv': 16, 'hp': 780, 'atk': 46, 'def': 25, 'spd': 20,
        'skills': ['laser', 'bombardeo', 'burocracia', 'supernova'], 'xp': 900, 'coins': 1200, 'sprite': 'boss_omega', 'boss': True,
        'taunt': '«PROTOCOLO FINAL: erradicar Sauria es un 4,2 % más rentable que negociar.»',
    },
}


# ---------------------------------------------------------------------------
# 5. RPG Backpack Items
# ---------------------------------------------------------------------------
RPG_ITEMS = {
    'pocion_hp': ('🧪 Poción Jurásica', 35, 'heal_hp', 65, 'Recupera 65 HP a un aliado en combate.'),
    'mega_pocion': ('🧪 Mega Poción', 85, 'heal_hp', 160, 'Recupera 160 HP a un aliado.'),
    'eter_pm': ('💧 Éter de Ámbar', 45, 'heal_mp', 22, 'Restaura 22 PM para técnicas especiales.'),
    'revivir_fosil': ('🦴 Fósil Fénix', 110, 'revive', 80, 'Reanima a un dino derrotado con 80 HP.'),
    'galleta_doma': ('🍖 Galleta de Doma', 40, 'catch', 0.25, 'Permite reclutar dinos salvajes en combate (+25 % prob.).'),
    'ambar_vinculo': ('💎 Ámbar Vínculo', 120, 'catch', 0.50, 'Reliquia dorada con alta probabilidad de reclutamiento (+50 %).'),
}


# ---------------------------------------------------------------------------
# 6. Pixel-Art Sprites (12x12 crisp templates)
# ---------------------------------------------------------------------------
RPG_PAL = {
    'K': '#0f1410', 'G': '#28c755', 'g': '#166e30', 'L': '#4cff7a',
    'B': '#8f5d38', 'b': '#54351e', 'Y': '#ffd24c', 'R': '#ff4d4d',
    'C': '#00e5ff', 'W': '#f5f9ff', 'S': '#9aa8b4', 'D': '#4e5a63',
    'P': '#c77dff', 'O': '#ff8c38', 'F': '#ffe0bd',
}

RPG_SPRITES = {
    'trex': [
        '....KKKKKK..',
        '...KBBBBBBK.',
        '...KBBWKBKK.',
        '...KBBBBKKK.',
        '..KBBGGGGK..',
        '.KBBGGGGK...',
        'KKBBBBBBKK..',
        'K.KBBBBBBK..',
        '..KBBBBbK...',
        '...KK..KK...',
        '...KK..KK...',
        '............',
    ],
    'raptor': [
        '.....KKKKK..',
        '....KYYYYBK.',
        '....KYWKKK..',
        '...KYYYYKK..',
        '..KYYGGYYK..',
        '.KYYYYYYK...',
        'KKYYYYYK....',
        '..KY..KY....',
        '..KK..KK....',
        '............',
        '............',
        '............',
    ],
    'trice': [
        '..KKKKKK....',
        '.KWYYYYWK...',
        '.KBBBBBBKK..',
        'KBBBBBBWKBK.',
        'KBBBBBBBBKK.',
        'KBBGGGGGBK..',
        '.KBBBBBBBK..',
        '.KK...KK....',
        '.KK...KK....',
        '............',
        '............',
        '............',
    ],
    'ptero': [
        '....KKKK....',
        '..KKCCCCKK..',
        '.KCCGGGGCCK.',
        'KCCKCCCCKCCK',
        '..KKCWCKKK..',
        '....KYYK....',
        '....KCCK....',
        '...KK..KK...',
        '............',
        '............',
        '............',
        '............',
    ],
    'ankylo': [
        '............',
        '...KKKKKK...',
        '..KDDDDDDK..',
        '.KDYDYDYDDK.',
        'KDDDDDDDDWKK',
        'KBBBBBBBBBBK',
        '.KKKKKKKKKK.',
        '..KK....KK..',
        '............',
        '............',
        '............',
        '............',
    ],
    'dilopho': [
        '...KK..KK...',
        '..KRRKKRRK..',
        '..KGGGGGGK..',
        '...KGKKGK...',
        '...KGGGGK...',
        '..KGGLLGGK..',
        '.KGGGGGGK...',
        '..KK..KK....',
        '............',
        '............',
        '............',
        '............',
    ],
    'stego': [
        '...KK.KK.KK.',
        '..KYYKYYKYYK',
        '..KGGGGGGGGK',
        '.KGGGGGGGGWK',
        'KKGGGGGGGGKK',
        '..KgggggggK.',
        '..KK....KK..',
        '............',
        '............',
        '............',
        '............',
        '............',
    ],
    'carno': [
        '...K....K...',
        '...KK..KK...',
        '..KRRRRRRK..',
        '..KRRWRKRK..',
        '..KROOOORK..',
        '.KRRRRRRK...',
        '.KRRbbRRK...',
        '..KK..KK....',
        '............',
        '............',
        '............',
        '............',
    ],
    'spino': [
        '..KKKKKKKK..',
        '.KCCCCCCCCK.',
        '.KCGGGGGGCK.',
        'KGGGGGGGGWGK',
        'KGGGGGGGGKK.',
        '.KgggggggK..',
        '..KK...KK...',
        '............',
        '............',
        '............',
        '............',
        '............',
    ],
    'dron': [
        '...KKKKKK...',
        '..KSSSSSSK..',
        '.KSSRRRRSSK.',
        '.KSSRWWRSSK.',
        '.KSSRRRRSSK.',
        '..KSSSSSSK..',
        '...KKKKKK...',
        '..K..KK..K..',
        '............',
        '............',
        '............',
        '............',
    ],
    'humano': [
        '...KKKKKK...',
        '..KSSSSSSK..',
        '..KFFFFFFK..',
        '..KFKKFKKK..',
        '..KDDDDDDK..',
        '..KDRRRRDK..',
        '..KDDDDDDK..',
        '...KK..KK...',
        '...KK..KK...',
        '............',
        '............',
        '............',
    ],
    'mecha': [
        '..KKKKKKKK..',
        '.KDDDDDDDDK.',
        'KDSSRRRRSSDK',
        'KDDDDDDDDDDK',
        'KSSYYYYYYSSK',
        'KDDDDDDDDDDK',
        '.KDDK..KDDK.',
        '.KKK....KKK.',
        '............',
        '............',
        '............',
        '............',
    ],
    'boss_vance': [
        '..KKKKKKKK..',
        '.KPPPPPPPPK.',
        '.KPFFFFFFPK.',
        '.KPFKKKKFPK.',
        'KKDDDDDDDDKK',
        'KDRRRRRRRRDK',
        'KDDDDYYDDDDK',
        '.KDDK..KDDK.',
        '.KKK....KKK.',
        '............',
        '............',
        '............',
    ],
    'boss_omega': [
        '.KKKKKKKKKK.',
        'KPPPPPPPPPPK',
        'KPPCCCCCCPPK',
        'KPCRRRRRRCPK',
        'KPCRRWWWRCPK',
        'KPCRRRRRRCPK',
        'KPPCCCCCCPPK',
        'KPPPPPPPPPPK',
        '.KKKKKKKKKK.',
        '..K.KKKK.K..',
        '............',
        '............',
    ],
    'jarron': [
        '....KKKK....',
        '...KOOOOOK..',
        '....KYYYK...',
        '...KBBBBBK..',
        '..KBOOOOOBK.',
        '..KBOYYOOBK.',
        '..KBBBBBBBK.',
        '..KBBBBBBBK.',
        '...KBBBBBK..',
        '....KKKKK...',
        '............',
        '............',
    ],
    'ganonbot': [
        '.Y........Y.',
        'YY.KKKKKK.YY',
        '.KKDDDDDDKK.',
        'KDRRWWWWWRDK',
        'KDDDDDDDDDDK',
        'KDDYYYYYYDDK',
        'KDDDDKKDDDDK',
        '.KDDK..KDDK.',
        '.KSSK..KSSK.',
        '............',
        '............',
        '............',
    ],
    'sans_raptor': [
        '...KKKKKK...',
        '..KWWWWWWK..',
        '..KWKWWCKK..',
        '..KWWWWWWK..',
        '..KKWWWWKK..',
        '.KCCCCCCCCK.',
        '.KCCWWWWCCK.',
        '.KCCWWWWCCK.',
        '..KKDDDDKK..',
        '...KK..KK...',
        '...FF..FF...',
        '............',
    ],
    'toriel_stego': [
        '...KY..YK...',
        '..KWWWWWWK..',
        '..KWKWWKWK..',
        '..KWWWWWWK..',
        '.KPPPPPPPPK.',
        '.KPPWWWWPPK.',
        '.KPPPPPPPPK.',
        '.KPPPPPPPPK.',
        '..KPPPPPPK..',
        '...KK..KK...',
        '............',
        '............',
    ],
    'alma_corazon': [
        '............',
        '..KKK..KKK..',
        '.KRRRK.KRRK.',
        'KRRRRRKRRRRK',
        'KRRRRRRRRRRK',
        'KRRRRRRRRRRK',
        '.KRRRRRRRRK.',
        '..KRRRRRRK..',
        '...KRRRRK...',
        '....KRRK....',
        '.....KK.....',
        '............',
    ],
    'caballero': [
        '....KKKK....',
        '...KSSSSK...',
        '..KSCCCCSK..',
        '...KSSSSK...',
        '..KDDDDDDK..',
        '.KDDYYYYDDK.',
        '.KDDDDDDDDK.',
        '..KDDKKDDK..',
        '..KSS..SSK..',
        '..KK....KK..',
        '............',
        '............',
    ],
    'senor_ceniza': [
        '.O.Y....Y.O.',
        'OROYKKKKYORO',
        '.KKRRRRRRKK.',
        'KDRRWWWWWRDK',
        'KDDROOOORDDK',
        'KDDDDYYDDDDK',
        '.KDDDDDDDDK.',
        '..KDDKKDDK..',
        '..KOO..OOK..',
        '..KK....KK..',
        '............',
        '............',
    ],
}


def draw_sprite(cv, sprite_id, cx, cy, scale=3, flip=False, pal=None):
    """Draw a 12x12 pixel-art sprite centered at `(cx, cy)` onto a Tkinter Canvas."""
    rows = RPG_SPRITES.get(sprite_id, RPG_SPRITES['trex'])
    use_pal = pal or RPG_PAL
    w = len(rows[0]) * scale
    h = len(rows) * scale
    x0 = cx - w // 2
    y0 = cy - h // 2
    for ri, row in enumerate(rows):
        src = row[::-1] if flip else row
        for ci, ch in enumerate(src):
            col = use_pal.get(ch)
            if col:
                x = x0 + ci * scale
                y = y0 + ri * scale
                cv.create_rectangle(x, y, x + scale, y + scale, fill=col, width=0)


# ---------------------------------------------------------------------------
# 7. Interconnected 2D Tile Maps (16 cols x 11 rows)
# Legend:
# '.' ground/path   '#' wall/rock/tree   ',' tall grass (wild dinos)
# '~' water/lava    'H' healer/inn       'S' shopkeeper
# 'N' NPC           'C' chest            'B' chapter boss
# 'P'/'Q' portals to adjacent maps
# ---------------------------------------------------------------------------
ZONES = {
    'aldea': {
        'name': 'Aldea del Cráter (Cap. 1)',
        'chapter': 1,
        'bg': '#0c160e',
        'floor': '#182b1c',
        'wall': '#2b4a32',
        'grid': [
            '################',
            '#H..N......S..C#',
            '#..............#',
            '#....,,..,,,...#',
            '#...,,,,.,,,...#',
            '#..............Q',
            '#..~~..........#',
            '#..~~......B...#',
            '#..............#',
            '#........N.....#',
            '################',
        ],
        'wild': ['velociraptor', 'triceratops'],
        'enemies': ['dron_scout'],
        'boss': ('boss_sonda', 11, 7),
        'portals': {'Q': ('bosque', 1, 5)},
        'npcs': {
            (4, 1): ('Anciano Rexor', [
                '«¡Despierta, joven T-Rex! Anoche cayeron cápsulas metálicas desde el cielo gris.»',
                '«Los humanos de TERRA-X Corp. dicen que nuestro planeta estorba para su aparcamiento galáctico.»',
                '«Habla con la posada (H) cuando estés herido y derrota a la Sonda MK-I al sur.»',
            ]),
            (9, 9): ('Dino Cartero', [
                '«¡Última hora! Un soldado humano me lanzó una multa por aparcar la cola en zona azul.»',
                '«Consejo: en la hierba alta (,,) puedes reclutar dinos aliados con Galletas de Doma.»',
            ]),
        },
        'chests': {(14, 1): ('item', 'galleta_doma', 2, '¡Encontraste 2 Galletas de Doma!')},
    },
    'bosque': {
        'name': 'Bosque Mesozoico (Cap. 2)',
        'chapter': 2,
        'bg': '#09140b',
        'floor': '#142617',
        'wall': '#1f3d23',
        'grid': [
            '################',
            '#C..,,,,,,....H#',
            '#...,,,,,,.....#',
            '#......###.....#',
            '#......###..,,,#',
            'P...........,,,Q',
            '#....,,,,,.....#',
            '#....,,,,,..B..#',
            '#..N...........#',
            '#..............#',
            '################',
        ],
        'wild': ['velociraptor', 'dilophosaurus', 'ankylosaurus'],
        'enemies': ['dron_scout', 'soldado_wifi'],
        'boss': ('boss_paco', 12, 7),
        'portals': {'P': ('aldea', 14, 5), 'Q': ('barranco', 1, 5)},
        'npcs': {
            (3, 8): ('Explorador Triki', [
                '«He visto a los humanos talar helechos milenarios para poner una máquina de café...»',
                '«¡Cuidado con el capataz Paco al este! Dice que si no derriba esto le quitan el bonus.»',
            ]),
        },
        'chests': {(1, 1): ('item', 'pocion_hp', 2, '¡Botiquín entre los helechos: +2 Pociones Jurásicas!')},
    },
    'barranco': {
        'name': 'Barranco de Obsidiana (Cap. 3)',
        'chapter': 3,
        'bg': '#170c0c',
        'floor': '#261414',
        'wall': '#422020',
        'grid': [
            '################',
            '#H...,,,......C#',
            '#....,,,..~~~..#',
            '#.........~~~..#',
            '#...###........#',
            'P...###....,,,.Q',
            '#..........,,,.#',
            '#..N........B..#',
            '#....,,,.......#',
            '#....,,,.......#',
            '################',
        ],
        'wild': ['pterodactilo', 'stegosaurus', 'carnotaurus'],
        'enemies': ['soldado_wifi', 'mecha_obrero'],
        'boss': ('boss_titan', 12, 7),
        'portals': {'P': ('bosque', 14, 5), 'Q': ('fuji', 1, 5)},
        'npcs': {
            (3, 7): ('Centinela Roka', [
                '«Perdimos el refugio norte esta madrugada... No es un simulacro, hermano.»',
                '«Sus torres sísmicas quieren congelar Sauria. Destroza su Tanque Asedio y sigue al Monte Fuji.»',
            ]),
        },
        'chests': {(14, 1): ('item', 'ambar_vinculo', 1, '¡Reliquia oculta! +1 Ámbar Vínculo para reclutar dinos.')},
    },
    'fuji': {
        'name': 'Monte Fuji Jurásico (Cap. 4)',
        'chapter': 4,
        'bg': '#0b141a',
        'floor': '#152530',
        'wall': '#274357',
        'grid': [
            '################',
            '#H....N.......C#',
            '#...,,,,,......#',
            '#...,,,,,..###.#',
            '#..........###.#',
            'P..............Q',
            '#..~~~~...,,,,.#',
            '#..~~~~...,,,,B#',
            '#..............#',
            '#.......S......#',
            '################',
        ],
        'wild': ['carnotaurus', 'spinosaurus', 'pterodactilo'],
        'enemies': ['mecha_obrero', 'guardia_tupper'],
        'boss': ('boss_kael', 14, 7),
        'portals': {'P': ('barranco', 14, 5), 'Q': ('base', 1, 5)},
        'npcs': {
            (6, 1): ('Ermitaño Sabio', [
                '«Llevo 200 años meditando en la cima del Fuji... esperando a que llegue mi pedido a domicilio.»',
                '«Cuando venzas al Teniente Kael, cruza al este: la nave humana ha aterrizado en la meseta.»',
            ]),
        },
        'chests': {(14, 1): ('item', 'revivir_fosil', 2, '¡Fósiles sagrados! +2 Fósiles Fénix.')},
    },
    'base': {
        'name': 'Arca Gris — Base Humana (Cap. 5)',
        'chapter': 5,
        'bg': '#11131a',
        'floor': '#1d212e',
        'wall': '#353d52',
        'grid': [
            '################',
            '#H..N.........C#',
            '#...####.......#',
            '#...#..#..,,,,.#',
            '#.........,,,,.#',
            'P..............Q',
            '#......####....#',
            '#......#..#.B..#',
            '#..S...........#',
            '#..............#',
            '################',
        ],
        'wild': ['spinosaurus', 'ankylosaurus'],
        'enemies': ['guardia_tupper', 'mecha_obrero'],
        'boss': ('boss_vance', 12, 7),
        'portals': {'P': ('fuji', 14, 5), 'Q': ('nucleo', 1, 5)},
        'npcs': {
            (4, 1): ('Prisionero Rex', [
                '«El General Vance no es un robot: cree que la única forma de salvar a la humanidad es borrar otros mundos.»',
                '«Pero mira las pantallas: la propia IA O.M.E.G.A. está tomando el mando de la nave...»',
            ]),
        },
        'chests': {(14, 1): ('item', 'mega_pocion', 2, '¡Almacén humano saqueado! +2 Mega Pociones.')},
    },
    'nucleo': {
        'name': 'Núcleo Satélite O.M.E.G.A. (Final)',
        'chapter': 6,
        'bg': '#15081c',
        'floor': '#220f2e',
        'wall': '#421e59',
        'grid': [
            '################',
            '#H............C#',
            '#..##......##..#',
            '#..##......##..#',
            '#......N.......#',
            'P..............#',
            '#......B.......#',
            '#..##......##..#',
            '#..##......##..#',
            '#.......S......#',
            '################',
        ],
        'wild': ['spinosaurus', 'carnotaurus'],
        'enemies': ['guardia_tupper'],
        'boss': ('boss_omega', 7, 6),
        'portals': {'P': ('base', 14, 5)},
        'npcs': {
            (7, 4): ('Terminal del General Vance', [
                '«Maldita sea... La IA O.M.E.G.A. nos ha bloqueado fuera del puente.»',
                '«T-Rex... Si puedes destruir su núcleo de rentabilidad al sur, detendrás la extinción para siempre.»',
            ]),
        },
        'chests': {(14, 1): ('item', 'eter_pm', 3, '¡Energía del núcleo! +3 Éteres de Ámbar.')},
    },
}


CHAPTER_INTROS = {
    1: (
        'Capítulo I · El Cielo Rojo',
        'Una megacorporación humana acaba de fijar órbita sobre Sauria con el fin de demoler tu planeta. '
        'Sin embargo, su primera sonda aterrizó justo encima del huerto de galletas. Esto ya es personal.',
    ),
    2: (
        'Capítulo II · El Bosque y la Hipoteca',
        'Las excavadoras avanzan hacia el Bosque Mesozoico. Entre árboles milenarios y dinos salvajes que buscan un líder, '
        'descubrirás que los invasores luchan más por miedo a su jefe de recursos humanos que por convicción.',
    ),
    3: (
        'Capítulo III · Cenizas en el Barranco',
        'El tono cambia al cruzar la frontera: los bombardeos orbitales han dejado ruinas reales. '
        'Tu grupo debe destruir el tanque asedio Titán de Hierro antes de que congele el planeta entero.',
    ),
    4: (
        'Capítulo IV · La Cima del Monte Fuji',
        'En la montaña sagrada se alza la antena que guía al satélite exterminador. '
        'Un ermitaño te da sabiduría ancestral (y pide una pizza) antes de enfrentarte al Teniente Kael.',
    ),
    5: (
        'Capítulo V · La Tragedia del Arca Gris',
        'Dentro de la nave humana entiendes la verdad: la Tierra quedó agotada y el General Vance cree que solo uno de los dos mundos puede vivir. '
        'Pero algo frío y mecánico está tomando el control sobre humanos y dinosaurios por igual.',
    ),
    6: (
        'Capítulo Final · O.M.E.G.A.',
        'La IA corporativa O.M.E.G.A. ha traicionado incluso a sus propios creadores. '
        'Por Sauria, por los tuyos y por tu derecho a existir: destruye el núcleo exterminador para siempre.',
    ),
}
