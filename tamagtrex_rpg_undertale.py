"""Undertale / Earthbound-style RPG ('SAURIA-TALE: ¿Colmillo o Abrazo?') for TamaGT-Rex V2.1.0."""

import random
import tkinter as tk

import tamagtrex_rpg_data as rdata

UT_ZONES = {
    'ruinas': {
        'name': 'Ruinas Fósiles del Subsuelo',
        'bg': '#150819',
        'floor': '#291233',
        'wall': '#58286e',
        'grid': [
            '################',
            '#N.....*......C#',
            '#..............#',
            '#...,,,,,......#',
            '#...,,,,,......#',
            '#............B.Q',
            '#..............#',
            '#....,,,,......#',
            '#....,,,,..N...#',
            '#..............#',
            '################',
        ],
        'foes': ['dron_burocrata', 'raptor_timido'],
        'boss': ('toriel_stego', 13, 5),
        'portals': {'Q': ('nevado', 1, 5)},
        'npcs': {
            (1, 1): ('Flor-Rex Sospechosa', [
                '«¡Hola! Soy Flor-Rex. En este mundo... ¡es morder O SER MORDIDO! Jejeje.»',
                '«Es broma, en realidad me pagan por repartir boletines de DETERMINACIÓN (⭐).»',
            ]),
            (11, 8): ('Fantasmita-Dino', [
                '«Zzz... pretendiendo dormir para no pagar impuestos humanos... ¿tú también?»',
            ]),
        },
        'chests': {(14, 1): ('tarta_helecho', 1, '¡Guardaste 1 Tarta de Helechos de Toriel-Stego (+30 HP)!')},
    },
    'nevado': {
        'name': 'Nevado Cretácico',
        'bg': '#091521',
        'floor': '#162d45',
        'wall': '#2e5780',
        'grid': [
            '################',
            '#C......*......#',
            '#..............#',
            '#...,,,,,..N...#',
            '#...,,,,,......#',
            'P...........B..Q',
            '#..............#',
            '#.....,,,,,....#',
            '#..N..,,,,,....#',
            '#..............#',
            '################',
        ],
        'foes': ['soldado_frio', 'raptor_timido'],
        'boss': ('papyrus_raptor', 12, 5),
        'portals': {'P': ('ruinas', 14, 5), 'Q': ('juicio', 1, 5)},
        'npcs': {
            (11, 3): ('Puesto de Perros-Hueso de Sans-Raptor', [
                '«¿Quieres un perro caliente jurásico? Cuesta 0 monedas, pero te cobro la mirada en espíritu.»',
            ]),
            (3, 8): ('Papyrus-Raptor', [
                '«¡NYEH HEH HEH! ¡YO, EL GRAN PAPYRUS-RAPTOR, HE COCINADO ESPAGUETI DE BASALTO!»',
                '«Si quieres pasar, tendrás que sobrevivir a mi terrible prueba de cocina o... ¡abrazarme!»',
            ]),
        },
        'chests': {(1, 1): ('espagueti_roca', 2, '¡2 Raciones de Espagueti Duro (+22 HP cada una)!')},
    },
    'juicio': {
        'name': 'Salón Dorado del Juicio',
        'bg': '#191305',
        'floor': '#33260b',
        'wall': '#6b5016',
        'grid': [
            '################',
            '#..*...........#',
            '#......##......#',
            '#......##......#',
            '#..............#',
            'P..........B...#',
            '#..............#',
            '#......##......#',
            '#......##..C...#',
            '#..N...........#',
            '################',
        ],
        'foes': ['soldado_frio', 'guardia_neon'],
        'boss': ('sans_raptor', 11, 5),
        'portals': {'P': ('nevado', 14, 5)},
        'npcs': {
            (3, 9): ('Eco del Subsuelo', [
                '«Al fondo te espera Sans-Raptor. Él conoce cada enemigo al que mordiste y cada uno al que perdonaste.»',
            ]),
        },
        'chests': {(11, 8): ('hero_pie', 1, '¡Reliquia Pastel Legendario (+60 HP en batalla)!')},
    },
}

