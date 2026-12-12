"""Hybrid 2D RPG engine (Pokemon recruitment + Final Fantasy story/bosses) for TamaGT-Rex V2.0.0."""

import copy
import random
import tkinter as tk

import tamagtrex_rpg_data as rdata


def _make_fighter(species_id, lv=1, custom_name=None, bonus_atk=0, bonus_def=0, bonus_hp=0):
    sp = rdata.SPECIES[species_id]
    lv = max(1, int(lv))
    scale = 1.0 + 0.14 * (lv - 1)
    mhp = int(round(sp['hp'] * scale)) + int(bonus_hp)
    mmp = int(round(sp['mp'] * (1.0 + 0.08 * (lv - 1))))
    return {
        'id': species_id,
        'name': custom_name or sp['name'],
        'elem': sp['elem'],
        'lv': lv,
        'xp': 0,
        'next_xp': 45 * lv,
        'hp': mhp,
        'max_hp': mhp,
        'mp': mmp,
        'max_mp': mmp,
        'atk': int(round(sp['atk'] * scale)) + int(bonus_atk),
        'def': int(round(sp['def'] * scale)) + int(bonus_def),
        'spd': int(round(sp['spd'] * (1.0 + 0.05 * (lv - 1)))),
        'skills': list(sp['skills']),
        'sprite': sp['sprite'],
        'catch_rate': sp['catch_rate'],
    }


def _make_enemy(enemy_id):
    e = rdata.ENEMIES[enemy_id]
    return {
        'id': enemy_id,
        'name': e['name'],
        'elem': e['elem'],
        'lv': e['lv'],
        'hp': e['hp'],
        'max_hp': e['hp'],
        'atk': e['atk'],
        'def': e['def'],
        'spd': e['spd'],
        'skills': list(e['skills']),
        'xp': e['xp'],
        'coins': e['coins'],
        'sprite': e['sprite'],
        'boss': bool(e.get('boss', False)),
        'wild': False,
        'taunt': e.get('taunt', ''),
    }


def _make_wild_enemy(species_id, lv):
    f = _make_fighter(species_id, lv=lv)
    return {
        'id': species_id,
        'name': f"{f['name']} Salvaje",
        'elem': f['elem'],
        'lv': lv,
        'hp': f['max_hp'],
        'max_hp': f['max_hp'],
        'atk': f['atk'],
        'def': f['def'],
        'spd': f['spd'],
        'skills': list(f['skills']),
        'xp': 20 + lv * 5,
        'coins': 18 + lv * 4,
        'sprite': f['sprite'],
        'boss': False,
        'wild': True,
        'catch_rate': f['catch_rate'],
        'taunt': f'¡Un {f["name"]} salvaje te bloquea el paso!',
    }


