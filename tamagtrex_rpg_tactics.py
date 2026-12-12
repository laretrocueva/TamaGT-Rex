"""Fire Emblem + Chrono Trigger + Dark Souls Tactical RPG ('T-Rex Emblem: Escuadrón Jurásico') for TamaGT-Rex V2.1.0."""

import random
import tkinter as tk

import tamagtrex_rpg_data as rdata

WEP_ICON = {'espada': '⚔', 'lanza': '🔱', 'hacha': '🪓', 'arco': '🏹'}
WEP_BEATS = {'espada': 'hacha', 'hacha': 'lanza', 'lanza': 'espada'}


def weapon_mult(atk_w, def_w):
    """Classic Fire Emblem weapon triangle multiplier."""
    if WEP_BEATS.get(atk_w) == def_w:
        return 1.35
    if WEP_BEATS.get(def_w) == atk_w:
        return 0.75
    return 1.0


TAC_STAGES = [
    {
        'title': 'Era 1 · 65M a.C. — Valle del Impacto',
        'intro': 'Los portales temporales de TERRA-X han abierto brechas en cuatro épocas. ¡Mueve a tu escuadrón con el Triángulo de Armas (⚔>🪓>🔱>⚔)!',
        'grid': [
            '............',
            '..TT....##..',
            '..G.....F...',
            '....##......',
            '......##....',
            '..F......T..',
            '....TT...G..',
            '............',
        ],
        'enemies': [
            ('Soldado Hacha', 'hacha', 'humano', 9, 2, 34, 13, 6, 1),
            ('Dron Lanza', 'lanza', 'dron', 9, 5, 32, 12, 7, 1),
            ('Capitán Espada', 'espada', 'caballero', 10, 3, 44, 15, 8, 1),
        ],
        'reward': (90, 65),
    },
    {
        'title': 'Era 2 · Año 1993 — Parque Arcade',
        'intro': '¡Viaje al pasado retro! Unas máquinas recreativas cobran vida vigiladas por caballeros de chapa.',
        'grid': [
            '............',
            '.F..##....T.',
            '....##..G...',
            '..T......F..',
            '.....##.....',
            '.G...##...T.',
            '..T.....F...',
            '............',
        ],
        'enemies': [
            ('Guardia Lanza', 'lanza', 'caballero', 8, 1, 42, 15, 9, 1),
            ('Obrero Hacha', 'hacha', 'mecha', 9, 4, 48, 17, 10, 1),
            ('Dron Francotirador', 'arco', 'dron', 10, 6, 36, 16, 6, 2),
        ],
        'reward': (140, 95),
    },
    {
        'title': 'Era 3 · Año 3000 — Fortaleza Ciber-Jura',
        'intro': 'En el futuro, los rascacielos humanos rodean nuestra reserva natural. Usa las Fogatas 🔥 para recargar Estus.',
        'grid': [
            '....##......',
            '.G..##..F...',
            '..T......TT.',
            '....LL......',
            '....LL..##..',
            '..F.....##..',
            '..TT....G...',
            '............',
        ],
        'enemies': [
            ('Centinela Espada', 'espada', 'caballero', 8, 2, 52, 18, 10, 1),
            ('Tanque Hacha', 'hacha', 'mecha', 9, 5, 60, 20, 12, 1),
            ('Teniente Lanza', 'lanza', 'humano', 10, 3, 56, 21, 11, 1),
            ('Sonda Láser', 'arco', 'dron', 10, 6, 44, 19, 7, 2),
        ],
        'reward': (210, 145),
    },
    {
        'title': 'Era 4 · Horizonte del Meteorito (Chrono)',
        'intro': 'Si dos dinosaurios atacan juntos (adyacentes), activan ⚡ Técnica Doble Chrono (+35 % de daño).',
        'grid': [
            '..LL....LL..',
            '.F..T..T..G.',
            '....####....',
            '..T......F..',
            '..G..##..T..',
            '....####....',
            '............',
            '..F......TT.',
        ],
        'enemies': [
            ('General Crono', 'espada', 'caballero', 9, 1, 66, 23, 12, 1),
            ('Mecha Cronos', 'hacha', 'mecha', 9, 5, 72, 24, 13, 1),
            ('Lancer Orbital', 'lanza', 'dron', 10, 3, 62, 22, 11, 1),
        ],
        'reward': (300, 200),
    },
    {
        'title': 'Era Final · Trono del Señor de la Ceniza',
        'intro': '«¡Prende la fogata jurásica!» Solo el Escuadrón puede derrotar al Señor de la Ceniza Cósmica de TERRA-X.',
        'grid': [
            '....LLLL....',
            '.G..####..F.',
            '..T......T..',
            '....F..F....',
            '..T......T..',
            '.F..####..G.',
            '....LLLL....',
            '............',
        ],
        'enemies': [
            ('Caballero Ceniza', 'lanza', 'caballero', 8, 2, 68, 24, 13, 1),
            ('Verdugo Hacha', 'hacha', 'mecha', 8, 5, 74, 25, 14, 1),
            ('JEFE: Señor de la Ceniza', 'espada', 'senor_ceniza', 10, 3, 115, 29, 15, 1),
        ],
        'reward': (550, 380),
    },
]