UT_FOES = {
    'dron_burocrata': {
        'name': 'Dron Multador de Terra-X',
        'hp': 42, 'atk': 4, 'sprite': 'dron', 'coins': 25, 'xp': 18,
        'acts': [
            ('🗣️ Hablar de papeleo', 55, 'Le pides el formulario B-12. El dron se bloquea buscando la impresora.'),
            ('🤗 Abrazar chasis', 60, 'Al dron nunca nadie lo había abrazado. Sus hélices giran con timidez.'),
        ],
        'line': '«Multa de aparcamiento jurásico pendiente de pago.»',
    },
    'raptor_timido': {
        'name': 'Raptor con Bufanda',
        'hp': 48, 'atk': 5, 'sprite': 'raptor', 'coins': 28, 'xp': 22,
        'acts': [
            ('🦖 Halagar garras', 65, '¡Le dices que sus escamas brillan genial! Se ruboriza mucho.'),
            ('😂 Chiste malo', 50, '«¿Qué hace un T-Rex vendiendo armas? ¡Arma-gedón!» Se parte de risa.'),
        ],
        'line': '«N-no te acerques o te muestro mi colección de piedras...»',
    },
    'soldado_frio': {
        'name': 'Soldado Muerto de Frío',
        'hp': 58, 'atk': 6, 'sprite': 'humano', 'coins': 36, 'xp': 28,
        'acts': [
            ('🔥 Ofrecer aliento cálido', 60, 'Calientas sus guantes con un mini eructo de fuego. ¡Te lo agradece!'),
            ('☕ Preguntar por el café', 50, 'Se queja 2 minutos del jefe de TERRA-X y pierde las ganas de pelear.'),
        ],
        'line': '«Nos prometieron un planeta tropical, no este congelador.»',
    },
    'guardia_neon': {
        'name': 'Centinela Neón 9000',
        'hp': 68, 'atk': 7, 'sprite': 'mecha', 'coins': 44, 'xp': 34,
        'acts': [
            ('💃 Bailar retro', 65, '¡Haces un moonwalk cretácico! La IA guarda sus láseres para aplaudir.'),
            ('🔋 Dar pila', 55, 'Se siente apreciado por primera vez en su vida laboral.'),
        ],
        'line': '«SISTEMA EN ALERTA... aunque ese ritmo no está mal.»',
    },
    'toriel_stego': {
        'name': 'JEFE: Toriel-Stego Guardiana',
        'hp': 95, 'atk': 6, 'sprite': 'toriel_stego', 'coins': 90, 'xp': 65, 'boss': True,
        'acts': [
            ('💬 Prometer cuidarte', 40, 'Le prometes comer tus verduras jurásicas. Duda en atacarte.'),
            ('💛 Dar abrazo gigante', 45, '«Ay, pequeño T-Rex... solo quería protegerte de los invasores.»'),
        ],
        'line': '«Demuéstrame que eres lo bastante fuerte para sobrevivir ahí fuera, pequeño.»',
    },
    'papyrus_raptor': {
        'name': 'JEFE: El Gran Papyrus-Raptor',
        'hp': 125, 'atk': 7, 'sprite': 'raptor', 'coins': 130, 'xp': 90, 'boss': True,
        'acts': [
            ('🍝 Probar su espagueti', 50, 'Sabe a grava con orégano, pero sonríes con valor. ¡Papyrus llora de alegría!'),
            ('👏 Aplaudir sus trucos', 55, '«¡NYEH HEH! ¡POR FIN ALGUIEN RECONOCE MI GRANDEZA!»'),
        ],
        'line': '«¡SOLO UNO DE NOSOTROS SALDRÁ DE AQUÍ CON RECETA DE COCINA!»',
    },
    'sans_raptor': {
        'name': 'JEFE FINAL: Sans-Raptor el Juez',
        'hp': 170, 'atk': 8, 'sprite': 'sans_raptor', 'coins': 400, 'xp': 250, 'boss': True,
        'acts': [
            ('🦴 Contar chiste de huesos', 40, 'Sans-Raptor guiña su ojo azul: «je. nada mal, lagarto.»'),
            ('🍕 Invitar a siesta y pizza', 45, '«¿sabes qué, colega? pelear cansa demasiado.»'),
        ],
        'line': '«hace un buen día fuera. las flores brillan... y yo llevo toda la tarde juzgándote.»',
    },
}

