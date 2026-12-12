"""Zelda-style 2D Top-Down Action RPG ('La Leyenda de Sauria: Ocarina del Meteorito') for TamaGT-Rex V2.1.0."""

import random
import tkinter as tk

import tamagtrex_rpg_data as rdata

ZELDA_ZONES = {
    'pradera': {
        'name': 'Pradera Kokiri-Rex',
        'bg': '#0b190d',
        'floor': '#16331a',
        'wall': '#235929',
        'grid': [
            '################',
            '#N....JJ...H..C#',
            '#.....JJ.......#',
            '#..~~.....XX...#',
            '#..~~.....X.C..#',
            '#.........XX...Q',
            '#....J.........#',
            '#.........J....#',
            '#..N......JJ...#',
            '#..............#',
            '################',
        ],
        'enemies': [('dron', 8, 6, 3), ('humano', 12, 7, 4)],
        'portals': {'Q': ('templo', 1, 5)},
        'npcs': {
            (1, 1): ('Sabio de la Cueva', [
                '«¡Es peligroso ir solo con bracitos cortos! Toma la Espada Maestra Fósil.»',
                '«Rompe jarrones con Espacio (⚔), vuela muros X con Bombas (💣) y entra al Templo del Ámbar.»',
            ]),
            (3, 8): ('Navi-Raptor', [
                '«¡EY! ¡ESCUCHA! Si encuentras una reliquia en los arcones 🎁 ganarás nuevos objetos.»',
                '«Consejo: pulsa O para tocar la Ocarina Jurásica en cualquier momento si la desbloqueas.»',
            ]),
        },
        'chests': {
            (14, 1): ('item', 4, '¡Arcón de Pólvora Fósil! +4 Bombas y desbloqueas Bomba (B).'),
            (12, 4): ('heart', 2, '¡Contenedor de Corazón! +1 Corazón máximo y curación completa.'),
        },
    },
    'templo': {
        'name': 'Templo del Ámbar',
        'bg': '#151208',
        'floor': '#292211',
        'wall': '#4a3d1d',
        'grid': [
            '################',
            '#H...XX...C....#',
            '#....##........#',
            '#....##..JJ..L.#',
            '#............#.#',
            'P............#CQ',
            '#..~~~~..XX..#.#',
            '#..~~~~..##..#.#',
            '#.....N..##....#',
            '#..............#',
            '################',
        ],
        'enemies': [('dron', 6, 4, 4), ('dron', 9, 2, 4), ('mecha', 10, 8, 6)],
        'portals': {'P': ('pradera', 14, 5), 'Q': ('volcan', 1, 5)},
        'npcs': {
            (6, 8): ('Espectro de Link-Rex', [
                '«Los humanos de TERRA-X han sellado el paso con cerraduras láser (🔒).»',
                '«Busca la Llave Dorada detrás del muro agrietado (X) al norte para abrir la puerta L.»',
            ]),
        },
        'chests': {
            (10, 1): ('key', 1, '¡Llave Maestra del Templo! Ahora puedes abrir la puerta L al este.'),
            (14, 5): ('bow', 10, '¡Arco de Sílex desbloqueado (+10 Flechas)! Dispara a distancia con F.'),
        },
    },
    'volcan': {
        'name': 'Montaña de Fuego y Fuji',
        'bg': '#1c0b09',
        'floor': '#331613',
        'wall': '#5e231c',
        'grid': [
            '################',
            '#C..~~~~...H...#',
            '#...~~~~.......#',
            '#.........XX...#',
            '#...JJ....XC...#',
            'P.........XX...Q',
            '#....N.........#',
            '#.......JJ.....#',
            '#...~~~~.......#',
            '#...~~~~.......#',
            '################',
        ],
        'enemies': [('mecha', 7, 3, 6), ('humano', 11, 7, 5), ('mecha', 13, 2, 7)],
        'portals': {'P': ('templo', 14, 5), 'Q': ('castillo', 1, 5)},
        'npcs': {
            (5, 6): ('Goron-Triceratops', [
                '«¡Hermano escamado! La Ocarina Jurásica está tras las rocas explosivas (X) del este.»',
                '«Con ella podrás tocar la Melodía Curativa y plantar cara a Ganon-Bot en su fortaleza.»',
            ]),
        },
        'chests': {
            (1, 1): ('heart', 2, '¡Contenedor de Corazón Volcánico! Tus corazones máximos aumentan.'),
            (11, 4): ('ocarina', 1, '¡OCARINA JURÁSICA obtenida! Pulsa O / 🎶 para curarte en batalla.'),
        },
    },
    'castillo': {
        'name': 'Castillo de Ganon-Bot',
        'bg': '#0c0814',
        'floor': '#1c142b',
        'wall': '#372654',
        'grid': [
            '################',
            '#H..JJ.....JJ.C#',
            '#..............#',
            '#..##......##..#',
            '#..##......##..#',
            'P..........B...#',
            '#..##......##..#',
            '#..##......##..#',
            '#....N.........#',
            '#..............#',
            '################',
        ],
        'enemies': [('mecha', 6, 2, 7), ('dron', 6, 8, 5)],
        'portals': {'P': ('volcan', 14, 5)},
        'npcs': {
            (5, 8): ('Princesa Rexa (Holograma)', [
                '«¡Ganon-Bot planea subastar Sauria en Internet! Derrótalo con Espada, Arco y Ocarina.»',
            ]),
        },
        'chests': {
            (14, 1): ('heart', 2, '¡Corazón Real de Sauria! Fuerza y vida al máximo para el combate final.'),
        },
    },
}