def ensure_tactics_state(app):
    """Ensure persistent Fire Emblem tactical RPG dictionary inside `app.state`."""
    st = app.state
    tac = st.get('rpg_tactics')
    if not isinstance(tac, dict) or not tac.get('roster'):
        tac = {
            'stage': 0,
            'wins': 0,
            'estus': 3,
            'coins_earned': 0,
            'xp_earned': 0,
            'roster': [
                {'id': 'rexy', 'name': 'Rexy (Lord)', 'wep': 'espada', 'sprite': 'trex', 'lv': 1, 'max_hp': 42, 'atk': 15, 'def': 8, 'mov': 4, 'rng': 1},
                {'id': 'triki', 'name': 'Triki (Lanza)', 'wep': 'lanza', 'sprite': 'trice', 'lv': 1, 'max_hp': 48, 'atk': 14, 'def': 11, 'mov': 4, 'rng': 1},
                {'id': 'anky', 'name': 'Anky (Hacha)', 'wep': 'hacha', 'sprite': 'ankylo', 'lv': 1, 'max_hp': 52, 'atk': 17, 'def': 12, 'mov': 3, 'rng': 1},
                {'id': 'ptero', 'name': 'Ptero (Arco)', 'wep': 'arco', 'sprite': 'ptero', 'lv': 1, 'max_hp': 34, 'atk': 15, 'def': 6, 'mov': 5, 'rng': 2},
            ],
        }
        st['rpg_tactics'] = tac
    tac['stage'] = max(0, min(len(TAC_STAGES) - 1, int(tac.get('stage', 0) or 0)))
    return tac