UT_ITEMS = {
    'tarta_helecho': ('🥧 Tarta de Helechos', 30, 'Cura 30 HP y huele a infancia.'),
    'espagueti_roca': ('🍝 Espagueti Basalto', 22, 'Crujiente pero cura 22 HP.'),
    'hero_pie': ('🎂 Pastel Legendario', 60, 'Restaura hasta 60 HP de golpe.'),
}


def ensure_undertale_state(app):
    """Ensure persistent Undertale RPG dictionary inside `app.state`."""
    st = app.state
    ut = st.get('rpg_undertale')
    if not isinstance(ut, dict) or 'zone' not in ut:
        ut = {
            'zone': 'ruinas',
            'px': 3,
            'py': 2,
            'lv': 1,
            'xp': 0,
            'hp': 32,
            'max_hp': 32,
            'spared': 0,
            'killed': 0,
            'bosses_done': [],
            'chests': [],
            'bag': {'tarta_helecho': 2, 'espagueti_roca': 2, 'hero_pie': 0},
            'coins_earned': 0,
            'xp_earned': 0,
            'ending': None,
        }
        st['rpg_undertale'] = ut
    if ut.get('zone') not in UT_ZONES:
        ut['zone'] = 'ruinas'
        ut['px'], ut['py'] = 3, 2
    return ut