def ensure_zelda_state(app):
    """Ensure persistent Zelda action-RPG dictionary inside `app.state`."""
    st = app.state
    z = st.get('rpg_zelda')
    if not isinstance(z, dict) or 'zone' not in z:
        z = {
            'zone': 'pradera',
            'px': 2,
            'py': 5,
            'dir': 'r',
            'hearts': 6,
            'max_hearts': 6,
            'bombs': 2,
            'arrows': 5,
            'keys': 0,
            'has_bow': False,
            'has_ocarina': False,
            'chests': [],
            'broken_walls': [],
            'unlocked_doors': [],
            'jars_broken': [],
            'ganon_hp': 24,
            'ganon_defeated': False,
            'coins_earned': 0,
            'xp_earned': 0,
        }
        st['rpg_zelda'] = z
    if z.get('zone') not in ZELDA_ZONES:
        z['zone'] = 'pradera'
        z['px'], z['py'] = 2, 5
    return z


def build_zelda_class(juegos):
    """Return `TamagtrexZeldaRPG` inheriting from `juegos._Ventana`."""
    BG = '#090d0a'
    BG2 = '#111a13'
    FG = '#e4f7e7'
    DIM = '#7aa884'
    ACC = '#4cff7a'
    GOLD = '#ffd24c'
    RED = '#ff4d4d'
    FONT = juegos.FONT
    Base = juegos._Ventana

    class TamagtrexZeldaRPG(Base):
        TILE = 38
        COLS = 16
        ROWS = 11

        def __init__(self, app, on_end):
            super().__init__(app, 'La Leyenda de Sauria: Ocarina del Meteorito', 700, 650, on_end)
            self.zstate = ensure_zelda_state(app)
            self.dialog = None
            self.slash_fx = None
            self.arrow_fx = None
            self.bomb_fx = None
            self.ocarina_cd = 0
            self.enemies = []
            self._tick_job = None

            hdr = tk.Frame(self.win, bg=BG2, padx=10, pady=6)
            hdr.pack(fill='x')
            self.lbl_left = tk.Label(hdr, text='', bg=BG2, fg=ACC, font=(FONT, 10, 'bold'))
            self.lbl_left.pack(side='left')
            self.lbl_right = tk.Label(hdr, text='', bg=BG2, fg=RED, font=(FONT, 10, 'bold'))
            self.lbl_right.pack(side='right')

            self.cv = tk.Canvas(self.win, width=self.COLS * self.TILE, height=self.ROWS * self.TILE,
                                bg=BG, highlightthickness=2, highlightbackground='#1d3322')
            self.cv.pack(pady=(6, 4))

            self.ctrl_fr = tk.Frame(self.win, bg=BG2, padx=10, pady=8, width=650, height=170)
            self.ctrl_fr.pack(fill='both', expand=True, padx=14, pady=(2, 8))
            self.ctrl_fr.pack_propagate(False)

            self.win.bind('<KeyPress>', self._on_key)
            self.win.focus_force()

            self._load_zone_enemies()
            self.status_msg = 'Explora la Pradera, rompe jarrones 🏺 y habla con el Sabio (N).'
            self._show_dialog([
                '🗡🌌 LA LEYENDA DE SAURIA: OCARINA DEL METEORITO',
                'Ganon-Bot de TERRA-X quiere subastar tu planeta. ¡Consigue la Llave, el Arco y la Ocarina Jurásica para detenerlo!',
            ])
            self._schedule_tick()

        def _schedule_tick(self):
            try:
                if not self.ended:
                    self._tick_job = self.win.after(750, self._tick_enemies)
            except Exception:
                pass

        def _load_zone_enemies(self):
            z = ZELDA_ZONES[self.zstate['zone']]
            self.enemies = []
            for idx, (sp, ex, ey, hp) in enumerate(z.get('enemies', [])):
                self.enemies.append({'id': idx, 'sprite': sp, 'x': ex, 'y': ey, 'hp': hp, 'max_hp': hp, 'boss': False})
            if self.zstate['zone'] == 'castillo' and not self.zstate.get('ganon_defeated'):
                self.enemies.append({'id': 99, 'sprite': 'ganonbot', 'x': 11, 'y': 5, 'hp': int(self.zstate.get('ganon_hp', 24) or 24), 'max_hp': 24, 'boss': True})

        def _tile_at(self, x, y):
            z = ZELDA_ZONES[self.zstate['zone']]
            if y < 0 or y >= self.ROWS or x < 0 or x >= self.COLS:
                return '#'
            ch = z['grid'][y][x]
            key = f"{self.zstate['zone']}:{x},{y}"
            if ch == 'X' and key in self.zstate['broken_walls']:
                return '.'
            if ch == 'L' and key in self.zstate['unlocked_doors']:
                return '.'
            if ch == 'J' and key in self.zstate['jars_broken']:
                return '.'
            if ch == 'B':
                return '.'
            return ch

        def _render_all(self):
            zs = self.zstate
            z = ZELDA_ZONES[zs['zone']]
            full_h = zs['hearts'] // 2
            half_h = zs['hearts'] % 2
            empty_h = max(0, (zs['max_hearts'] - zs['hearts']) // 2)
            hearts_s = '♥' * full_h + ('❥' if half_h else '') + '♡' * empty_h
            self.lbl_left.config(text=f"🗺 {z['name']} · 💣 {zs['bombs']} · 🏹 {zs['arrows']} · 🔑 {zs['keys']} · 🪙 {self.app.state.get('monedas', 0)}")
            self.lbl_right.config(text=f"{hearts_s}")

            self.cv.delete('all')
            T = self.TILE
            self.cv.config(bg=z['bg'])
            for y in range(self.ROWS):
                for x in range(self.COLS):
                    ch = self._tile_at(x, y)
                    x0, y0 = x * T, y * T
                    fill = z['floor']
                    if ch == '#':
                        fill = z['wall']
                    elif ch == 'X':
                        fill = '#594232'
                    elif ch == '~':
                        fill = '#2d4a77' if zs['zone'] != 'volcan' else '#b8321b'
                    elif ch == 'L':
                        fill = '#7c2d12'
                    self.cv.create_rectangle(x0 + 1, y0 + 1, x0 + T - 1, y0 + T - 1, fill=fill, outline='')
                    if ch == 'X':
                        self.cv.create_line(x0 + 6, y0 + 6, x0 + T - 6, y0 + T - 6, fill='#2b1c12', width=2)
                        self.cv.create_line(x0 + T - 6, y0 + 8, x0 + 10, y0 + T - 6, fill='#2b1c12', width=2)
                    elif ch == 'J':
                        rdata.draw_sprite(self.cv, 'jarron', x0 + T // 2, y0 + T // 2, scale=2)
                    elif ch == 'H':
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🧚', font=(FONT, 15))
                    elif ch == 'C':
                        opened = f"{zs['zone']}:{x},{y}" in zs['chests']
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='📭' if opened else '🎁', font=(FONT, 15))
                    elif ch == 'L':
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🔒', font=(FONT, 15))
                    elif ch == 'N':
                        rdata.draw_sprite(self.cv, 'trice', x0 + T // 2, y0 + T // 2, scale=2)
                    elif ch in ('P', 'Q'):
                        self.cv.create_oval(x0 + 5, y0 + 5, x0 + T - 5, y0 + T - 5, outline=GOLD, width=2)
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🌀', font=(FONT, 13))

            for e in self.enemies:
                if e['hp'] > 0:
                    cx, cy = e['x'] * T + T // 2, e['y'] * T + T // 2
                    rdata.draw_sprite(self.cv, e['sprite'], cx, cy, scale=3 if e['boss'] else 2, flip=True)
                    bw = 34 if e['boss'] else 24
                    frac = max(0.0, min(1.0, e['hp'] / max(1, e['max_hp'])))
                    self.cv.create_rectangle(cx - bw // 2, cy - 18, cx + bw // 2, cy - 14, fill='#1f1f1f', outline=RED)
                    self.cv.create_rectangle(cx - bw // 2, cy - 18, cx - bw // 2 + int(bw * frac), cy - 14, fill=RED, width=0)

            px, py = zs['px'], zs['py']
            rdata.draw_sprite(self.cv, 'trex', px * T + T // 2, py * T + T // 2, scale=3, flip=(zs['dir'] == 'l'))
            # Tiny green Kokiri cap triangle on our T-Rex hero!
            hx, hy = px * T + T // 2, py * T + 5
            self.cv.create_polygon(hx - 7, hy + 5, hx + 7, hy + 5, hx - 2, hy - 5, fill='#4cff7a', outline='#0f1410')

            if self.slash_fx:
                sx, sy = self.slash_fx
                self.cv.create_oval(sx * T + 4, sy * T + 4, sx * T + T - 4, sy * T + T - 4, outline='#a7f3d0', width=3)
            if self.arrow_fx:
                ax0, ay0, ax1, ay1 = self.arrow_fx
                self.cv.create_line(ax0 * T + T // 2, ay0 * T + T // 2, ax1 * T + T // 2, ay1 * T + T // 2, fill=GOLD, width=3)
            if self.bomb_fx:
                bx, by = self.bomb_fx
                self.cv.create_oval(bx * T - 14, by * T - 14, bx * T + T + 14, by * T + T + 14, outline='#ff8c38', width=3)

            for ch in list(self.ctrl_fr.winfo_children()):
                ch.destroy()
            if self.dialog:
                tk.Label(self.ctrl_fr, text=self.dialog[0], bg=BG2, fg=FG, font=(FONT, 10, 'bold'),
                         wraplength=620, justify='left').pack(anchor='w', pady=(4, 12))
                self._button(self.ctrl_fr, 'Continuar (Espacio/Enter)', self._adv_dialog, ACC)
                return

            tk.Label(self.ctrl_fr, text=self.status_msg, bg=BG2, fg=GOLD, font=(FONT, 9, 'bold'), wraplength=620, justify='left').pack(anchor='w', pady=(0, 6))
            row = tk.Frame(self.ctrl_fr, bg=BG2)
            row.pack(fill='both', expand=True)

            dpad = tk.Frame(row, bg=BG2)
            dpad.pack(side='left', padx=(0, 14))
            for txt, dx, dy, r, c in (('⬆', 0, -1, 0, 1), ('⬅', -1, 0, 1, 0), ('⬇', 0, 1, 1, 1), ('➡', 1, 0, 1, 2)):
                tk.Button(dpad, text=txt, width=3, bg='#1d3322', fg=FG, relief='flat', font=(FONT, 9, 'bold'),
                          command=lambda mx=dx, my=dy: self._move(mx, my)).grid(row=r, column=c, padx=2, pady=2)

            acts = tk.Frame(row, bg=BG2)
            acts.pack(side='left', fill='x', expand=True)
            self._button(acts, '⚔ Espada (Espacio)', self._sword_attack, ACC)
            if zs['has_bow'] or zs['arrows'] > 0:
                self._button(acts, f"🏹 Arco ({zs['arrows']})", self._shoot_arrow, GOLD)
            self._button(acts, f"💣 Bomba ({zs['bombs']})", self._place_bomb, '#ff8c38')
            if zs['has_ocarina']:
                self._button(acts, '🎶 Ocarina', self._play_ocarina, '#38bdf8')
            self._button(acts, '💾 Guardar y salir', self.close, '#9aa8b4', side='right')

        def _show_dialog(self, lines):
            self.dialog = list(lines)
            self._render_all()

        def _adv_dialog(self):
            if self.dialog:
                self.dialog.pop(0)
                if not self.dialog:
                    self.dialog = None
            self._render_all()

        def _facing_delta(self):
            return {'r': (1, 0), 'l': (-1, 0), 'u': (0, -1), 'd': (0, 1)}[self.zstate['dir']]

        def _on_key(self, ev):
            k = (ev.keysym or '').lower()
            if self.dialog:
                if k in ('return', 'space', 'e'):
                    self._adv_dialog()
                return
            if k in ('w', 'up'):
                self._move(0, -1)
            elif k in ('s', 'down'):
                self._move(0, 1)
            elif k in ('a', 'left'):
                self._move(-1, 0)
            elif k in ('d', 'right'):
                self._move(1, 0)
            elif k in ('space', 'e', 'return'):
                self._sword_attack()
            elif k == 'f':
                self._shoot_arrow()
            elif k == 'b':
                self._place_bomb()
            elif k == 'o':
                self._play_ocarina()

        def _move(self, dx, dy):
            if self.dialog:
                return
            zs = self.zstate
            zs['dir'] = 'r' if dx > 0 else ('l' if dx < 0 else ('d' if dy > 0 else 'u'))
            nx, ny = zs['px'] + dx, zs['py'] + dy
            ch = self._tile_at(nx, ny)
            z = ZELDA_ZONES[zs['zone']]
            if ch == 'N':
                npc = z.get('npcs', {}).get((nx, ny))
                if npc:
                    self._show_dialog([f'💬 {npc[0]}'] + list(npc[1]))
                return
            if ch == 'C':
                self._open_chest(nx, ny)
                return
            if ch == 'L':
                key = f"{zs['zone']}:{nx},{ny}"
                if zs['keys'] > 0:
                    zs['keys'] -= 1
                    zs['unlocked_doors'].append(key)
                    self.status_msg = '🔓 ¡Puerta del Templo desbloqueada con la Llave Maestra!'
                    self.app.snd.play('reto')
                else:
                    self.status_msg = '🔒 Cerradura cerrada. Encuentra primero la Llave Dorada (🎁) al norte.'
                    self._render_all()
                    return
            if ch == 'H':
                zs['hearts'] = zs['max_hearts']
                self.status_msg = '🧚 ¡Fuente del Hada Jurásica! Todos tus corazones han sido restaurados.'
                self.app.snd.play('reto')
                self._render_all()
                return
            if ch in ('#', 'X', '~', 'J'):
                self._render_all()
                return
            if any(e['hp'] > 0 and e['x'] == nx and e['y'] == ny for e in self.enemies):
                self.status_msg = '💥 ¡Chocaste con un enemigo! Usa Espada (Espacio) o Arco (F).'
                self._hurt_player(1)
                return
            zs['px'], zs['py'] = nx, ny
            if ch in ('P', 'Q'):
                target, sx, sy = z['portals'][ch]
                zs['zone'] = target
                zs['px'], zs['py'] = sx, sy
                self._load_zone_enemies()
                self.status_msg = f"🌀 Has entrado en {ZELDA_ZONES[target]['name']}."
            self._render_all()

        def _open_chest(self, cx, cy):
            zs = self.zstate
            key = f"{zs['zone']}:{cx},{cy}"
            if key in zs['chests']:
                self.status_msg = '📭 Ese tesoro ya fue recogido.'
                self._render_all()
                return
            info = ZELDA_ZONES[zs['zone']].get('chests', {}).get((cx, cy))
            if not info:
                return
            zs['chests'].append(key)
            kind, val, msg = info
            if kind == 'item':
                zs['bombs'] += val
            elif kind == 'heart':
                zs['max_hearts'] += val
                zs['hearts'] = zs['max_hearts']
            elif kind == 'key':
                zs['keys'] += val
            elif kind == 'bow':
                zs['has_bow'] = True
                zs['arrows'] += val
            elif kind == 'ocarina':
                zs['has_ocarina'] = True
            self.app.snd.play('reto')
            self._show_dialog([f'🎁 {msg}'])

        def _sword_attack(self):
            if self.dialog:
                return
            dx, dy = self._facing_delta()
            tx, ty = self.zstate['px'] + dx, self.zstate['py'] + dy
            self.slash_fx = (tx, ty)
            self.app.snd.play('mordisco')
            hit_any = False
            if self._tile_at(tx, ty) == 'J':
                self.zstate['jars_broken'].append(f"{self.zstate['zone']}:{tx},{ty}")
                gain = random.randint(6, 15)
                self.zstate['coins_earned'] += gain
                self.app.add_coins(gain, sound=True)
                if random.random() < 0.45 and self.zstate['hearts'] < self.zstate['max_hearts']:
                    self.zstate['hearts'] = min(self.zstate['max_hearts'], self.zstate['hearts'] + 1)
                    self.status_msg = f'🏺 ¡Jarrón roto! +{gain} monedas y +1/2 corazón.'
                else:
                    self.status_msg = f'🏺 ¡Jarrón roto! +{gain} monedas encontradas.'
                hit_any = True
            for e in self.enemies:
                if e['hp'] > 0 and abs(e['x'] - tx) + abs(e['y'] - ty) <= 1:
                    self._damage_enemy(e, 2)
                    hit_any = True
            if not hit_any:
                self.status_msg = '⚔ ¡Tajo de Espada Fósil!'
            self._render_all()
            try:
                self.win.after(180, self._clear_fx)
            except Exception:
                self.slash_fx = None

        def _shoot_arrow(self):
            zs = self.zstate
            if self.dialog or zs['arrows'] <= 0:
                self.status_msg = '🏹 ¡Sin flechas de sílex!' if zs['arrows'] <= 0 else self.status_msg
                self._render_all()
                return
            zs['arrows'] -= 1
            dx, dy = self._facing_delta()
            cx, cy = zs['px'], zs['py']
            end_x, end_y = cx, cy
            for _ in range(8):
                nx, ny = end_x + dx, end_y + dy
                if self._tile_at(nx, ny) in ('#', 'X', 'L'):
                    break
                end_x, end_y = nx, ny
                hit = next((e for e in self.enemies if e['hp'] > 0 and e['x'] == end_x and e['y'] == end_y), None)
                if hit:
                    self._damage_enemy(hit, 3)
                    break
            self.arrow_fx = (cx, cy, end_x, end_y)
            self.app.snd.play('pop')
            self._render_all()
            try:
                self.win.after(200, self._clear_fx)
            except Exception:
                self.arrow_fx = None

        def _place_bomb(self):
            zs = self.zstate
            if self.dialog or zs['bombs'] <= 0:
                self.status_msg = '💣 ¡No te quedan bombas!'
                self._render_all()
                return
            zs['bombs'] -= 1
            dx, dy = self._facing_delta()
            bx = max(1, min(self.COLS - 2, zs['px'] + dx))
            by = max(1, min(self.ROWS - 2, zs['py'] + dy))
            self.bomb_fx = (bx, by)
            broken = 0
            for ox in (-1, 0, 1):
                for oy in (-1, 0, 1):
                    wx, wy = bx + ox, by + oy
                    if self._tile_at(wx, wy) == 'X':
                        zs['broken_walls'].append(f"{zs['zone']}:{wx},{wy}")
                        broken += 1
            for e in self.enemies:
                if e['hp'] > 0 and max(abs(e['x'] - bx), abs(e['y'] - by)) <= 1:
                    self._damage_enemy(e, 5)
            self.app.snd.play('susto')
            self.status_msg = f'💥 ¡BUM! {broken} muro(s) agrietado(s) destruidos.' if broken else '💥 ¡Explosión de Bomba Jurásica!'
            self._render_all()
            try:
                self.win.after(260, self._clear_fx)
            except Exception:
                self.bomb_fx = None

        def _play_ocarina(self):
            if not self.zstate.get('has_ocarina'):
                return
            for i in range(1, 5):
                self.app.snd.play(f'nota{i}')
            self.zstate['hearts'] = min(self.zstate['max_hearts'], self.zstate['hearts'] + 4)
            self.status_msg = '🎶 ¡Tocas la Melodía del Meteorito! Recuperas +2 corazones completos.'
            self._render_all()

        def _clear_fx(self):
            self.slash_fx = None
            self.arrow_fx = None
            self.bomb_fx = None
            if not self.ended:
                self._render_all()

        def _damage_enemy(self, e, dmg):
            e['hp'] = max(0, e['hp'] - dmg)
            if e['boss']:
                self.zstate['ganon_hp'] = e['hp']
            if e['hp'] <= 0:
                coins = 450 if e['boss'] else 25
                xp = 320 if e['boss'] else 20
                self.zstate['coins_earned'] += coins
                self.zstate['xp_earned'] += xp
                self.app.add_coins(coins, sound=True)
                self.app.add_xp(xp)
                if e['boss']:
                    self.zstate['ganon_defeated'] = True
                    self.app.snd.play('reto')
                    self._show_dialog([
                        '🏆 ¡VICTORIA HYLIANA! Has derrotado a Ganon-Bot el Mecánico.',
                        f'La subasta de Sauria ha sido cancelada (+{coins} 🪙 y +{xp} XP). ¡Eres el Héroe del Tiempo Cretácico!',
                    ])
                else:
                    self.zstate['arrows'] += 2
                    self.status_msg = f'💥 ¡Enemigo derrotado! +{coins} 🪙, +{xp} XP y +2 flechas.'
            else:
                self.status_msg = f"⚔ Impacto (-{dmg} HP)! Al enemigo le quedan {e['hp']} HP."

        def _hurt_player(self, dmg):
            self.zstate['hearts'] -= dmg
            self.app.snd.play('nota1')
            if self.zstate['hearts'] <= 0:
                self.zstate['hearts'] = self.zstate['max_hearts']
                self.zstate['px'], self.zstate['py'] = 2, 5
                self._show_dialog(['💫 Caíste sin corazones... El Hada del Ámbar te devuelve a la entrada curado.'])
            else:
                self._render_all()

        def _tick_enemies(self):
            if self.ended:
                return
            if not self.dialog:
                for e in self.enemies:
                    if e['hp'] <= 0:
                        continue
                    if random.random() < 0.65:
                        dx, dy = random.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
                        nx, ny = e['x'] + dx, e['y'] + dy
                        if self._tile_at(nx, ny) == '.':
                            if nx == self.zstate['px'] and ny == self.zstate['py']:
                                self._hurt_player(1)
                            else:
                                e['x'], e['y'] = nx, ny
                self._render_all()
            self._schedule_tick()

        def _closing(self):
            self._end('rpg_zelda', self.zstate.get('coins_earned', 0), 1 if self.zstate.get('ganon_defeated') else 0)

    return TamagtrexZeldaRPG