def build_tactics_class(juegos):
    """Return `TamagtrexTacticsRPG` inheriting from `juegos._Ventana`."""
    BG = '#090d0a'
    BG2 = '#111a13'
    FG = '#e4f7e7'
    DIM = '#7aa884'
    ACC = '#4cff7a'
    GOLD = '#ffd24c'
    RED = '#ff4d4d'
    CYAN = '#38bdf8'
    FONT = juegos.FONT
    Base = juegos._Ventana

    class TamagtrexTacticsRPG(Base):
        TILE = 48
        COLS = 12
        ROWS = 8

        def __init__(self, app, on_end):
            super().__init__(app, 'T-Rex Emblem: Escuadrón Jurásico', 670, 640, on_end)
            self.tac = ensure_tactics_state(app)
            self.stage_idx = self.tac['stage']
            self.allies = []
            self.foes = []
            self.selected_idx = None
            self.turn = 1
            self.phase = 'player'  # 'player' | 'enemy' | 'done'
            self.log = ''

            hdr = tk.Frame(self.win, bg=BG2, padx=10, pady=6)
            hdr.pack(fill='x')
            self.lbl_l = tk.Label(hdr, text='', bg=BG2, fg=ACC, font=(FONT, 10, 'bold'))
            self.lbl_l.pack(side='left')
            self.lbl_r = tk.Label(hdr, text='', bg=BG2, fg=GOLD, font=(FONT, 9, 'bold'))
            self.lbl_r.pack(side='right')

            self.cv = tk.Canvas(self.win, width=self.COLS * self.TILE, height=self.ROWS * self.TILE,
                                bg=BG, highlightthickness=2, highlightbackground='#1d3322')
            self.cv.pack(pady=(6, 4))
            self.cv.bind('<Button-1>', self._on_click)

            self.panel_fr = tk.Frame(self.win, bg=BG2, padx=10, pady=8, width=630, height=170)
            self.panel_fr.pack(fill='both', expand=True, padx=14, pady=(2, 8))
            self.panel_fr.pack_propagate(False)

            self._start_stage(self.stage_idx)

        def _start_stage(self, idx):
            self.stage_idx = max(0, min(len(TAC_STAGES) - 1, idx))
            st_data = TAC_STAGES[self.stage_idx]
            self.turn = 1
            self.phase = 'player'
            self.selected_idx = 0
            self.tac['estus'] = max(2, int(self.tac.get('estus', 3) or 3))
            self.allies = []
            spawns = ((1, 2), (1, 5), (2, 3), (2, 6))
            for i, u in enumerate(self.tac['roster']):
                ux, uy = spawns[i]
                self.allies.append({
                    'id': u['id'], 'name': u['name'], 'wep': u['wep'], 'sprite': u['sprite'],
                    'lv': u['lv'], 'hp': u['max_hp'], 'max_hp': u['max_hp'],
                    'atk': u['atk'], 'def': u['def'], 'mov': u['mov'], 'rng': u['rng'],
                    'x': ux, 'y': uy, 'acted': False,
                })
            self.foes = []
            for idx_e, (ename, ewep, esp, ex, ey, ehp, eatk, edef, erng) in enumerate(st_data['enemies']):
                self.foes.append({
                    'id': idx_e, 'name': ename, 'wep': ewep, 'sprite': esp,
                    'hp': ehp, 'max_hp': ehp, 'atk': eatk, 'def': edef, 'rng': erng,
                    'x': ex, 'y': ey, 'mov': 3,
                })
            self.log = st_data['intro']
            self._render_all()

        def _tile(self, x, y):
            return TAC_STAGES[self.stage_idx]['grid'][y][x]

        def _unit_at(self, x, y):
            for u in self.allies:
                if u['hp'] > 0 and u['x'] == x and u['y'] == y:
                    return 'ally', u
            for e in self.foes:
                if e['hp'] > 0 and e['x'] == x and e['y'] == y:
                    return 'foe', e
            return None, None

        def _render_all(self):
            st_data = TAC_STAGES[self.stage_idx]
            alive_a = sum(1 for u in self.allies if u['hp'] > 0)
            alive_f = sum(1 for e in self.foes if e['hp'] > 0)
            self.lbl_l.config(text=f"🛡 {st_data['title']} · Turno {self.turn}")
            self.lbl_r.config(text=f"🦖 Aliados {alive_a}/4 · 🤖 Enemigos {alive_f} · 🧪 Estus {self.tac['estus']}")

            self.cv.delete('all')
            T = self.TILE
            sel = self.allies[self.selected_idx] if (self.selected_idx is not None and self.selected_idx < len(self.allies) and self.allies[self.selected_idx]['hp'] > 0) else None
            grid = st_data['grid']

            for y in range(self.ROWS):
                for x in range(self.COLS):
                    ch = grid[y][x]
                    x0, y0 = x * T, y * T
                    fill = '#152418'
                    if ch == '#':
                        fill = '#38423b'
                    elif ch == 'T':
                        fill = '#193b21'
                    elif ch == 'F':
                        fill = '#2d3748'
                    elif ch == 'G':
                        fill = '#3b2412'
                    elif ch == 'L':
                        fill = '#6b1f14'
                    self.cv.create_rectangle(x0 + 1, y0 + 1, x0 + T - 1, y0 + T - 1, fill=fill, outline='#1e3023')

                    if sel and not sel['acted'] and self.phase == 'player':
                        dist = abs(sel['x'] - x) + abs(sel['y'] - y)
                        if 0 < dist <= sel['mov'] and ch != '#' and self._unit_at(x, y)[0] is None:
                            self.cv.create_rectangle(x0 + 3, y0 + 3, x0 + T - 3, y0 + T - 3, outline=CYAN, width=2)
                        elif 0 < dist <= sel['rng'] and self._unit_at(x, y)[0] == 'foe':
                            self.cv.create_rectangle(x0 + 3, y0 + 3, x0 + T - 3, y0 + T - 3, outline=RED, width=3)

                    if ch == 'T':
                        self.cv.create_text(x0 + 10, y0 + 10, text='🌲', font=(FONT, 9))
                    elif ch == 'F':
                        self.cv.create_text(x0 + 10, y0 + 10, text='🏰', font=(FONT, 9))
                    elif ch == 'G':
                        self.cv.create_text(x0 + 12, y0 + 12, text='🔥', font=(FONT, 11))
                    elif ch == 'L':
                        self.cv.create_text(x0 + 12, y0 + 12, text='🌋', font=(FONT, 10))

            for i, u in enumerate(self.allies):
                if u['hp'] <= 0:
                    continue
                cx, cy = u['x'] * T + T // 2, u['y'] * T + T // 2
                if sel is u:
                    self.cv.create_oval(u['x'] * T + 4, u['y'] * T + 4, (u['x'] + 1) * T - 4, (u['y'] + 1) * T - 4, outline=GOLD, width=2)
                rdata.draw_sprite(self.cv, u['sprite'], cx, cy, scale=3)
                self.cv.create_text(u['x'] * T + T - 9, u['y'] * T + 10, text=WEP_ICON[u['wep']], fill=ACC if not u['acted'] else '#666', font=(FONT, 9))
                self._draw_mini_hp(cx, u['y'] * T + T - 6, u['hp'], u['max_hp'], ACC)

            for e in self.foes:
                if e['hp'] <= 0:
                    continue
                cx, cy = e['x'] * T + T // 2, e['y'] * T + T // 2
                rdata.draw_sprite(self.cv, e['sprite'], cx, cy, scale=3, flip=True)
                self.cv.create_text(e['x'] * T + T - 9, e['y'] * T + 10, text=WEP_ICON[e['wep']], fill=RED, font=(FONT, 9))
                self._draw_mini_hp(cx, e['y'] * T + T - 6, e['hp'], e['max_hp'], RED)

            # Bottom Tactical Controls
            for ch in list(self.panel_fr.winfo_children()):
                ch.destroy()
            tk.Label(self.panel_fr, text=self.log, bg=BG2, fg=FG, font=(FONT, 9, 'bold'), wraplength=600, justify='left').pack(anchor='w', pady=(0, 6))
            if sel:
                adj = sum(1 for a in self.allies if a is not sel and a['hp'] > 0 and abs(a['x'] - sel['x']) + abs(a['y'] - sel['y']) <= 1)
                combo_s = ' · ⚡ Combo Chrono LISTO' if adj > 0 else ''
                st_str = f"Seleccionado: {sel['name']} ({WEP_ICON[sel['wep']]} {sel['wep'].upper()}) · HP {sel['hp']}/{sel['max_hp']} · ATQ {sel['atk']} · DEF {sel['def']} · Mov {sel['mov']} Rng {sel['rng']}{combo_s}"
                tk.Label(self.panel_fr, text=st_str, bg=BG2, fg=GOLD, font=(FONT, 8, 'bold')).pack(anchor='w', pady=(0, 6))

            row = tk.Frame(self.panel_fr, bg=BG2)
            row.pack(fill='x')
            self._button(row, f"🧪 Usar Estus ({self.tac['estus']})", self._use_estus, '#ff8c38')
            self._button(row, '⏳ Fin de Turno', self._end_player_turn, ACC)
            self._button(row, '⏭ Elegir Siguiente', self._cycle_ally, CYAN)
            if self.phase == 'done' and self.stage_idx + 1 < len(TAC_STAGES):
                self._button(row, '▶ Siguiente Era', lambda: self._start_stage(self.stage_idx + 1), GOLD)
            self._button(row, '💾 Guardar y salir', self.close, '#9aa8b4', side='right')
            tk.Label(self.panel_fr, text='Haz clic en tu dino, luego en casilla azul (mover) o enemigo en rojo (atacar). Triángulo: ⚔ > 🪓 > 🔱 > ⚔',
                     bg=BG2, fg=DIM, font=(FONT, 8, 'italic')).pack(anchor='w', pady=(6, 0))

        def _draw_mini_hp(self, cx, y, hp, mhp, col):
            frac = max(0.0, min(1.0, hp / max(1, mhp)))
            self.cv.create_rectangle(cx - 16, y - 3, cx + 16, y + 3, fill='#111', outline='#333')
            self.cv.create_rectangle(cx - 16, y - 3, cx - 16 + int(32 * frac), y + 3, fill=col, width=0)

        def _cycle_ally(self):
            for off in range(1, len(self.allies) + 1):
                i = ((self.selected_idx or 0) + off) % len(self.allies)
                if self.allies[i]['hp'] > 0 and not self.allies[i]['acted']:
                    self.selected_idx = i
                    self._render_all()
                    return
            self._render_all()

        def _on_click(self, ev):
            x, y = ev.x // self.TILE, ev.y // self.TILE
            if 0 <= x < self.COLS and 0 <= y < self.ROWS:
                self._click_tile(x, y)

        def _click_tile(self, x, y):
            if self.phase != 'player':
                return
            kind, unit = self._unit_at(x, y)
            if kind == 'ally':
                self.selected_idx = self.allies.index(unit)
                self.log = f"Has seleccionado a {unit['name']}."
                self._render_all()
                return

            if self.selected_idx is None:
                return
            sel = self.allies[self.selected_idx]
            if sel['hp'] <= 0 or sel['acted']:
                self.log = f"⏳ {sel['name']} ya actuó este turno. Elige otro aliado o pulsa Fin de Turno."
                self._render_all()
                return

            dist = abs(sel['x'] - x) + abs(sel['y'] - y)
            if kind == 'foe' and dist <= sel['rng']:
                self._attack(sel, unit)
                return
            if kind is None and 0 < dist <= sel['mov'] and self._tile(x, y) != '#':
                self._move_unit(sel, x, y)
                return
            self.log = 'Casilla fuera de alcance. Recuadros cian = mover, recuadros rojos = atacar.'
            self._render_all()

        def _move_unit(self, unit, x, y):
            unit['x'], unit['y'] = x, y
            ch = self._tile(x, y)
            extra = ''
            if ch == 'G':
                unit['hp'] = min(unit['max_hp'], unit['hp'] + 14)
                self.tac['estus'] = min(5, self.tac['estus'] + 1)
                extra = ' 🔥 Fogata encendida: +14 HP y +1 Frasco Estus.'
                self.app.snd.play('reto')
            elif ch == 'L':
                unit['hp'] = max(1, unit['hp'] - 5)
                extra = ' 🌋 ¡Cuidado! La lava quema -5 HP.'
            # Auto-attack if foe now in range? Keep flexible: let user attack or keep moving! Wait: classic tactics moves & lets user attack or wait
            # Let's check if any enemy is adjacent/in range; if not, mark acted. If in range, keep acted=False for 1 action!
            in_range = any(e['hp'] > 0 and abs(e['x'] - x) + abs(e['y'] - y) <= unit['rng'] for e in self.foes)
            if not in_range:
                unit['acted'] = True
            self.log = f"{unit['name']} avanzó a ({x},{y}).{extra}" + (' ¡Enemigo a tiro!' if in_range else '')
            self.app.snd.play('salto')
            self._render_all()

        def _attack(self, atk_u, def_u):
            mult = weapon_mult(atk_u['wep'], def_u['wep'])
            ch = self._tile(def_u['x'], def_u['y'])
            t_def = 3 if ch == 'T' else (4 if ch == 'F' else 0)
            adj_ally = any(a is not atk_u and a['hp'] > 0 and abs(a['x'] - atk_u['x']) + abs(a['y'] - atk_u['y']) <= 1 for a in self.allies)
            combo = 1.35 if adj_ally else 1.0
            dmg = max(5, int((atk_u['atk'] * mult * combo) - (def_u['def'] + t_def) * 0.55 + random.randint(0, 3)))
            def_u['hp'] = max(0, def_u['hp'] - dmg)
            atk_u['acted'] = True
            self.app.snd.play('mordisco')

            tri_s = ' ¡VENTAJA DE ARMA!' if mult > 1.1 else (' (Desventaja)' if mult < 0.9 else '')
            cmb_s = ' ⚡¡COMBO CHRONO!' if adj_ally else ''
            self.log = f"⚔ {atk_u['name']} ataca a {def_u['name']} (−{dmg} HP){tri_s}{cmb_s}."

            if def_u['hp'] > 0 and abs(atk_u['x'] - def_u['x']) + abs(atk_u['y'] - def_u['y']) <= def_u['rng']:
                rmult = weapon_mult(def_u['wep'], atk_u['wep'])
                c_ch = self._tile(atk_u['x'], atk_u['y'])
                a_def = 3 if c_ch == 'T' else (4 if c_ch == 'F' else 0)
                rdmg = max(2, int((def_u['atk'] * rmult * 0.75) - (atk_u['def'] + a_def) * 0.5))
                atk_u['hp'] = max(0, atk_u['hp'] - rdmg)
                self.log += f" Contraataque (−{rdmg} HP)."

            if all(e['hp'] <= 0 for e in self.foes):
                self._win_stage()
                return
            if all(u['hp'] <= 0 for u in self.allies):
                self.log = '💀 «HAS MUERTO... pero la Fogata Jurásica te devuelve al inicio de la Era.»'
                self._start_stage(self.stage_idx)
                return
            self._render_all()

        def _use_estus(self):
            if self.phase != 'player' or self.tac['estus'] <= 0 or self.selected_idx is None:
                return
            u = self.allies[self.selected_idx]
            if u['hp'] <= 0 or u['acted']:
                return
            self.tac['estus'] -= 1
            u['hp'] = min(u['max_hp'], u['hp'] + 24)
            u['acted'] = True
            self.app.snd.play('comer')
            self.log = f"🧪 {u['name']} bebe Frasco Jurásico y recupera +24 HP."
            self._render_all()

        def _end_player_turn(self):
            if self.phase != 'player':
                return
            self.phase = 'enemy'
            logs = []
            for e in self.foes:
                if e['hp'] <= 0:
                    continue
                targets = [u for u in self.allies if u['hp'] > 0]
                if not targets:
                    break
                tgt = min(targets, key=lambda u: abs(u['x'] - e['x']) + abs(u['y'] - e['y']))
                dist = abs(tgt['x'] - e['x']) + abs(tgt['y'] - e['y'])
                # Move closer if not in range
                if dist > e['rng']:
                    for step in range(e['mov']):
                        best = (e['x'], e['y'])
                        best_d = abs(tgt['x'] - e['x']) + abs(tgt['y'] - e['y'])
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nx, ny = e['x'] + dx, e['y'] + dy
                            if 0 <= nx < self.COLS and 0 <= ny < self.ROWS and self._tile(nx, ny) != '#' and self._unit_at(nx, ny)[0] is None:
                                nd = abs(tgt['x'] - nx) + abs(tgt['y'] - ny)
                                if nd < best_d and nd >= 1:
                                    best_d = nd
                                    best = (nx, ny)
                        e['x'], e['y'] = best
                if abs(tgt['x'] - e['x']) + abs(tgt['y'] - e['y']) <= e['rng']:
                    mult = weapon_mult(e['wep'], tgt['wep'])
                    c_ch = self._tile(tgt['x'], tgt['y'])
                    t_def = 3 if c_ch == 'T' else (4 if c_ch == 'F' else 0)
                    dmg = max(3, int((e['atk'] * mult) - (tgt['def'] + t_def) * 0.55))
                    tgt['hp'] = max(0, tgt['hp'] - dmg)
                    logs.append(f"{e['name']} golpeó a {tgt['name']} (−{dmg})")

            if all(u['hp'] <= 0 for u in self.allies):
                self.log = '💀 «HAS MUERTO...» La fogata temporal restaura la batalla.'
                self._start_stage(self.stage_idx)
                return

            self.turn += 1
            for u in self.allies:
                u['acted'] = False
                if u['hp'] > 0 and self._tile(u['x'], u['y']) == 'F':
                    u['hp'] = min(u['max_hp'], u['hp'] + 6)
            self.phase = 'player'
            self.log = ' · '.join(logs) if logs else f'Turno {self.turn}: ¡Tu fase de escuadrón!'
            self._render_all()

        def _win_stage(self):
            self.phase = 'done'
            coins, xp = TAC_STAGES[self.stage_idx]['reward']
            self.tac['wins'] += 1
            self.tac['coins_earned'] += coins
            self.tac['xp_earned'] += xp
            self.app.add_coins(coins, sound=True)
            self.app.add_xp(xp)
            for u in self.tac['roster']:
                u['lv'] += 1
                u['max_hp'] += 6
                u['atk'] += 2
                u['def'] += 1
            if self.stage_idx + 1 < len(TAC_STAGES):
                self.tac['stage'] = self.stage_idx + 1
                self.log = f"🏆 ¡Era conquistada! +{coins} 🪙 y +{xp} XP · Tu escuadrón sube de nivel. Pulsa '▶ Siguiente Era'."
            else:
                self.log = f"👑 ¡HAS DERROTADO AL SEÑOR DE LA CENIZA CÓSMICA! Todas las eras salvadas (+{coins} 🪙, +{xp} XP)."
            self.app.snd.play('reto')
            self._render_all()

        def _closing(self):
            self._end('rpg_tactics', self.tac.get('coins_earned', 0), self.tac.get('wins', 0))

    return TamagtrexTacticsRPG