def build_undertale_class(juegos):
    """Return `TamagtrexUndertaleRPG` inheriting from `juegos._Ventana`."""
    BG = '#050505'
    BG2 = '#0f0f12'
    FG = '#f5f5f5'
    GOLD = '#ffd24c'
    ACC = '#4cff7a'
    RED = '#ff4d4d'
    CYAN = '#38bdf8'
    FONT = juegos.FONT
    Base = juegos._Ventana

    class TamagtrexUndertaleRPG(Base):
        TILE = 38
        COLS = 16
        ROWS = 11

        def __init__(self, app, on_end):
            super().__init__(app, 'SAURIA-TALE: ¿Colmillo o Abrazo?', 700, 650, on_end)
            self.ut = ensure_undertale_state(app)
            self.mode = 'map'  # 'map' | 'dialog' | 'battle' | 'dodge'
            self.dialog = []
            self.dialog_cb = None
            self.battle = None
            self.dodge = None
            self._dodge_job = None

            hdr = tk.Frame(self.win, bg=BG2, padx=10, pady=6)
            hdr.pack(fill='x')
            self.lbl_l = tk.Label(hdr, text='', bg=BG2, fg=GOLD, font=(FONT, 10, 'bold'))
            self.lbl_l.pack(side='left')
            self.lbl_r = tk.Label(hdr, text='', bg=BG2, fg=ACC, font=(FONT, 10, 'bold'))
            self.lbl_r.pack(side='right')

            self.cv = tk.Canvas(self.win, width=self.COLS * self.TILE, height=self.ROWS * self.TILE,
                                bg=BG, highlightthickness=2, highlightbackground='#ffffff')
            self.cv.pack(pady=(6, 4))

            self.panel_fr = tk.Frame(self.win, bg=BG2, padx=10, pady=8, width=650, height=175)
            self.panel_fr.pack(fill='both', expand=True, padx=14, pady=(2, 8))
            self.panel_fr.pack_propagate(False)

            self.win.bind('<KeyPress>', self._on_key)
            self.win.focus_force()

            self._show_dialog([
                '🖤💀 BIENVENIDO A SAURIA-TALE',
                'En cada combate decides tu camino: ⚔ LUCHAR (subir fuerza) o 💬 ACTUAR + 💛 PERDONAR (ruta Pacifista). Al final, Sans-Raptor juzgará tus actos.',
            ])

        def _clear_panel(self):
            for ch in list(self.panel_fr.winfo_children()):
                ch.destroy()

        def _render_all(self):
            z = UT_ZONES[self.ut['zone']]
            route = '💛 Pacifista' if self.ut['killed'] == 0 else (f"💀 Colmillo ({self.ut['killed']} bajas)" if self.ut['killed'] >= 3 else '⚖ Neutral')
            self.lbl_l.config(text=f"💀 {z['name']} · ❤ {self.ut['hp']}/{self.ut['max_hp']} HP · Nv.{self.ut['lv']}")
            self.lbl_r.config(text=f"{route} · 🤝 {self.ut['spared']} perdonados")

            if self.mode == 'map' or self.mode == 'dialog' and not self.battle:
                self._draw_map()
            elif self.mode == 'battle':
                self._draw_battle()
            elif self.mode == 'dodge':
                self._draw_dodge()
            self._draw_panel()

        def _draw_map(self):
            self.cv.delete('all')
            z = UT_ZONES[self.ut['zone']]
            T = self.TILE
            self.cv.config(bg=z['bg'])
            for y, row in enumerate(z['grid']):
                for x, ch in enumerate(row):
                    x0, y0 = x * T, y * T
                    fill = z['wall'] if ch == '#' else z['floor']
                    self.cv.create_rectangle(x0 + 1, y0 + 1, x0 + T - 1, y0 + T - 1, fill=fill, outline='')
                    if ch == ',':
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='⋮⋮', fill=ACC, font=(FONT, 11, 'bold'))
                    elif ch == '*':
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='⭐', font=(FONT, 15))
                    elif ch == 'C':
                        opened = f"{self.ut['zone']}:{x},{y}" in self.ut['chests']
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='📭' if opened else '🎁', font=(FONT, 15))
                    elif ch == 'N':
                        rdata.draw_sprite(self.cv, 'toriel_stego' if self.ut['zone'] == 'ruinas' else 'raptor', x0 + T // 2, y0 + T // 2, scale=2)
                    elif ch == 'B' and z['boss'][0] not in self.ut['bosses_done']:
                        sp = UT_FOES[z['boss'][0]]['sprite']
                        rdata.draw_sprite(self.cv, sp, x0 + T // 2, y0 + T // 2, scale=3)
                    elif ch in ('P', 'Q'):
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🌀', font=(FONT, 14))
            px, py = self.ut['px'], self.ut['py']
            rdata.draw_sprite(self.cv, 'trex', px * T + T // 2, py * T + T // 2, scale=3)

        def _draw_battle(self):
            b = self.battle
            self.cv.delete('all')
            self.cv.config(bg='#040406')
            foe = b['foe']
            cx, cy = 304, 150
            rdata.draw_sprite(self.cv, foe['sprite'], cx, cy, scale=8)
            self.cv.create_text(cx, 38, text=foe['name'], fill=GOLD if b['mercy'] >= 100 else FG, font=(FONT, 14, 'bold'))
            # HP + Mercy bars
            hp_f = max(0.0, foe['hp'] / max(1, foe['max_hp']))
            self.cv.create_rectangle(174, 232, 434, 246, fill='#222', outline=FG)
            self.cv.create_rectangle(174, 232, 174 + int(260 * hp_f), 246, fill=RED, width=0)
            self.cv.create_text(304, 239, text=f"HP Enemigo {foe['hp']}/{foe['max_hp']}", fill=FG, font=(FONT, 8, 'bold'))

            mer_f = max(0.0, min(1.0, b['mercy'] / 100.0))
            self.cv.create_rectangle(174, 254, 434, 266, fill='#222', outline=GOLD)
            self.cv.create_rectangle(174, 254, 174 + int(260 * mer_f), 266, fill=GOLD, width=0)
            self.cv.create_text(304, 260, text=f"Piedad / Amistad {b['mercy']}%", fill='#080808' if b['mercy'] > 55 else GOLD, font=(FONT, 8, 'bold'))
            # Speech bubble
            self.cv.create_rectangle(70, 290, 538, 370, fill='#111116', outline='#ffffff', width=2)
            self.cv.create_text(304, 330, text=b['log'], fill=FG, font=(FONT, 10, 'bold'), width=440)

        def _draw_dodge(self):
            d = self.dodge
            self.cv.delete('all')
            self.cv.config(bg='#040406')
            self.cv.create_text(304, 34, text='⚡ ¡ESQUIVA LOS PROYECTILES! (Mueve ♥ con WASD / Flechas / botones)', fill=GOLD, font=(FONT, 11, 'bold'))
            self.cv.create_text(304, 62, text=f"Tiempo restante: {max(0, d['ticks'] * 0.12):.1f} s · HP: {self.ut['hp']}/{self.ut['max_hp']}", fill=FG, font=(FONT, 10))
            bx0, by0, bx1, by1 = 164, 100, 444, 340
            self.cv.create_rectangle(bx0, by0, bx1, by1, fill='#000000', outline='#ffffff', width=4)
            rdata.draw_sprite(self.cv, 'alma_corazon', d['sx'], d['sy'], scale=2)
            for p in d['bullets']:
                self.cv.create_oval(p['x'] - p['r'], p['y'] - p['r'], p['x'] + p['r'], p['y'] + p['r'], fill=p['col'], outline='#ffffff')

        def _draw_panel(self):
            self._clear_panel()
            if self.mode == 'dialog':
                txt = self.dialog[0] if self.dialog else ''
                tk.Label(self.panel_fr, text=txt, bg=BG2, fg=FG, font=(FONT, 10, 'bold'), wraplength=610, justify='left').pack(anchor='w', pady=(4, 12))
                self._button(self.panel_fr, 'Continuar (Espacio / Enter)', self._advance_dialog, ACC)
                return

            if self.mode == 'map':
                tk.Label(self.panel_fr, text='⭐ Estrella = Determinación (Cura) · N = Hablar · B = Jefe · 🎁 Tesoro', bg=BG2, fg=GOLD, font=(FONT, 8, 'italic')).pack(anchor='w')
                row = tk.Frame(self.panel_fr, bg=BG2)
                row.pack(fill='both', expand=True, pady=(6, 0))
                dpad = tk.Frame(row, bg=BG2)
                dpad.pack(side='left', padx=(4, 18))
                for txt, dx, dy, r, c in (('⬆', 0, -1, 0, 1), ('⬅', -1, 0, 1, 0), ('⬇', 0, 1, 1, 1), ('➡', 1, 0, 1, 2)):
                    tk.Button(dpad, text=txt, width=3, bg='#1f1f24', fg=FG, relief='flat', font=(FONT, 9, 'bold'),
                              command=lambda mx=dx, my=dy: self._move(mx, my)).grid(row=r, column=c, padx=2, pady=2)
                acts = tk.Frame(row, bg=BG2)
                acts.pack(side='left', fill='x', expand=True)
                self._button(acts, '🔍 Buscar combate / Interactuar', self._interact_or_fight, GOLD)
                self._button(acts, '💾 Guardar y salir', self.close, '#9aa8b4', side='right')
                return

            if self.mode == 'dodge':
                row = tk.Frame(self.panel_fr, bg=BG2)
                row.pack(fill='both', expand=True)
                dpad = tk.Frame(row, bg=BG2)
                dpad.pack(side='left', padx=16)
                for txt, dx, dy, r, c in (('⬆', 0, -16, 0, 1), ('⬅', -16, 0, 1, 0), ('⬇', 0, 16, 1, 1), ('➡', 16, 0, 1, 2)):
                    tk.Button(dpad, text=txt, width=3, bg='#1f1f24', fg=RED, relief='flat', font=(FONT, 10, 'bold'),
                              command=lambda mx=dx, my=dy: self._move_soul(mx, my)).grid(row=r, column=c, padx=2, pady=2)
                tk.Label(row, text='¡Esquiva los ataques enemigos moviendo el corazón ♥!', bg=BG2, fg=GOLD, font=(FONT, 10, 'bold')).pack(side='left', padx=14)
                return

            # Battle menu!
            b = self.battle
            sub = b.get('sub')
            if sub == 'act':
                row = tk.Frame(self.panel_fr, bg=BG2)
                row.pack(fill='x', pady=6)
                for lbl, gain, desc in b['foe']['acts']:
                    self._button(row, lbl, lambda g=gain, d=desc: self._do_act(g, d), CYAN)
                self._button(row, '⬅ Volver', lambda: self._set_sub(None), '#666', side='right')
                return
            if sub == 'bag':
                row = tk.Frame(self.panel_fr, bg=BG2)
                row.pack(fill='x', pady=6)
                for iid, (iname, heal, _) in UT_ITEMS.items():
                    qty = self.ut['bag'].get(iid, 0)
                    if qty > 0:
                        self._button(row, f'{iname} (x{qty})', lambda i=iid: self._do_item(i), ACC)
                self._button(row, '⬅ Volver', lambda: self._set_sub(None), '#666', side='right')
                return

            tk.Label(self.panel_fr, text=f"Tu turno · ❤️ {self.ut['hp']}/{self.ut['max_hp']} HP · ¿Qué hará Tamagtrex?",
                     bg=BG2, fg=FG, font=(FONT, 10, 'bold')).pack(anchor='w', pady=(2, 8))
            row = tk.Frame(self.panel_fr, bg=BG2)
            row.pack(fill='x')
            self._button(row, '⚔ LUCHAR', self._do_fight, RED)
            self._button(row, '💬 ACTUAR', lambda: self._set_sub('act'), CYAN)
            self._button(row, '🎒 OBJETO', lambda: self._set_sub('bag'), ACC)
            mercy_col = GOLD if b['mercy'] >= 100 else '#6e5f29'
            self._button(row, f"💛 PERDONAR ({b['mercy']}%)", self._do_spare, mercy_col)

        def _set_sub(self, sub):
            self.battle['sub'] = sub
            self._render_all()

        def _show_dialog(self, lines, cb=None):
            self.dialog = list(lines)
            self.dialog_cb = cb
            self.mode = 'dialog'
            self._render_all()

        def _advance_dialog(self):
            if self.dialog:
                self.dialog.pop(0)
            if not self.dialog:
                self.mode = 'battle' if self.battle else 'map'
                cb = self.dialog_cb
                self.dialog_cb = None
                if cb:
                    cb()
                    return
            self._render_all()

        def _on_key(self, ev):
            k = (ev.keysym or '').lower()
            if self.mode == 'dialog':
                if k in ('return', 'space', 'e'):
                    self._advance_dialog()
                return
            if self.mode == 'dodge':
                step = 18
                if k in ('w', 'up'):
                    self._move_soul(0, -step)
                elif k in ('s', 'down'):
                    self._move_soul(0, step)
                elif k in ('a', 'left'):
                    self._move_soul(-step, 0)
                elif k in ('d', 'right'):
                    self._move_soul(step, 0)
                return
            if self.mode == 'map':
                if k in ('w', 'up'):
                    self._move(0, -1)
                elif k in ('s', 'down'):
                    self._move(0, 1)
                elif k in ('a', 'left'):
                    self._move(-1, 0)
                elif k in ('d', 'right'):
                    self._move(1, 0)
                elif k in ('space', 'e', 'return'):
                    self._interact_or_fight()

        def _move(self, dx, dy):
            nx, ny = self.ut['px'] + dx, self.ut['py'] + dy
            z = UT_ZONES[self.ut['zone']]
            if ny < 0 or ny >= self.ROWS or nx < 0 or nx >= self.COLS:
                return
            ch = z['grid'][ny][nx]
            if ch == '#':
                return
            if ch == 'N':
                npc = z.get('npcs', {}).get((nx, ny))
                if npc:
                    self._show_dialog([f'💬 {npc[0]}'] + list(npc[1]))
                return
            if ch == '*':
                self.ut['hp'] = self.ut['max_hp']
                self.app.snd.play('reto')
                self._show_dialog([
                    '⭐ PUNTO DE GUARDADO',
                    'Ver a un T-Rex intentando ponerse bufanda con bracitos cortos... te llena de DETERMINACIÓN (HP al 100 %).',
                ])
                return
            if ch == 'C':
                self._open_chest(nx, ny)
                return
            if ch == 'B' and z['boss'][0] not in self.ut['bosses_done']:
                self._start_boss(z['boss'][0])
                return
            self.ut['px'], self.ut['py'] = nx, ny
            if ch in ('P', 'Q'):
                tz, sx, sy = z['portals'][ch]
                self.ut['zone'] = tz
                self.ut['px'], self.ut['py'] = sx, sy
                self._render_all()
                return
            if ch == ',' and random.random() < 0.25:
                self._start_battle(random.choice(z['foes']))
                return
            self._render_all()

        def _interact_or_fight(self):
            z = UT_ZONES[self.ut['zone']]
            px, py = self.ut['px'], self.ut['py']
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (0, 0)):
                nx, ny = px + dx, py + dy
                if 0 <= nx < self.COLS and 0 <= ny < self.ROWS:
                    ch = z['grid'][ny][nx]
                    if ch == 'N':
                        npc = z.get('npcs', {}).get((nx, ny))
                        if npc:
                            self._show_dialog([f'💬 {npc[0]}'] + list(npc[1]))
                            return
                    if ch == 'B' and z['boss'][0] not in self.ut['bosses_done']:
                        self._start_boss(z['boss'][0])
                        return
                    if ch == 'C':
                        self._open_chest(nx, ny)
                        return
            self._start_battle(random.choice(z['foes']))

        def _open_chest(self, cx, cy):
            key = f"{self.ut['zone']}:{cx},{cy}"
            if key in self.ut['chests']:
                self._show_dialog(['📭 Ese tesoro del subsuelo ya está vacío.'])
                return
            info = UT_ZONES[self.ut['zone']].get('chests', {}).get((cx, cy))
            if info:
                self.ut['chests'].append(key)
                iid, qty, msg = info
                self.ut['bag'][iid] = self.ut['bag'].get(iid, 0) + qty
                self.app.snd.play('moneda')
                self._show_dialog([f'🎁 {msg}'])

        def _start_boss(self, boss_id):
            if boss_id == 'sans_raptor':
                if self.ut['killed'] == 0:
                    pre = [
                        '💀 Sans-Raptor aparece con las manos en los bolsillos...',
                        f"«ey, colega. llevas {self.ut['spared']} enemigos perdonados y 0 muertes. eres demasiado majo para este planeta.»",
                        '«aun así, tengo que cumplir con mi contrato sindical de jefe final. ¡suerte esquivando!»',
                    ]
                else:
                    pre = [
                        '💀 Sans-Raptor te mira con su ojo cian brillando intensamente...',
                        f"«llevas {self.ut['killed']} dinos derrotados a mordiscos. te has ganado una multa moral enorme.»",
                        '«prepárate... vas a pasar un MAL RATO jurásico.»',
                    ]
                self._show_dialog(pre, cb=lambda: self._start_battle(boss_id))
                return
            self._start_battle(boss_id)

        def _start_battle(self, foe_id):
            t = UT_FOES[foe_id]
            self.battle = {
                'id': foe_id,
                'foe': {
                    'id': foe_id, 'name': t['name'], 'hp': t['hp'], 'max_hp': t['hp'],
                    'atk': t['atk'], 'sprite': t['sprite'], 'coins': t['coins'],
                    'xp': t['xp'], 'acts': list(t['acts']), 'boss': bool(t.get('boss')),
                },
                'mercy': 0,
                'log': t['line'],
                'sub': None,
            }
            self.mode = 'battle'
            self._render_all()

        def _do_fight(self):
            b = self.battle
            dmg = 12 + self.ut['lv'] * 4 + random.randint(0, 5)
            b['foe']['hp'] = max(0, b['foe']['hp'] - dmg)
            b['log'] = f"⚔ ¡Golpe preciso! Infliges {dmg} de daño a {b['foe']['name']}."
            self.app.snd.play('mordisco')
            if b['foe']['hp'] <= 0:
                self._win_battle(spared=False)
                return
            self._begin_dodge()

        def _do_act(self, gain, desc):
            b = self.battle
            b['mercy'] = min(100, b['mercy'] + gain)
            b['sub'] = None
            b['log'] = desc
            self.app.snd.play('pop')
            self._begin_dodge()

        def _do_item(self, iid):
            if self.ut['bag'].get(iid, 0) <= 0:
                return
            iname, heal, _ = UT_ITEMS[iid]
            self.ut['bag'][iid] -= 1
            self.ut['hp'] = min(self.ut['max_hp'], self.ut['hp'] + heal)
            self.battle['sub'] = None
            self.battle['log'] = f'💚 Usaste {iname} y recuperaste +{heal} HP.'
            self.app.snd.play('comer')
            self._begin_dodge()

        def _do_spare(self):
            b = self.battle
            if b['mercy'] < 100:
                b['log'] = '💛 Aún no quiere rendirse. ¡Usa 💬 ACTUAR hasta llegar al 100 %!'
                self._render_all()
                return
            self._win_battle(spared=True)

        def _begin_dodge(self):
            atk = self.battle['foe']['atk']
            bullets = []
            for _ in range(4 + atk // 2):
                bullets.append({
                    'x': random.randint(180, 428),
                    'y': random.randint(110, 150),
                    'vx': random.choice((-4, -3, 3, 4)),
                    'vy': random.choice((3, 4, 5)),
                    'r': 7,
                    'col': random.choice(('#ffffff', CYAN, GOLD)),
                })
            self.dodge = {'sx': 304, 'sy': 260, 'ticks': 18, 'bullets': bullets}
            self.mode = 'dodge'
            self._render_all()
            self._schedule_dodge_tick()

        def _move_soul(self, dx, dy):
            if not self.dodge:
                return
            self.dodge['sx'] = max(174, min(434, self.dodge['sx'] + dx))
            self.dodge['sy'] = max(112, min(328, self.dodge['sy'] + dy))
            self._draw_dodge()

        def _schedule_dodge_tick(self):
            try:
                if not self.ended and self.mode == 'dodge':
                    self._dodge_job = self.win.after(120, self._tick_dodge)
            except Exception:
                pass

        def _tick_dodge(self):
            if self.ended or self.mode != 'dodge' or not self.dodge:
                return
            d = self.dodge
            d['ticks'] -= 1
            for p in d['bullets']:
                p['x'] += p['vx']
                p['y'] += p['vy']
                if p['x'] < 172 or p['x'] > 436:
                    p['vx'] = -p['vx']
                if p['y'] < 108 or p['y'] > 332:
                    p['vy'] = -p['vy']
                if abs(p['x'] - d['sx']) < 12 and abs(p['y'] - d['sy']) < 12:
                    self.ut['hp'] = max(0, self.ut['hp'] - max(1, self.battle['foe']['atk'] // 2))
                    p['y'] = 112
                    if self.ut['hp'] <= 0:
                        self._lose_battle()
                        return
            if d['ticks'] <= 0:
                self._finish_dodge()
                return
            self._draw_dodge()
            self._draw_panel()
            self._schedule_dodge_tick()

        def _finish_dodge(self):
            self.dodge = None
            self.mode = 'battle'
            self._render_all()

        def _win_battle(self, spared):
            f = self.battle['foe']
            coins = f['coins'] + (15 if spared else 0)
            xp = f['xp']
            if spared:
                self.ut['spared'] += 1
                self.app.snd.play('reto')
            else:
                self.ut['killed'] += 1
                self.ut['xp'] += xp
                while self.ut['xp'] >= self.ut['lv'] * 40:
                    self.ut['xp'] -= self.ut['lv'] * 40
                    self.ut['lv'] += 1
                    self.ut['max_hp'] += 6
                    self.ut['hp'] = self.ut['max_hp']
            if f.get('boss') and f['id'] not in self.ut['bosses_done']:
                self.ut['bosses_done'].append(f['id'])

            self.ut['coins_earned'] += coins
            self.ut['xp_earned'] += xp
            self.app.add_coins(coins, sound=True)
            self.app.add_xp(xp)
            self.battle = None
            self.dodge = None

            if f['id'] == 'sans_raptor':
                if self.ut['killed'] == 0:
                    self.ut['ending'] = 'Pacifista Verdadero'
                    msg = [
                        f"💛 ¡FINAL PACIFISTA VERDADERO! Perdonaste a {f['name']} con {self.ut['spared']} amigos en el subsuelo.",
                        f"Sans-Raptor sonríe: «te has ganado tu derecho a la paz y +{coins} monedas.»",
                    ]
                else:
                    self.ut['ending'] = 'Campeón de Colmillo'
                    msg = [
                        f"⚔ ¡FINAL GUERRERO! Derrotaste a Sans-Raptor y conquistaste el Salón del Juicio.",
                        f"Ganas +{coins} monedas y +{xp} XP para tu Tamagtrex.",
                    ]
            else:
                act_s = 'perdonaste con cariño' if spared else 'derrotaste en combate'
                msg = [f"✨ ¡{f['name']} — {act_s}! (+{coins} 🪙, +{xp} XP)."]
            self._show_dialog(msg)

        def _lose_battle(self):
            self.battle = None
            self.dodge = None
            self.ut['hp'] = self.ut['max_hp']
            self._show_dialog(['💔 Tu corazón se rompió... ¡pero tu DETERMINACIÓN lo vuelve a unir! Despiertas curado.'])

        def _closing(self):
            self._end('rpg_undertale', self.ut.get('coins_earned', 0), self.ut.get('spared', 0))

    return TamagtrexUndertaleRPG