def ensure_rpg_state(app):
    """Ensure `app.state['rpg']` exists with valid party, bag, and hero stat sync."""
    st = getattr(app, 'state', None)
    if not isinstance(st, dict):
        st = {}
    rpg = st.get('rpg')
    hero_name = str(st.get('alias') or 'Tamagtrex')
    try:
        patk, pdf, pbon = app.combat_stats()
        b_atk = min(18, max(0, (int(patk) - 10) // 4))
        b_def = min(16, max(0, (int(pdf) - 8) // 4))
        b_hp = min(80, max(0, (int(pbon.get('hp_raid', 80)) - 80) // 3))
    except Exception:
        b_atk = b_def = b_hp = 0

    if not isinstance(rpg, dict) or not rpg.get('party'):
        hero = _make_fighter('trex_hero', lv=1, custom_name=hero_name, bonus_atk=b_atk, bonus_def=b_def, bonus_hp=b_hp)
        rpg = {
            'zone': 'aldea',
            'px': 3,
            'py': 2,
            'chapter': 1,
            'seen_chapters': [],
            'party': [hero],
            'reserve': [],
            'bag': {
                'pocion_hp': 4,
                'eter_pm': 2,
                'revivir_fosil': 1,
                'galleta_doma': 5,
                'ambar_vinculo': 1,
            },
            'bosses_defeated': [],
            'chests_opened': [],
            'dinodex': ['trex_hero'],
            'coins_earned': 0,
            'xp_earned': 0,
        }
        st['rpg'] = rpg
    else:
        rpg.setdefault('zone', 'aldea')
        rpg.setdefault('px', 3)
        rpg.setdefault('py', 2)
        rpg.setdefault('chapter', 1)
        rpg.setdefault('seen_chapters', [])
        rpg.setdefault('reserve', [])
        rpg.setdefault('bag', {'pocion_hp': 2, 'galleta_doma': 3})
        rpg.setdefault('bosses_defeated', [])
        rpg.setdefault('chests_opened', [])
        rpg.setdefault('dinodex', ['trex_hero'])
        rpg.setdefault('coins_earned', 0)
        rpg.setdefault('xp_earned', 0)
        if rpg['zone'] not in rdata.ZONES:
            rpg['zone'] = 'aldea'
            rpg['px'], rpg['py'] = 3, 2
        hero = rpg['party'][0]
        hero['name'] = hero_name
    return rpg


def build_rpg_class(juegos):
    """Return the `TamagtrexRPG` class inheriting from `juegos._Ventana`."""
    BG = '#090d0a'
    BG2 = '#111a13'
    FG = '#e4f7e7'
    DIM = '#7aa884'
    ACC = '#4cff7a'
    ACC2 = '#28c755'
    GOLD = '#ffd24c'
    RED = '#ff5c5c'
    FONT = juegos.FONT
    Base = juegos._Ventana

    class TamagtrexRPG(Base):
        TILE = 38
        COLS = 16
        ROWS = 11

        def __init__(self, app, on_end):
            super().__init__(app, 'Crónicas de Sauria — RPG (V2.0.0)', 700, 650, on_end)
            self.rpg = ensure_rpg_state(app)
            self.mode = 'map'  # 'map' | 'battle' | 'dialog' | 'shop' | 'party' | 'dex'
            self.battle = None
            self.dialog_queue = []
            self.dialog_cb = None
            self.steps_count = 0
            self.flash_key = None

            # Top HUD bar
            hdr = tk.Frame(self.win, bg=BG2, padx=10, pady=6)
            hdr.pack(fill='x')
            self.lbl_zone = tk.Label(hdr, text='', bg=BG2, fg=ACC, font=(FONT, 11, 'bold'))
            self.lbl_zone.pack(side='left')
            self.lbl_status = tk.Label(hdr, text='', bg=BG2, fg=GOLD, font=(FONT, 9, 'bold'))
            self.lbl_status.pack(side='right')

            # Main Canvas (608x418)
            cw = self.COLS * self.TILE
            ch = self.ROWS * self.TILE
            self.cv = tk.Canvas(self.win, width=cw, height=ch, bg=BG, highlightthickness=2, highlightbackground='#1d3322')
            self.cv.pack(pady=(6, 4))

            # Dynamic control / message panel
            self.panel_fr = tk.Frame(self.win, bg=BG2, padx=10, pady=8, width=650, height=175)
            self.panel_fr.pack(fill='both', expand=True, padx=14, pady=(2, 8))
            self.panel_fr.pack_propagate(False)

            self.win.bind('<KeyPress>', self._on_key)
            self.win.focus_force()

            chap = int(self.rpg.get('chapter', 1) or 1)
            if chap not in self.rpg['seen_chapters'] and chap in rdata.CHAPTER_INTROS:
                self.rpg['seen_chapters'].append(chap)
                ctitle, cbody = rdata.CHAPTER_INTROS[chap]
                self._show_dialog([f'📖 {ctitle}', cbody])
            else:
                self._render_all()

        # ------------------------------------------------------------------
        # Sprite & Tile Drawing Helpers
        # ------------------------------------------------------------------
        def _draw_sprite(self, sprite_id, cx, cy, scale=3, flip=False):
            rows = rdata.RPG_SPRITES.get(sprite_id, rdata.RPG_SPRITES['trex'])
            pal = rdata.RPG_PAL
            w = len(rows[0]) * scale
            h = len(rows) * scale
            x0 = cx - w // 2
            y0 = cy - h // 2
            for ri, row in enumerate(rows):
                src = row[::-1] if flip else row
                for ci, ch in enumerate(src):
                    if ch in pal:
                        x = x0 + ci * scale
                        y = y0 + ri * scale
                        self.cv.create_rectangle(x, y, x + scale, y + scale, fill=pal[ch], width=0)

        def _update_hdr(self):
            z = rdata.ZONES[self.rpg['zone']]
            mon = int(self.app.state.get('monedas', 0) or 0)
            hero = self.rpg['party'][0]
            self.lbl_zone.config(text=f"🗺 {z['name']}")
            self.lbl_status.config(text=f"🦖 {hero['name']} Nv.{hero['lv']} · 👥 {len(self.rpg['party'])}/3 · 🪙 {mon}")

        def _clear_panel(self):
            for ch in list(self.panel_fr.winfo_children()):
                ch.destroy()

        def _render_all(self):
            self._update_hdr()
            if self.mode == 'map':
                self._render_map()
                self._render_map_controls()
            elif self.mode == 'dialog':
                self._render_map()
                self._render_dialog_box()
            elif self.mode == 'battle':
                self._render_battle_scene()
                self._render_battle_controls()
            elif self.mode == 'shop':
                self._render_shop()
            elif self.mode == 'party':
                self._render_party()
            elif self.mode == 'dex':
                self._render_dex()

        # ------------------------------------------------------------------
        # Overworld Map
        # ------------------------------------------------------------------
        def _render_map(self):
            z = rdata.ZONES[self.rpg['zone']]
            grid = z['grid']
            T = self.TILE
            self.cv.delete('all')
            self.cv.configure(bg=z['bg'])
            boss_id, bx, by = z['boss']
            boss_alive = boss_id not in self.rpg['bosses_defeated']
            opened = set(self.rpg['chests_opened'])

            for r_i, row in enumerate(grid):
                for c_i, ch in enumerate(row):
                    x0, y0 = c_i * T, r_i * T
                    fill = z['floor']
                    if ch == '#':
                        fill = z['wall']
                    elif ch == '~':
                        fill = '#103b5c' if self.rpg['zone'] != 'barranco' else '#5c1810'
                    self.cv.create_rectangle(x0, y0, x0 + T, y0 + T, fill=fill, outline='#0e1410', width=1)

                    if ch == ',':
                        for dx, dy in ((8, 12), (18, 22), (26, 10)):
                            self.cv.create_rectangle(x0 + dx, y0 + dy, x0 + dx + 4, y0 + dy + 10, fill='#28c755', width=0)
                    elif ch == 'H':
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🏨', font=(FONT, 15))
                    elif ch == 'S':
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🛒', font=(FONT, 15))
                    elif ch == 'N':
                        self._draw_sprite('stego', x0 + T // 2, y0 + T // 2, scale=2)
                    elif ch == 'C':
                        ck = f"{self.rpg['zone']}:{c_i},{r_i}"
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='📭' if ck in opened else '🎁', font=(FONT, 15))
                    elif ch in ('P', 'Q'):
                        locked = (ch == 'Q' and boss_alive)
                        self.cv.create_oval(x0 + 6, y0 + 6, x0 + T - 6, y0 + T - 6, fill='#4a1c1c' if locked else '#164d2b', outline=RED if locked else ACC, width=2)
                        self.cv.create_text(x0 + T // 2, y0 + T // 2, text='🔒' if locked else '🌀', font=(FONT, 11))
                    elif ch == 'B' and boss_alive and c_i == bx and r_i == by:
                        b_sp = rdata.ENEMIES[boss_id]['sprite']
                        self._draw_sprite(b_sp, x0 + T // 2, y0 + T // 2, scale=3)

            # Player T-Rex
            px, py = self.rpg['px'], self.rpg['py']
            self._draw_sprite('trex', px * T + T // 2, py * T + T // 2, scale=3)

        def _render_map_controls(self):
            self._clear_panel()
            top = tk.Frame(self.panel_fr, bg=BG2)
            top.pack(fill='x')
            tk.Label(
                top,
                text='WASD / Flechas: Mover · Espacio/Enter: Hablar/Abrir · 🏨 Curar · 🛒 Tienda · 🎁 Tesoro · 🌀 Portal',
                bg=BG2, fg=DIM, font=(FONT, 8, 'italic'),
            ).pack(anchor='w')

            body = tk.Frame(self.panel_fr, bg=BG2)
            body.pack(fill='both', expand=True, pady=(6, 0))

            # Left D-pad
            dpad = tk.Frame(body, bg=BG2)
            dpad.pack(side='left', padx=(6, 18))
            tk.Button(dpad, text='▲', width=3, bg='#1d3322', fg=ACC, relief='flat', command=lambda: self._move(0, -1)).grid(row=0, column=1, padx=2, pady=2)
            tk.Button(dpad, text='◀', width=3, bg='#1d3322', fg=ACC, relief='flat', command=lambda: self._move(-1, 0)).grid(row=1, column=0, padx=2, pady=2)
            tk.Button(dpad, text='▼', width=3, bg='#1d3322', fg=ACC, relief='flat', command=lambda: self._move(0, 1)).grid(row=1, column=1, padx=2, pady=2)
            tk.Button(dpad, text='▶', width=3, bg='#1d3322', fg=ACC, relief='flat', command=lambda: self._move(1, 0)).grid(row=1, column=2, padx=2, pady=2)

            # Right RPG actions
            btns = tk.Frame(body, bg=BG2)
            btns.pack(side='left', fill='both', expand=True)
            row1 = tk.Frame(btns, bg=BG2)
            row1.pack(fill='x', pady=3)
            self._button(row1, '💬 Interactuar', self._interact, ACC)
            self._button(row1, '👥 Equipo y Mochila', lambda: self._open_sub('party'), ACC2)
            self._button(row1, '🦕 Dinodex', lambda: self._open_sub('dex'), '#38bdf8')

            row2 = tk.Frame(btns, bg=BG2)
            row2.pack(fill='x', pady=3)
            z = rdata.ZONES[self.rpg['zone']]
            boss_id, _, _ = z['boss']
            b_done = boss_id in self.rpg['bosses_defeated']
            obj = '✅ Jefe derrotado — ¡cruza el portal 🌀 derecho!' if b_done else f"🎯 Objetivo: {rdata.ENEMIES[boss_id]['name']}"
            tk.Label(row2, text=obj, bg=BG2, fg=GOLD if not b_done else ACC, font=(FONT, 9, 'bold')).pack(side='left')
            self._button(row2, '💾 Guardar y salir', self._save_and_exit, '#c9d1e0', side='right')

        def _open_sub(self, submode):
            self.mode = submode
            self._render_all()

        def _on_key(self, ev):
            k = (ev.keysym or '').lower()
            if self.mode == 'dialog':
                if k in ('return', 'space', 'e'):
                    self._advance_dialog()
                return
            if self.mode != 'map':
                if k == 'escape':
                    self.mode = 'map'
                    self._render_all()
                return
            moves = {'up': (0, -1), 'w': (0, -1), 'down': (0, 1), 's': (0, 1), 'left': (-1, 0), 'a': (-1, 0), 'right': (1, 0), 'd': (1, 0)}
            if k in moves:
                self._move(*moves[k])
            elif k in ('return', 'space', 'e'):
                self._interact()

        def _move(self, dx, dy):
            if self.mode != 'map':
                return
            z = rdata.ZONES[self.rpg['zone']]
            nx = self.rpg['px'] + dx
            ny = self.rpg['py'] + dy
            if not (0 <= nx < self.COLS and 0 <= ny < self.ROWS):
                return
            tile = z['grid'][ny][nx]
            if tile in ('#', '~'):
                return

            boss_id, bx, by = z['boss']
            boss_alive = boss_id not in self.rpg['bosses_defeated']
            if tile == 'B' and boss_alive and nx == bx and ny == by:
                self._trigger_boss(boss_id)
                return
            if tile in ('P', 'Q'):
                if tile == 'Q' and boss_alive:
                    self._show_dialog([f"🔒 El portal está sellado por {rdata.ENEMIES[boss_id]['name']}. ¡Derrótalo primero!"])
                    return
                dest_zone, dest_x, dest_y = z['portals'][tile]
                self.rpg['zone'] = dest_zone
                self.rpg['px'], self.rpg['py'] = dest_x, dest_y
                new_chap = rdata.ZONES[dest_zone]['chapter']
                if new_chap > self.rpg['chapter']:
                    self.rpg['chapter'] = new_chap
                if new_chap not in self.rpg['seen_chapters'] and new_chap in rdata.CHAPTER_INTROS:
                    self.rpg['seen_chapters'].append(new_chap)
                    ct, cb = rdata.CHAPTER_INTROS[new_chap]
                    self._show_dialog([f'📖 {ct}', cb])
                    return
                self._render_all()
                return

            self.rpg['px'], self.rpg['py'] = nx, ny
            self.steps_count += 1
            if tile == 'H':
                self._heal_party()
                self._show_dialog(['🏨 Posada Jurásica: «¡Descansa! Todo tu grupo recupera 100 % de HP y PM.»'])
                return
            if tile == 'S':
                self.mode = 'shop'
                self._render_all()
                return
            if tile == 'C':
                self._open_chest(nx, ny)
                return
            if tile == 'N':
                self._talk_npc(nx, ny)
                return
            if tile == ',' and random.random() < 0.24:
                self._trigger_wild_or_human()
                return
            self._render_all()

        def _interact(self):
            z = rdata.ZONES[self.rpg['zone']]
            px, py = self.rpg['px'], self.rpg['py']
            for cx, cy in ((px, py), (px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
                if 0 <= cx < self.COLS and 0 <= cy < self.ROWS:
                    ch = z['grid'][cy][cx]
                    if ch == 'N':
                        self._talk_npc(cx, cy)
                        return
                    if ch == 'H':
                        self._heal_party()
                        self._show_dialog(['🏨 Posada Jurásica: «¡Energía jurásica restaurada al 100 %!»'])
                        return
                    if ch == 'S':
                        self.mode = 'shop'
                        self._render_all()
                        return
                    if ch == 'C':
                        self._open_chest(cx, cy)
                        return
                    if ch == 'B' and z['boss'][0] not in self.rpg['bosses_defeated']:
                        self._trigger_boss(z['boss'][0])
                        return
            self._show_dialog(['No hay nada interactuable justo al lado. Acércate a 🏨, 🛒, 🎁, un dino NPC o al Jefe.'])

        def _talk_npc(self, nx, ny):
            z = rdata.ZONES[self.rpg['zone']]
            npc = z.get('npcs', {}).get((nx, ny))
            if npc:
                name, lines = npc
                self._show_dialog([f'💬 {name}'] + list(lines))

        def _open_chest(self, cx, cy):
            z = rdata.ZONES[self.rpg['zone']]
            ck = f"{self.rpg['zone']}:{cx},{cy}"
            if ck in self.rpg['chests_opened']:
                self._show_dialog(['📭 Este tesoro jurásico ya ha sido recogido.'])
                return
            ch = z.get('chests', {}).get((cx, cy))
            if ch:
                self.rpg['chests_opened'].append(ck)
                _, iid, qty, msg = ch
                bag = self.rpg['bag']
                bag[iid] = int(bag.get(iid, 0) or 0) + qty
                self.app.snd.play('moneda')
                self._show_dialog([f'🎁 {msg}'])

        def _heal_party(self):
            for f in self.rpg['party']:
                f['hp'] = f['max_hp']
                f['mp'] = f['max_mp']
            self.app.snd.play('reto')

        # ------------------------------------------------------------------
        # Dialog Overlay
        # ------------------------------------------------------------------
        def _show_dialog(self, lines, on_done=None):
            self.dialog_queue = list(lines)
            self.dialog_cb = on_done
            self.mode = 'dialog'
            self._render_all()

        def _render_dialog_box(self):
            self._clear_panel()
            txt = self.dialog_queue[0] if self.dialog_queue else ''
            tk.Label(
                self.panel_fr, text=txt, bg=BG2, fg=FG, font=(FONT, 10, 'bold'),
                wraplength=610, justify='left', anchor='nw',
            ).pack(fill='both', expand=True, pady=(4, 8))
            row = tk.Frame(self.panel_fr, bg=BG2)
            row.pack(fill='x')
            tk.Label(row, text='Pulsa Espacio / Enter para continuar', bg=BG2, fg=DIM, font=(FONT, 8, 'italic')).pack(side='left')
            self._button(row, 'Continuar ▶', self._advance_dialog, ACC, side='right')

        def _advance_dialog(self):
            if self.dialog_queue:
                self.dialog_queue.pop(0)
            if self.dialog_queue:
                self._render_all()
                return
            cb = self.dialog_cb
            self.dialog_cb = None
            self.mode = 'map'
            if cb:
                cb()
            else:
                self._render_all()

        # ------------------------------------------------------------------
        # RPG Shop & Party / Dinodex Screens
        # ------------------------------------------------------------------
        def _render_shop(self):
            self._clear_panel()
            mon = int(self.app.state.get('monedas', 0) or 0)
            tk.Label(self.panel_fr, text=f'🛒 Tienda de Campaña Jurásica (Tus monedas: {mon} 🪙)', bg=BG2, fg=GOLD, font=(FONT, 10, 'bold')).pack(anchor='w')
            grid_f = tk.Frame(self.panel_fr, bg=BG2)
            grid_f.pack(fill='x', pady=4)
            bag = self.rpg['bag']
            for idx_i, (iid, (iname, price, _, _, _)) in enumerate(rdata.RPG_ITEMS.items()):
                cnt = int(bag.get(iid, 0) or 0)
                b = tk.Button(
                    grid_f, text=f'{iname} ({price} 🪙) [×{cnt}]',
                    bg='#1d3322' if mon >= price else '#182019', fg=ACC if mon >= price else DIM,
                    relief='flat', font=(FONT, 8, 'bold'), padx=6, pady=3, cursor='hand2',
                    command=lambda x=iid: self._buy_rpg_item(x),
                )
                b.grid(row=idx_i // 2, column=idx_i % 2, sticky='ew', padx=4, pady=2)
            grid_f.columnconfigure(0, weight=1)
            grid_f.columnconfigure(1, weight=1)
            self._button(self.panel_fr, '⬅ Volver al mapa', lambda: self._open_sub('map'), ACC2)

        def _buy_rpg_item(self, iid):
            iname, price, _, _, _ = rdata.RPG_ITEMS[iid]
            mon = int(self.app.state.get('monedas', 0) or 0)
            if mon < price:
                self._show_dialog([f'No tienes suficientes monedas para {iname}. ¡Caza enemigos o juega minijuegos!'])
                return
            self.app.state['monedas'] = mon - price
            self.app.stats['monedas_gastadas'] = int(self.app.stats.get('monedas_gastadas', 0) or 0) + price
            self.rpg['bag'][iid] = int(self.rpg['bag'].get(iid, 0) or 0) + 1
            self.app.snd.play('moneda')
            self._render_all()

        def _render_party(self):
            self._clear_panel()
            tk.Label(
                self.panel_fr,
                text=f"👥 Equipo Activo ({len(self.rpg['party'])}/3) · Reserva ({len(self.rpg['reserve'])}) · Pociones HP: {self.rpg['bag'].get('pocion_hp', 0)}",
                bg=BG2, fg=ACC, font=(FONT, 9, 'bold'),
            ).pack(anchor='w')
            row = tk.Frame(self.panel_fr, bg=BG2)
            row.pack(fill='x', pady=4)
            for idx_p, f in enumerate(self.rpg['party']):
                en, ecol = rdata.ELEMENTS[f['elem']]
                fbox = tk.Frame(row, bg=BG, padx=6, pady=4)
                fbox.pack(side='left', fill='both', expand=True, padx=3)
                tk.Label(fbox, text=f"{f['name']} (Nv.{f['lv']})", bg=BG, fg=ecol, font=(FONT, 8, 'bold')).pack(anchor='w')
                tk.Label(fbox, text=f"HP {f['hp']}/{f['max_hp']} · PM {f['mp']}/{f['max_mp']}", bg=BG, fg=FG, font=(FONT, 8)).pack(anchor='w')
                tk.Label(fbox, text=f"ATQ {f['atk']} · DEF {f['def']} · {en}", bg=BG, fg=DIM, font=(FONT, 7)).pack(anchor='w')
                bf = tk.Frame(fbox, bg=BG)
                bf.pack(anchor='w', pady=(2, 0))
                if f['hp'] < f['max_hp'] and self.rpg['bag'].get('pocion_hp', 0) > 0:
                    tk.Button(bf, text='🧪 Curar', bg='#1d3322', fg=ACC, relief='flat', font=(FONT, 7, 'bold'), command=lambda i=idx_p: self._camp_heal(i)).pack(side='left', padx=2)
                if idx_p > 0 and self.rpg['reserve']:
                    tk.Button(bf, text='🔄 Cambiar', bg='#1d3322', fg=GOLD, relief='flat', font=(FONT, 7, 'bold'), command=lambda i=idx_p: self._swap_with_reserve(i)).pack(side='left', padx=2)

            bot = tk.Frame(self.panel_fr, bg=BG2)
            bot.pack(fill='x', pady=(4, 0))
            if self.rpg['reserve'] and len(self.rpg['party']) < 3:
                self._button(bot, f"➕ Añadir {self.rpg['reserve'][0]['name']}", self._promote_reserve, GOLD)
            self._button(bot, '⬅ Volver al mapa', lambda: self._open_sub('map'), ACC, side='right')

        def _camp_heal(self, idx_p):
            if self.rpg['bag'].get('pocion_hp', 0) <= 0:
                return
            self.rpg['bag']['pocion_hp'] -= 1
            f = self.rpg['party'][idx_p]
            f['hp'] = min(f['max_hp'], f['hp'] + 65)
            self.app.snd.play('pop')
            self._render_all()

        def _swap_with_reserve(self, idx_p):
            if idx_p <= 0 or not self.rpg['reserve']:
                return
            old = self.rpg['party'][idx_p]
            nxt = self.rpg['reserve'].pop(0)
            self.rpg['party'][idx_p] = nxt
            self.rpg['reserve'].append(old)
            self._render_all()

        def _promote_reserve(self):
            if len(self.rpg['party']) < 3 and self.rpg['reserve']:
                self.rpg['party'].append(self.rpg['reserve'].pop(0))
                self._render_all()

        def _render_dex(self):
            self._clear_panel()
            seen = set(self.rpg.get('dinodex', []))
            tk.Label(self.panel_fr, text=f'🦕 Dinodex de Sauria ({len(seen)}/{len(rdata.SPECIES)} especies registradas)', bg=BG2, fg='#38bdf8', font=(FONT, 9, 'bold')).pack(anchor='w')
            g = tk.Frame(self.panel_fr, bg=BG2)
            g.pack(fill='x', pady=3)
            for i, (sid, sp) in enumerate(rdata.SPECIES.items()):
                got = sid in seen
                lbl = f"✔ {sp['name']}" if got else '❓ ???'
                tk.Label(g, text=lbl, bg=BG, fg=ACC if got else DIM, font=(FONT, 8, 'bold'), anchor='w', padx=6, pady=2).grid(row=i // 3, column=i % 3, sticky='ew', padx=3, pady=2)
            for c in range(3):
                g.columnconfigure(c, weight=1)
            self._button(self.panel_fr, '⬅ Volver al mapa', lambda: self._open_sub('map'), ACC)

        # ------------------------------------------------------------------
        # Hybrid Pokémon + Final Fantasy Turn-Based Battle Engine
        # ------------------------------------------------------------------
        def _trigger_wild_or_human(self):
            z = rdata.ZONES[self.rpg['zone']]
            hero_lv = self.rpg['party'][0]['lv']
            if random.random() < 0.62:
                sid = random.choice(z['wild'])
                lv = max(1, hero_lv + random.randint(-1, 1))
                foes = [_make_wild_enemy(sid, lv)]
                if sid not in self.rpg['dinodex']:
                    self.rpg['dinodex'].append(sid)
            else:
                eid = random.choice(z['enemies'])
                foes = [_make_enemy(eid)]
            self._start_battle(foes, boss_id=None)

        def _trigger_boss(self, boss_id):
            foe = _make_enemy(boss_id)
            if boss_id == 'boss_kael':
                foes = [foe, _make_enemy('dron_scout')]
            else:
                foes = [foe]
            self._show_dialog([f"⚠️ {foe['name']}", foe['taunt']], on_done=lambda: self._start_battle(foes, boss_id=boss_id))

        def _start_battle(self, foes, boss_id=None):
            self.battle = {
                'foes': foes,
                'boss_id': boss_id,
                'actor_idx': 0,
                'submenu': None,  # None | 'skills' | 'bag'
                'atk_buff': 1.0,
                'def_buff': 1.0,
                'log': foes[0].get('taunt', '¡Empieza el combate!'),
                'ended': False,
            }
            # Pick first alive party member
            for i, f in enumerate(self.rpg['party']):
                if f['hp'] > 0:
                    self.battle['actor_idx'] = i
                    break
            self.mode = 'battle'
            self._render_all()

        def _render_battle_scene(self):
            b = self.battle
            self.cv.delete('all')
            z = rdata.ZONES[self.rpg['zone']]
            self.cv.configure(bg=z['bg'])
            cw = self.COLS * self.TILE
            ch = self.ROWS * self.TILE

            # Arena background & horizon
            self.cv.create_rectangle(0, ch - 135, cw, ch, fill=z['floor'], width=0)
            self.cv.create_line(0, ch - 135, cw, ch - 135, fill=ACC2, width=2)
            self.cv.create_text(cw // 2, 18, text='⚔ COMBATE TÁCTICO JURÁSICO', fill=GOLD, font=(FONT, 11, 'bold'))

            # Left: Party sprites
            ally_pos = [(130, 235), (85, 315), (175, 355)]
            for idx_a, f in enumerate(self.rpg['party'][:3]):
                cx, cy = ally_pos[idx_a]
                alive = f['hp'] > 0
                if alive:
                    self._draw_sprite(f['sprite'], cx, cy, scale=4, flip=True)
                else:
                    self.cv.create_text(cx, cy, text='🦴', fill=DIM, font=(FONT, 18))
                if idx_a == b['actor_idx'] and not b['ended']:
                    self.cv.create_text(cx, cy - 46, text='▼ TU TURNO', fill=GOLD, font=(FONT, 8, 'bold'))
                self.cv.create_text(cx, cy - 34, text=f"{f['name']} Nv.{f['lv']}", fill=ACC if alive else DIM, font=(FONT, 8, 'bold'))
                # HP + PM mini bar
                self.cv.create_rectangle(cx - 38, cy + 28, cx + 38, cy + 35, fill=BG, outline='#28c755')
                hw = int(74 * (max(0, f['hp']) / max(1, f['max_hp'])))
                if hw > 0:
                    self.cv.create_rectangle(cx - 37, cy + 29, cx - 37 + hw, cy + 34, fill=ACC, width=0)
                self.cv.create_text(cx, cy + 44, text=f"HP {f['hp']}/{f['max_hp']} · PM {f['mp']}", fill=FG, font=(FONT, 7, 'bold'))

            # Right: Foes / Bosses
            foe_pos = [(465, 250), (540, 330)]
            for idx_e, e in enumerate(b['foes'][:2]):
                cx, cy = foe_pos[idx_e]
                if e['hp'] > 0:
                    sc = 6 if e.get('boss') else 4
                    self._draw_sprite(e['sprite'], cx, cy, scale=sc, flip=False)
                else:
                    self.cv.create_text(cx, cy, text='💥', fill=DIM, font=(FONT, 20))
                en, ecol = rdata.ELEMENTS[e['elem']]
                self.cv.create_text(cx, cy - 50, text=f"{e['name']}", fill=RED if e.get('boss') else ecol, font=(FONT, 9, 'bold'))
                self.cv.create_rectangle(cx - 50, cy - 38, cx + 50, cy - 30, fill=BG, outline=RED)
                hw = int(98 * (max(0, e['hp']) / max(1, e['max_hp'])))
                if hw > 0:
                    self.cv.create_rectangle(cx - 49, cy - 37, cx - 49 + hw, cy - 31, fill=RED, width=0)
                self.cv.create_text(cx, cy - 22, text=f"HP {e['hp']}/{e['max_hp']} · {en}", fill=FG, font=(FONT, 7, 'bold'))

        def _render_battle_controls(self):
            self._clear_panel()
            b = self.battle
            tk.Label(self.panel_fr, text=b['log'], bg=BG2, fg=GOLD, font=(FONT, 9, 'bold'), wraplength=620, anchor='w', justify='left').pack(fill='x', pady=(0, 6))
            if b['ended']:
                return

            actor = self.rpg['party'][b['actor_idx']]
            sub = b.get('submenu')
            if sub == 'skills':
                tk.Label(self.panel_fr, text=f"✨ Técnicas de {actor['name']} (PM: {actor['mp']}/{actor['max_mp']}):", bg=BG2, fg=ACC, font=(FONT, 8, 'bold')).pack(anchor='w')
                sf = tk.Frame(self.panel_fr, bg=BG2)
                sf.pack(fill='x', pady=3)
                for i, sid in enumerate(actor['skills']):
                    sname, selem, mpc, _, _, _ = rdata.SKILLS[sid]
                    can = actor['mp'] >= mpc
                    b_s = tk.Button(
                        sf, text=f"{sname} ({mpc} PM)", bg='#1d3322' if can else '#181c19',
                        fg=ACC if can else DIM, relief='flat', font=(FONT, 8, 'bold'), cursor='hand2',
                        command=lambda s=sid: self._player_skill(s),
                    )
                    b_s.grid(row=i // 3, column=i % 3, sticky='ew', padx=3, pady=2)
                for c in range(3):
                    sf.columnconfigure(c, weight=1)
                self._button(self.panel_fr, '⬅ Atrás', lambda: self._set_bsub(None), DIM)
                return

            if sub == 'bag':
                tk.Label(self.panel_fr, text='🎒 Mochila de combate:', bg=BG2, fg=ACC, font=(FONT, 8, 'bold')).pack(anchor='w')
                bf = tk.Frame(self.panel_fr, bg=BG2)
                bf.pack(fill='x', pady=3)
                col_i = 0
                for iid, qty in list(self.rpg['bag'].items()):
                    if qty <= 0 or iid not in rdata.RPG_ITEMS:
                        continue
                    iname, _, kind, _, _ = rdata.RPG_ITEMS[iid]
                    tk.Button(
                        bf, text=f"{iname} ×{qty}", bg='#1d3322', fg=GOLD if kind == 'catch' else ACC,
                        relief='flat', font=(FONT, 8, 'bold'), cursor='hand2',
                        command=lambda x=iid: self._player_item(x),
                    ).grid(row=col_i // 3, column=col_i % 3, sticky='ew', padx=3, pady=2)
                    col_i += 1
                for c in range(3):
                    bf.columnconfigure(c, weight=1)
                self._button(self.panel_fr, '⬅ Atrás', lambda: self._set_bsub(None), DIM)
                return

            # Main 4 FF+Pokemon action buttons
            act_row = tk.Frame(self.panel_fr, bg=BG2)
            act_row.pack(fill='x', pady=6)
            self._button(act_row, '⚔ Atacar', lambda: self._player_skill('mordisco'), ACC)
            self._button(act_row, '✨ Técnicas / Magia', lambda: self._set_bsub('skills'), '#38bdf8')
            self._button(act_row, '🎒 Mochila', lambda: self._set_bsub('bag'), GOLD)
            wild = next((e for e in b['foes'] if e['hp'] > 0 and e.get('wild')), None)
            if wild is not None:
                pct = self._calc_catch_pct(wild, 0.25)
                self._button(act_row, f'🦖 Reclutar (~{int(pct*100)}%)', lambda: self._player_item('galleta_doma'), '#ff7ab8')
            self._button(act_row, '🏃 Huir', self._player_flee, RED, side='right')

        def _set_bsub(self, sub):
            self.battle['submenu'] = sub
            self._render_all()

        def _calc_catch_pct(self, foe, item_bonus):
            missing = 1.0 - (foe['hp'] / max(1, foe['max_hp']))
            return min(0.95, max(0.15, float(foe.get('catch_rate', 0.4)) * 0.65 + missing * 0.45 + float(item_bonus)))

        def _alive_foes(self):
            return [e for e in self.battle['foes'] if e['hp'] > 0]

        def _alive_allies(self):
            return [f for f in self.rpg['party'] if f['hp'] > 0]

        def _player_skill(self, sid):
            b = self.battle
            if b['ended']:
                return
            actor = self.rpg['party'][b['actor_idx']]
            sname, selem, mpc, power, target_kind, _ = rdata.SKILLS[sid]
            if actor['mp'] < mpc:
                b['log'] = f"❌ {actor['name']} no tiene suficiente PM para {sname}."
                self._render_all()
                return
            actor['mp'] -= mpc
            if mpc == 0:
                actor['mp'] = min(actor['max_mp'], actor['mp'] + 3)

            if target_kind == 'buff_atk':
                b['atk_buff'] = min(1.8, b['atk_buff'] + 0.35)
                b['log'] = f"📣 ¡{actor['name']} ruge con fuerza! Ataque del grupo aumentado."
            elif target_kind == 'buff_def':
                b['def_buff'] = max(0.55, b['def_buff'] - 0.25)
                b['log'] = f"🛡 ¡{actor['name']} alza una barrera jurásica! Daño recibido reducido."
            elif target_kind == 'heal_one':
                wounded = min(self._alive_allies(), key=lambda f: f['hp'] / max(1, f['max_hp']))
                heal = int(power + actor['lv'] * 4)
                wounded['hp'] = min(wounded['max_hp'], wounded['hp'] + heal)
                b['log'] = f"💚 {actor['name']} usa {sname}: {wounded['name']} recupera +{heal} HP."
            elif target_kind == 'heal_all':
                heal = int(power + actor['lv'] * 3)
                for f in self._alive_allies():
                    f['hp'] = min(f['max_hp'], f['hp'] + heal)
                b['log'] = f"💚 ¡{actor['name']} lanza {sname}! Todo el grupo recupera +{heal} HP."
            elif target_kind == 'all_enemies':
                msgs = []
                for e in self._alive_foes():
                    mult = rdata.type_multiplier(selem, e['elem'])
                    dmg = max(6, int((actor['atk'] * b['atk_buff'] * power * mult) - e['def'] * 0.4 + random.randint(0, 5)))
                    e['hp'] = max(0, e['hp'] - dmg)
                    msgs.append(f"{e['name']} (-{dmg})")
                b['log'] = f"⚡ {actor['name']} usa {sname}: " + ', '.join(msgs)
            else:
                target = self._alive_foes()[0]
                mult = rdata.type_multiplier(selem, target['elem'])
                crit = random.random() < 0.14
                dmg = max(7, int((actor['atk'] * b['atk_buff'] * power * mult * (1.5 if crit else 1.0)) - target['def'] * 0.42 + random.randint(0, 6)))
                target['hp'] = max(0, target['hp'] - dmg)
                eff = ' ¡MUY EFICAZ!' if mult > 1.1 else (' (Poco eficaz)' if mult < 0.9 else '')
                cs = ' 💥¡CRÍTICO!' if crit else ''
                b['log'] = f"⚔ {actor['name']} usa {sname} contra {target['name']} (−{dmg} HP){eff}{cs}"

            self.app.snd.play('pop')
            b['submenu'] = None
            self._after_player_action()

        def _player_item(self, iid):
            b = self.battle
            if b['ended'] or self.rpg['bag'].get(iid, 0) <= 0:
                b['log'] = '❌ No te queda ese objeto en la mochila.'
                self._render_all()
                return
            iname, _, kind, val, _ = rdata.RPG_ITEMS[iid]
            if kind == 'catch':
                wild = next((e for e in self._alive_foes() if e.get('wild')), None)
                if wild is None:
                    b['log'] = '❌ Solo puedes reclutar dinos salvajes (no a soldados o jefes).'
                    self._render_all()
                    return
                self.rpg['bag'][iid] -= 1
                pct = self._calc_catch_pct(wild, val)
                if random.random() < pct:
                    rec = _make_fighter(wild['id'], lv=wild['lv'])
                    if len(self.rpg['party']) < 3:
                        self.rpg['party'].append(rec)
                        dest = 'tu Equipo activo'
                    else:
                        self.rpg['reserve'].append(rec)
                        dest = 'la Reserva Jurásica'
                    if wild['id'] not in self.rpg['dinodex']:
                        self.rpg['dinodex'].append(wild['id'])
                    self.app.snd.play('reto')
                    b['ended'] = True
                    b['log'] = f"🎉 ¡Reclutaste a {rec['name']} (Nv.{rec['lv']}) con {iname}! Se unió a {dest}."
                    self._render_all()
                    self.win.after(1500, lambda: self._win_battle(caught=True))
                    return
                b['log'] = f"💨 Lanzaste {iname} a {wild['name']} ({int(pct*100)}%)... ¡casi! Debilítalo un poco más."
            elif kind == 'heal_hp':
                self.rpg['bag'][iid] -= 1
                wounded = min(self._alive_allies(), key=lambda f: f['hp'] / max(1, f['max_hp']))
                wounded['hp'] = min(wounded['max_hp'], wounded['hp'] + int(val))
                b['log'] = f"🧪 {wounded['name']} recupera +{int(val)} HP con {iname}."
            elif kind == 'heal_mp':
                self.rpg['bag'][iid] -= 1
                actor = self.rpg['party'][b['actor_idx']]
                actor['mp'] = min(actor['max_mp'], actor['mp'] + int(val))
                b['log'] = f"💧 {actor['name']} recupera +{int(val)} PM."
            elif kind == 'revive':
                fallen = [f for f in self.rpg['party'] if f['hp'] <= 0]
                if not fallen:
                    b['log'] = 'Ningún aliado está derrotado ahora mismo.'
                    self._render_all()
                    return
                self.rpg['bag'][iid] -= 1
                fallen[0]['hp'] = min(fallen[0]['max_hp'], int(val))
                b['log'] = f"🦴 ¡{fallen[0]['name']} revive con {fallen[0]['hp']} HP!"

            b['submenu'] = None
            self._after_player_action()

        def _player_flee(self):
            b = self.battle
            if b.get('boss_id'):
                b['log'] = '🚫 ¡No puedes huir de un Jefe de Capítulo! ¡Defiende Sauria!'
                self._render_all()
                return
            self.mode = 'map'
            self.battle = None
            self._render_all()

        def _after_player_action(self):
            b = self.battle
            if not self._alive_foes():
                b['ended'] = True
                self._render_all()
                self.win.after(950, self._win_battle)
                return
            # Advance to next alive ally, or run enemy turn
            nxt = None
            for i in range(b['actor_idx'] + 1, len(self.rpg['party'])):
                if self.rpg['party'][i]['hp'] > 0:
                    nxt = i
                    break
            if nxt is not None:
                b['actor_idx'] = nxt
                self._render_all()
                return
            # Enemy turn!
            self._run_enemy_turns()

        def _run_enemy_turns(self):
            b = self.battle
            logs = [b['log']]
            for e in self._alive_foes():
                allies = self._alive_allies()
                if not allies:
                    break
                sid = random.choice(e['skills'])
                sname, selem, _, power, t_kind, _ = rdata.SKILLS[sid]
                if t_kind == 'all_enemies':
                    tot = []
                    for a_f in allies:
                        dmg = max(4, int((e['atk'] * power * b['def_buff']) - a_f['def'] * 0.45 + random.randint(0, 4)))
                        a_f['hp'] = max(0, a_f['hp'] - dmg)
                        tot.append(f"{a_f['name']} (-{dmg})")
                    logs.append(f"💥 {e['name']} usa {sname}: " + ', '.join(tot))
                else:
                    target = random.choice(allies)
                    mult = rdata.type_multiplier(selem, target['elem'])
                    dmg = max(5, int((e['atk'] * power * mult * b['def_buff']) - target['def'] * 0.48 + random.randint(0, 5)))
                    target['hp'] = max(0, target['hp'] - dmg)
                    logs.append(f"💢 {e['name']} usa {sname} sobre {target['name']} (−{dmg} HP).")

            b['log'] = '\n'.join(logs[-2:])
            if not self._alive_allies():
                b['ended'] = True
                self._render_all()
                self.win.after(1100, self._lose_battle)
                return
            # Reset to first alive ally
            for i, f in enumerate(self.rpg['party']):
                if f['hp'] > 0:
                    b['actor_idx'] = i
                    break
            self._render_all()

        def _win_battle(self, caught=False):
            b = self.battle
            if not b:
                return
            tot_xp = sum(e['xp'] for e in b['foes'])
            tot_coins = sum(e['coins'] for e in b['foes'])
            boss_id = b.get('boss_id')

            # Level up active party
            lvl_msgs = []
            for f in self.rpg['party']:
                f['xp'] += tot_xp
                while f['xp'] >= f['next_xp']:
                    f['xp'] -= f['next_xp']
                    f['lv'] += 1
                    f['next_xp'] = 45 * f['lv']
                    f['max_hp'] += 16
                    f['max_mp'] += 5
                    f['atk'] += 4
                    f['def'] += 3
                    f['spd'] += 2
                    f['hp'] = f['max_hp']
                    f['mp'] = f['max_mp']
                    lvl_msgs.append(f"⬆ ¡{f['name']} sube al nivel {f['lv']}!")

            # Reward main Tamagtrex app
            self.rpg['coins_earned'] += tot_coins
            self.rpg['xp_earned'] += tot_xp // 2
            self.app.add_coins(tot_coins, sound=True)
            self.app.add_xp(max(5, tot_xp // 2))
            self.app.snd.play('reto')

            msgs = [f"🏆 ¡Victoria! +{tot_coins} 🪙 y +{tot_xp} XP de combate." + (' (+Reclutamiento)' if caught else '')]
            msgs.extend(lvl_msgs)

            if boss_id and boss_id not in self.rpg['bosses_defeated']:
                self.rpg['bosses_defeated'].append(boss_id)
                if boss_id == 'boss_omega':
                    msgs.append('🌌 ¡HAS DESTRUIDO A LA IA O.M.E.G.A.! El planeta Sauria está a salvo de la extinción.')
                    msgs.append('🎉 ¡Historia RPG completada! Puedes seguir explorando todas las zonas para completar tu Dinodex.')
                else:
                    msgs.append('🌀 ¡El portal 🌀 al siguiente capítulo se ha desbloqueado!')

            self.battle = None
            self._show_dialog(msgs)

        def _lose_battle(self):
            self.battle = None
            self._heal_party()
            self.rpg['px'], self.rpg['py'] = 3, 2
            self._show_dialog(['💫 Tu grupo cayó agotado... Despiertas sano en la Posada con todo tu progreso conservado.'])

        def _closing(self):
            self._end('rpg', self.rpg.get('coins_earned', 0), self.rpg.get('xp_earned', 0))

        def _save_and_exit(self):
            self.close()

    return TamagtrexRPG
