"""12 playable Black & Green themed minigames for Tamagtrex."""

import random
import time
import tkinter as tk

GAME_CARDS = (
    ('tresenraya', '⭕❌ Tres en raya', 'Tablero 3×3 clásico contra Tamagtrex. 40 monedas base y +20 XP por victoria.', 'record_tresenraya', 'Victorias'),
    ('ppt', '✊✋✌ Piedra, Papel o Tijera', 'Al mejor de 5 rondas rápidas contra las garras del dino.', 'record_ppt', 'Series ganadas'),
    ('g2048', '🔢 2048 Jurásico', 'Fusiona fichas (flechas o botones) hasta llegar a 2048.', 'record_g2048', 'Mejor puntuación'),
    ('buscaminas', '💣 Buscaminas Fósil', 'Tablero 6×6 con 6 huevos trampa. Clic izquierdo descubre, derecho marca bandera.', 'record_buscaminas', 'Tableros despejados'),
    ('adivina', '🎯 Adivina el Número', 'Descubre el número secreto (1–100) en 7 intentos con pistas caliente/frío.', 'record_adivina', 'Aciertos'),
    ('reflejos', '☄ Caza-Meteoros', '10 meteoritos verdes rápidos: haz clic antes de que caigan.', 'record_reflejos', 'Mejor racha'),
    ('memoria', '🦖 Memoria Jurásica', 'Encuentra las 8 parejas prehistóricas en un tablero 4×4.', 'record_memoria', 'Partidas ganadas'),
    ('snake', '🐍 Snake Rex', 'Controla a la cría serpiente con las flechas o WASD y come píxeles.', 'record_snake', 'Récord puntos'),
    ('blackjack', '🃏 Blackjack 21', 'Llega a 21 sin pasarte frente a la banca de Tamagtrex.', 'record_blackjack', 'Manos ganadas'),
    ('poker', '🂡 Póker Jurásico (Fácil)', 'Elige qué cartas cambiar (clic encima), pulsa Cambiar o Plantarse y gana con tu mejor jugada.', 'record_poker', 'Manos ganadas'),
    ('quienesquien', '🕵 ¿Quién es Quién? Jurásico', 'Haz preguntas de rasgos para descartar sospechosos y adivina qué dino oculta Tamagtrex.', 'record_quienesquien', 'Aciertos'),
    ('retroquiz', '🕹 Reto Retro Consolas (Quiz)', 'Quiz de 10 preguntas sobre consolas retro (NES, SNES, Mega Drive, PS1, N64...) y juegos clásicos.', 'record_retroquiz', 'Aciertos Quiz'),
)


def build_games(juegos):
    """Build and return a dict of `{kind: MinigameClass}` inheriting from `juegos._Ventana`."""
    BG = '#090d0a'
    BG2 = '#111a13'
    FG = '#e4f7e7'
    DIM = '#7aa884'
    ACC = '#4cff7a'
    ACC2 = '#28c755'
    RED = '#ff5c5c'
    FONT = juegos.FONT
    Base = juegos._Ventana

    # 1. Tres en raya
    class TresEnRaya(Base):
        WIN_LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))

        def __init__(self, app, on_end):
            super().__init__(app, 'Tres en raya — Tamagtrex', 400, 480, on_end)
            self.board = [''] * 9
            self.finished = False
            self.wins = self.draws = self.losses = 0
            self._label(self.win, '⭕❌ TRES EN RAYA', ACC, 15, 'bold')
            self.score_lbl = self._label(self.win, 'Tú (❌) vs Tamagtrex (⭕)', FG, 10, 'normal')
            gf = tk.Frame(self.win, bg=BG)
            gf.pack(pady=10)
            self.cells = []
            for idx in range(9):
                b = tk.Button(
                    gf, text='', width=4, height=2, font=(FONT, 20, 'bold'),
                    bg=BG2, fg=FG, activebackground='#1d3322', relief='flat', cursor='hand2',
                    command=lambda i=idx: self._play(i),
                )
                b.grid(row=idx // 3, column=idx % 3, padx=5, pady=5)
                self.cells.append(b)
            self.msg = self._label(self.win, 'Tu turno: elige una casilla.', DIM, 10, 'italic', wraplength=360)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=8)
            self._button(row, 'Nueva ronda', self._reset, ACC2)
            self._button(row, 'Cobrar y salir', self.close, ACC)
            self.win.focus_force()

        def _winner(self, b):
            for a, c, d in self.WIN_LINES:
                if b[a] and b[a] == b[c] == b[d]:
                    return b[a], (a, c, d)
            return ('draw', ()) if all(b) else (None, ())

        def _ai_move(self):
            empty = [i for i, v in enumerate(self.board) if not v]
            if not empty:
                return None
            for ch, prob in (('O', 1.0), ('X', 0.8)):
                if random.random() < prob:
                    for i in empty:
                        self.board[i] = ch
                        w, _ = self._winner(self.board)
                        self.board[i] = ''
                        if w == ch:
                            return i
            if 4 in empty and random.random() < 0.65:
                return 4
            corners = [i for i in (0, 2, 6, 8) if i in empty]
            return random.choice(corners) if corners and random.random() < 0.7 else random.choice(empty)

        def _play(self, idx):
            if self.finished or self.board[idx]:
                return
            self.board[idx] = 'X'
            self.cells[idx].config(text='❌', fg=ACC)
            self.app.snd.play('nota2')
            w, ln = self._winner(self.board)
            if w:
                self._done(w, ln)
                return
            ai = self._ai_move()
            if ai is not None:
                self.board[ai] = 'O'
                self.cells[ai].config(text='⭕', fg='#8cff9e')
            w, ln = self._winner(self.board)
            if w:
                self._done(w, ln)

        def _done(self, w, ln):
            self.finished = True
            for i in ln:
                self.cells[i].config(bg='#1b4527' if w == 'X' else '#4a1c1c')
            if w == 'X':
                self.wins += 1
                self.msg.config(text='¡Ganaste! Tamagtrex ruge sorprendido.', fg=ACC)
                self.app.snd.play('reto')
            elif w == 'O':
                self.losses += 1
                self.msg.config(text='Tamagtrex gana esta ronda.', fg=RED)
                self.app.snd.play('nota1')
            else:
                self.draws += 1
                self.msg.config(text='Empate técnico.', fg=FG)
            self.score_lbl.config(text=f'Victorias: {self.wins} · Empates: {self.draws} · Derrotas: {self.losses}')

        def _reset(self):
            self.board = [''] * 9
            self.finished = False
            for b in self.cells:
                b.config(text='', bg=BG2, fg=FG)
            self.msg.config(text='Tu turno: elige una casilla.', fg=DIM)

        def _closing(self):
            self._end('tresenraya', self.wins, self.draws)

    # 2. Piedra, Papel o Tijera
    class PiedraPapelTijera(Base):
        OPTS = (('piedra', '✊ Piedra'), ('papel', '✋ Papel'), ('tijera', '✌ Tijera'))
        BEATS = {'piedra': 'tijera', 'papel': 'piedra', 'tijera': 'papel'}

        def __init__(self, app, on_end):
            super().__init__(app, 'Piedra, Papel o Tijera', 420, 340, on_end)
            self.p_score = self.ai_score = self.series_won = 0
            self._label(self.win, '✊✋✌ PIEDRA, PAPEL O TIJERA', ACC, 14, 'bold')
            self.score_lbl = self._label(self.win, 'Ronda al mejor de 5 · Tú 0 - 0 Tamagtrex', FG, 10, 'bold')
            self.res_lbl = self._label(self.win, 'Elige tu jugada:', DIM, 11, 'normal', wraplength=380)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=14)
            for k, lbl in self.OPTS:
                self._button(row, lbl, lambda c=k: self._pick(c), BG2)
            row2 = tk.Frame(self.win, bg=BG)
            row2.pack(pady=8)
            self._button(row2, 'Cobrar y salir', self.close, ACC)
            self.win.focus_force()

        def _pick(self, choice):
            ai = random.choice(('piedra', 'papel', 'tijera'))
            if choice == ai:
                txt, col = f'Empate ({choice} vs {ai}).', DIM
            elif self.BEATS[choice] == ai:
                self.p_score += 1
                txt, col = f'¡Punto! {choice} gana a {ai}.', ACC
                self.app.snd.play('nota2')
            else:
                self.ai_score += 1
                txt, col = f'Punto para Tamagtrex ({ai} gana a {choice}).', RED
                self.app.snd.play('nota1')
            if self.p_score >= 3 or self.ai_score >= 3:
                if self.p_score >= 3:
                    self.series_won += 1
                    txt += ' ¡Serie ganada! (+1 victoria)'
                    self.app.snd.play('reto')
                else:
                    txt += ' Serie perdida. ¡Inténtalo otra vez!'
                self.p_score = self.ai_score = 0
            self.res_lbl.config(text=txt, fg=col)
            self.score_lbl.config(text=f'Marcador: Tú {self.p_score} - {self.ai_score} Tamagtrex · Series: {self.series_won}')

        def _closing(self):
            self._end('ppt', self.series_won, 0)

    # 3. 2048 Jurásico
    class Juego2048(Base):
        TILE_BG = {
            0: '#111a13', 2: '#182b1d', 4: '#1e3b25', 8: '#23522f',
            16: '#266e39', 32: '#298f44', 64: '#2eb852', 128: '#39d962',
            256: '#4cff7a', 512: '#7aff9c', 1024: '#a8ffbf', 2048: '#e4f7e7',
        }

        def __init__(self, app, on_end):
            super().__init__(app, '2048 Jurásico', 410, 520, on_end)
            self.score = 0
            self.grid_data = [[0] * 4 for _ in range(4)]
            self._label(self.win, '🔢 2048 JURÁSICO', ACC, 15, 'bold')
            self.sc_lbl = self._label(self.win, 'Puntuación: 0 · Usa flechas o WASD', FG, 10, 'bold')
            gf = tk.Frame(self.win, bg='#050806', padx=6, pady=6)
            gf.pack(pady=8)
            self.tiles = []
            for r in range(4):
                row_lbls = []
                for c in range(4):
                    lbl = tk.Label(gf, text='', width=5, height=2, font=(FONT, 15, 'bold'), bg=BG2, fg=FG)
                    lbl.grid(row=r, column=c, padx=4, pady=4)
                    row_lbls.append(lbl)
                self.tiles.append(row_lbls)
            ctrl = tk.Frame(self.win, bg=BG)
            ctrl.pack(pady=4)
            for txt, d in (('⬅', 'Left'), ('⬆', 'Up'), ('⬇', 'Down'), ('➡', 'Right')):
                self._button(ctrl, txt, lambda k=d: self._move(k), BG2)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=6)
            self._button(row, 'Reiniciar', self._restart, ACC2)
            self._button(row, 'Cobrar y salir', self.close, ACC)
            self.win.bind('<Key>', self._on_key)
            self._spawn()
            self._spawn()
            self._render()
            self.win.focus_force()

        def _spawn(self):
            empty = [(r, c) for r in range(4) for c in range(4) if self.grid_data[r][c] == 0]
            if empty:
                r, c = random.choice(empty)
                self.grid_data[r][c] = 4 if random.random() < 0.1 else 2

        @staticmethod
        def _slide(row):
            nz = [v for v in row if v]
            out, pts, i = [], 0, 0
            while i < len(nz):
                if i + 1 < len(nz) and nz[i] == nz[i + 1]:
                    v = nz[i] * 2
                    out.append(v)
                    pts += v
                    i += 2
                else:
                    out.append(nz[i])
                    i += 1
            return out + [0] * (4 - len(out)), pts

        def _move(self, d):
            g = [list(r) for r in self.grid_data]
            moved = False
            pts_sum = 0
            if d in ('Left', 'Right'):
                for r in range(4):
                    row = g[r] if d == 'Left' else g[r][::-1]
                    nr, pts = self._slide(row)
                    if d == 'Right':
                        nr = nr[::-1]
                    if nr != g[r]:
                        moved = True
                    g[r] = nr
                    pts_sum += pts
            else:
                for c in range(4):
                    col = [g[r][c] for r in range(4)]
                    if d == 'Down':
                        col = col[::-1]
                    nc, pts = self._slide(col)
                    if d == 'Down':
                        nc = nc[::-1]
                    for r in range(4):
                        if nc[r] != g[r][c]:
                            moved = True
                        g[r][c] = nc[r]
                    pts_sum += pts
            if moved:
                self.grid_data = g
                self.score += pts_sum
                self._spawn()
                self._render()
                if pts_sum:
                    self.app.snd.play('nota2')

        def _on_key(self, e):
            km = {'a': 'Left', 'd': 'Right', 'w': 'Up', 's': 'Down', 'Left': 'Left', 'Right': 'Right', 'Up': 'Up', 'Down': 'Down'}
            k = km.get(e.keysym) or km.get(e.keysym.lower())
            if k:
                self._move(k)

        def _render(self):
            self.sc_lbl.config(text=f'Puntuación: {self.score} · Usa flechas o WASD')
            for r in range(4):
                for c in range(4):
                    v = self.grid_data[r][c]
                    bg = self.TILE_BG.get(v, ACC)
                    fg = '#051007' if v >= 128 else FG
                    self.tiles[r][c].config(text=str(v) if v else '', bg=bg, fg=fg)

        def _restart(self):
            self.score = 0
            self.grid_data = [[0] * 4 for _ in range(4)]
            self._spawn()
            self._spawn()
            self._render()

        def _closing(self):
            self._end('g2048', self.score, 0)

    # 4. Buscaminas Fósil
    class Buscaminas(Base):
        def __init__(self, app, on_end):
            super().__init__(app, 'Buscaminas Fósil', 400, 480, on_end)
            self.cleared = 0
            self._label(self.win, '💣 BUSCAMINAS FÓSIL (6×6)', ACC, 14, 'bold')
            self.info_lbl = self._label(self.win, '6 trampas · Clic izq: cavar · Clic der: bandera', DIM, 9, 'normal')
            self.gf = tk.Frame(self.win, bg=BG)
            self.gf.pack(pady=8)
            self.btns = []
            for r in range(6):
                row_b = []
                for c in range(6):
                    b = tk.Button(self.gf, text='', width=3, height=1, font=(FONT, 13, 'bold'), bg=BG2, fg=FG, relief='flat', cursor='hand2')
                    b.grid(row=r, column=c, padx=2, pady=2)
                    b.bind('<Button-1>', lambda e, rr=r, cc=c: self._dig(rr, cc))
                    b.bind('<Button-3>', lambda e, rr=r, cc=c: self._flag(rr, cc))
                    row_b.append(b)
                self.btns.append(row_b)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=6)
            self._button(row, 'Nuevo tablero', self._new_board, ACC2)
            self._button(row, 'Cobrar y salir', self.close, ACC)
            self._new_board()
            self.win.focus_force()

        def _new_board(self):
            self.over = False
            self.mines = set(random.sample([(r, c) for r in range(6) for c in range(6)], 6))
            self.open_cells = set()
            self.flags = set()
            for r in range(6):
                for c in range(6):
                    self.btns[r][c].config(text='', bg=BG2, fg=FG)
            self.info_lbl.config(text=f'6 trampas · Tableros despejados: {self.cleared}', fg=DIM)

        def _adj(self, r, c):
            return sum((rr, cc) in self.mines for rr in range(max(0, r - 1), min(6, r + 2)) for cc in range(max(0, c - 1), min(6, c + 2)))

        def _flag(self, r, c):
            if self.over or (r, c) in self.open_cells:
                return
            if (r, c) in self.flags:
                self.flags.remove((r, c))
                self.btns[r][c].config(text='', fg=FG)
            else:
                self.flags.add((r, c))
                self.btns[r][c].config(text='🚩', fg=ACC)

        def _dig(self, r, c):
            if self.over or (r, c) in self.flags or (r, c) in self.open_cells:
                return
            if (r, c) in self.mines:
                self.over = True
                for mr, mc in self.mines:
                    self.btns[mr][mc].config(text='💣', bg='#4a1c1c', fg=RED)
                self.info_lbl.config(text='¡BOOM! Pisaste un huevo trampa.', fg=RED)
                self.app.snd.play('nota1')
                return
            stack = [(r, c)]
            while stack:
                cr, cc = stack.pop()
                if (cr, cc) in self.open_cells or (cr, cc) in self.mines:
                    continue
                self.open_cells.add((cr, cc))
                n = self._adj(cr, cc)
                self.btns[cr][cc].config(text=str(n) if n else '', bg='#1b3020', fg=ACC if n else DIM)
                if n == 0:
                    for rr in range(max(0, cr - 1), min(6, cr + 2)):
                        for cc2 in range(max(0, cc - 1), min(6, cc + 2)):
                            if (rr, cc2) not in self.open_cells:
                                stack.append((rr, cc2))
            self.app.snd.play('nota2')
            if len(self.open_cells) == 30:
                self.over = True
                self.cleared += 1
                self.info_lbl.config(text=f'¡Tablero limpio! Total despejados: {self.cleared}', fg=ACC)
                self.app.snd.play('reto')

        def _closing(self):
            self._end('buscaminas', self.cleared, 0)

    # 5. Adivina el Número
    class AdivinaNumero(Base):
        def __init__(self, app, on_end):
            super().__init__(app, 'Adivina el Número', 380, 310, on_end)
            self.wins = 0
            self._label(self.win, '🎯 ADIVINA EL NÚMERO (1–100)', ACC, 14, 'bold')
            self.hint = self._label(self.win, '', FG, 10, 'normal', wraplength=340)
            self.entry = tk.Entry(self.win, font=(FONT, 14, 'bold'), bg=BG2, fg=ACC, insertbackground=ACC, justify='center', relief='flat')
            self.entry.pack(pady=8, ipadx=8, ipady=4)
            self.entry.bind('<Return>', lambda e: self._guess())
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=6)
            self._button(row, 'Probar', self._guess, ACC2)
            self._button(row, 'Nuevo número', self._new_game, BG2)
            self._button(row, 'Salir', self.close, ACC)
            self._new_game()
            self.win.focus_force()

        def _new_game(self):
            self.secret = random.randint(1, 100)
            self.tries = 7
            self.done = False
            self.hint.config(text=f'Tienes 7 intentos · Aciertos: {self.wins}', fg=FG)
            self.entry.delete(0, 'end')

        def _guess(self):
            if self.done:
                return
            try:
                val = int(self.entry.get().strip())
            except ValueError:
                self.hint.config(text='Escribe un número entero entre 1 y 100.', fg=RED)
                return
            self.entry.delete(0, 'end')
            self.tries -= 1
            if val == self.secret:
                self.wins += 1
                self.done = True
                self.hint.config(text=f'¡Exacto, era {self.secret}! Total aciertos: {self.wins}', fg=ACC)
                self.app.snd.play('reto')
            elif self.tries <= 0:
                self.done = True
                self.hint.config(text=f'Sin intentos. Era {self.secret}. Pulsa Nuevo número.', fg=RED)
                self.app.snd.play('nota1')
            elif val < self.secret:
                self.hint.config(text=f'Más ALTO que {val} · Te quedan {self.tries} intentos.', fg=DIM)
            else:
                self.hint.config(text=f'Más BAJO que {val} · Te quedan {self.tries} intentos.', fg=DIM)

        def _closing(self):
            self._end('adivina', self.wins, 0)

    # 6. Caza-Meteoros (Reflejos)
    class CazaMeteoros(Base):
        def __init__(self, app, on_end):
            super().__init__(app, 'Caza-Meteoros', 440, 420, on_end)
            self.hits = 0
            self.round_n = 0
            self.active = False
            self.job = None
            self._label(self.win, '☄ CAZA-METEOROS', ACC, 14, 'bold')
            self.lbl = self._label(self.win, 'Haz clic en el meteorito verde en cuanto aparezca (10 rondas).', FG, 9, 'normal')
            self.cv = tk.Canvas(self.win, width=400, height=270, bg='#050806', highlightthickness=1, highlightbackground='#1d3322', cursor='crosshair')
            self.cv.pack(pady=8)
            self.cv.bind('<Button-1>', self._click)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=4)
            self._button(row, 'Empezar', self._start, ACC2)
            self._button(row, 'Cobrar y salir', self.close, ACC)
            self.win.focus_force()

        def _start(self):
            if self.job:
                self.win.after_cancel(self.job)
            self.hits = 0
            self.round_n = 0
            self._next()

        def _next(self):
            self.cv.delete('all')
            if self.round_n >= 10:
                self.active = False
                self.lbl.config(text=f'¡Terminado! Meteoros cazados: {self.hits}/10', fg=ACC)
                self.app.snd.play('reto')
                return
            self.round_n += 1
            self.active = False
            self.lbl.config(text=f'Ronda {self.round_n}/10 · Aciertos: {self.hits}', fg=DIM)
            self.job = self.win.after(random.randint(450, 1100), self._spawn)

        def _spawn(self):
            self.mx = random.randint(35, 365)
            self.my = random.randint(35, 235)
            self.active = True
            self.cv.create_oval(self.mx - 20, self.my - 20, self.mx + 20, self.my + 20, fill=ACC, outline='#e4f7e7', width=2)
            self.job = self.win.after(850, self._miss)

        def _miss(self):
            if self.active:
                self.active = False
                self._next()

        def _click(self, e):
            if not self.active:
                return
            if (e.x - self.mx) ** 2 + (e.y - self.my) ** 2 <= 24 ** 2:
                self.active = False
                if self.job:
                    self.win.after_cancel(self.job)
                self.hits += 1
                self.app.snd.play('nota2')
                self._next()

        def _closing(self):
            if self.job:
                try:
                    self.win.after_cancel(self.job)
                except Exception:
                    pass
            self._end('reflejos', self.hits, 0)

    # 7. Memoria Jurásica
    class MemoriaJurasica(Base):
        ICONS = ['🦖', '🦕', '🥚', '🦴', '🌋', '🌿', '☄', '💎']

        def __init__(self, app, on_end):
            super().__init__(app, 'Memoria Jurásica', 400, 470, on_end)
            self.wins = 0
            self._label(self.win, '🦖 MEMORIA JURÁSICA (4×4)', ACC, 14, 'bold')
            self.lbl = self._label(self.win, 'Encuentra las 8 parejas.', FG, 10, 'normal')
            self.gf = tk.Frame(self.win, bg=BG)
            self.gf.pack(pady=8)
            self.btns = []
            for idx in range(16):
                b = tk.Button(self.gf, text='?', width=4, height=2, font=(FONT, 16, 'bold'), bg=BG2, fg=DIM, relief='flat', cursor='hand2', command=lambda i=idx: self._flip(i))
                b.grid(row=idx // 4, column=idx % 4, padx=4, pady=4)
                self.btns.append(b)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=6)
            self._button(row, 'Mezclar de nuevo', self._reset, ACC2)
            self._button(row, 'Cobrar y salir', self.close, ACC)
            self._reset()
            self.win.focus_force()

        def _reset(self):
            self.cards = self.ICONS * 2
            random.shuffle(self.cards)
            self.matched = set()
            self.open_pair = []
            self.locked = False
            for b in self.btns:
                b.config(text='?', bg=BG2, fg=DIM)
            self.lbl.config(text=f'Parejas: 0/8 · Partidas ganadas: {self.wins}', fg=FG)

        def _flip(self, idx):
            if self.locked or idx in self.matched or idx in self.open_pair:
                return
            self.btns[idx].config(text=self.cards[idx], bg='#1b3322', fg=ACC)
            self.open_pair.append(idx)
            if len(self.open_pair) == 2:
                a, b = self.open_pair
                if self.cards[a] == self.cards[b]:
                    self.matched.update((a, b))
                    self.open_pair.clear()
                    self.app.snd.play('nota2')
                    self.lbl.config(text=f'Parejas: {len(self.matched)//2}/8 · Ganadas: {self.wins}', fg=ACC)
                    if len(self.matched) == 16:
                        self.wins += 1
                        self.lbl.config(text=f'¡Tablero completado! Ganadas: {self.wins}', fg=ACC)
                        self.app.snd.play('reto')
                else:
                    self.locked = True
                    self.win.after(550, self._hide_pair)

        def _hide_pair(self):
            for i in self.open_pair:
                self.btns[i].config(text='?', bg=BG2, fg=DIM)
            self.open_pair.clear()
            self.locked = False

        def _closing(self):
            self._end('memoria', self.wins, 0)

    # 8. Snake Rex
    class SnakeRex(Base):
        def __init__(self, app, on_end):
            super().__init__(app, 'Snake Rex', 420, 470, on_end)
            self.best = 0
            self.job = None
            self._label(self.win, '🐍 SNAKE REX', ACC, 14, 'bold')
            self.lbl = self._label(self.win, 'Puntos: 0 · Usa flechas o WASD', FG, 10, 'bold')
            self.cv = tk.Canvas(self.win, width=360, height=320, bg='#050806', highlightthickness=1, highlightbackground='#1d3322')
            self.cv.pack(pady=6)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=6)
            self._button(row, 'Reiniciar', self._start, ACC2)
            self._button(row, 'Cobrar y salir', self.close, ACC)
            self.win.bind('<Key>', self._key)
            self._start()
            self.win.focus_force()

        def _start(self):
            if self.job:
                self.win.after_cancel(self.job)
            self.snake = [(9, 8), (8, 8), (7, 8)]
            self.dir = (1, 0)
            self.score = 0
            self.alive = True
            self._spawn_food()
            self._step()

        def _spawn_food(self):
            free = [(x, y) for x in range(18) for y in range(16) if (x, y) not in self.snake]
            self.food = random.choice(free) if free else (0, 0)

        def _key(self, e):
            dirs = {'Left': (-1, 0), 'Right': (1, 0), 'Up': (0, -1), 'Down': (0, 1), 'a': (-1, 0), 'd': (1, 0), 'w': (0, -1), 's': (0, 1)}
            nd = dirs.get(e.keysym) or dirs.get(e.keysym.lower())
            if nd and (nd[0] + self.dir[0] != 0 or nd[1] + self.dir[1] != 0):
                self.dir = nd

        def _step(self):
            if not self.alive:
                return
            hx, hy = self.snake[0][0] + self.dir[0], self.snake[0][1] + self.dir[1]
            if not (0 <= hx < 18 and 0 <= hy < 16) or (hx, hy) in self.snake:
                self.alive = False
                self.lbl.config(text=f'¡Choque! Puntos: {self.score} (Mejor: {self.best})', fg=RED)
                self.app.snd.play('nota1')
                return
            self.snake.insert(0, (hx, hy))
            if (hx, hy) == self.food:
                self.score += 10
                self.best = max(self.best, self.score)
                self.app.snd.play('nota2')
                self._spawn_food()
            else:
                self.snake.pop()
            self.cv.delete('all')
            fx, fy = self.food
            self.cv.create_rectangle(fx * 20 + 2, fy * 20 + 2, fx * 20 + 18, fy * 20 + 18, fill='#e4f7e7', outline='')
            for i, (sx, sy) in enumerate(self.snake):
                col = ACC if i == 0 else '#28a84d'
                self.cv.create_rectangle(sx * 20 + 1, sy * 20 + 1, sx * 20 + 19, sy * 20 + 19, fill=col, outline='#050806')
            self.lbl.config(text=f'Puntos: {self.score} · Récord sesión: {self.best}', fg=FG)
            self.job = self.win.after(130, self._step)

        def _closing(self):
            if self.job:
                try:
                    self.win.after_cancel(self.job)
                except Exception:
                    pass
            self._end('snake', self.best, 0)

    # 9. Blackjack 21
    class Blackjack21(Base):
        def __init__(self, app, on_end):
            super().__init__(app, 'Blackjack 21', 410, 350, on_end)
            self.wins = 0
            self._label(self.win, '🃏 BLACKJACK 21', ACC, 15, 'bold')
            self.ai_lbl = self._label(self.win, '', DIM, 11, 'normal')
            self.pl_lbl = self._label(self.win, '', FG, 12, 'bold')
            self.msg = self._label(self.win, '', ACC, 10, 'italic', wraplength=370)
            row = tk.Frame(self.win, bg=BG)
            row.pack(pady=10)
            self._button(row, 'Pedir carta', self._hit, ACC2)
            self._button(row, 'Plantarse', self._stand, BG2)
            self._button(row, 'Nueva mano', self._deal, BG2)
            self._button(row, 'Salir', self.close, ACC)
            self._deal()
            self.win.focus_force()

        @staticmethod
        def _draw_card():
            return random.choice((2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11))

        @staticmethod
        def _total(hand):
            tot = sum(hand)
            aces = hand.count(11)
            while tot > 21 and aces:
                tot -= 10
                aces -= 1
            return tot

        def _deal(self):
            self.player = [self._draw_card(), self._draw_card()]
            self.dealer = [self._draw_card(), self._draw_card()]
            self.done = False
            self.msg.config(text='¿Pides carta o te plantas?', fg=DIM)
            self._render(hide_dealer=True)

        def _render(self, hide_dealer=False):
            d_txt = f'{self.dealer[0]} + ?' if hide_dealer else f'{self.dealer} = {self._total(self.dealer)}'
            self.ai_lbl.config(text=f'Tamagtrex: {d_txt}')
            self.pl_lbl.config(text=f'Tu mano: {self.player} = {self._total(self.player)} · Ganadas: {self.wins}')

        def _hit(self):
            if self.done:
                return
            self.player.append(self._draw_card())
            self.app.snd.play('nota2')
            if self._total(self.player) > 21:
                self.done = True
                self.msg.config(text='Te pasaste de 21. Gana Tamagtrex.', fg=RED)
                self._render(hide_dealer=False)
            else:
                self._render(hide_dealer=True)

        def _stand(self):
            if self.done:
                return
            self.done = True
            while self._total(self.dealer) < 17:
                self.dealer.append(self._draw_card())
            pt, dt = self._total(self.player), self._total(self.dealer)
            if dt > 21 or pt > dt:
                self.wins += 1
                self.msg.config(text=f'¡Ganas la mano! ({pt} vs {dt})', fg=ACC)
                self.app.snd.play('reto')
            elif pt == dt:
                self.msg.config(text=f'Empate ({pt} vs {dt}).', fg=FG)
            else:
                self.msg.config(text=f'Gana Tamagtrex ({dt} vs {pt}).', fg=RED)
                self.app.snd.play('nota1')
            self._render(hide_dealer=False)

        def _closing(self):
            self._end('blackjack', self.wins, 0)

    # 10. Poker Jurasico (Clear, step-by-step 5-Card Draw)
    class PokerJurasico(Base):
        RANKS = '23456789TJQKA'
        RANK_LBL = {'T': '10', 'J': 'J', 'Q': 'Q', 'K': 'K', 'A': 'A'}
        SUITS = ('♠', '♥', '♦', '♣')
        HAND_NAMES = (
            'Carta Alta', 'Pareja', 'Doble Pareja', 'Trío', 'Escalera',
            'Color', 'Full House', 'Póker', 'Escalera de Color', 'Escalera Real',
        )

        def __init__(self, app, on_end):
            super().__init__(app, 'Póker Jurásico — Tamagtrex', 540, 520, on_end)
            self.wins = 0
            self.best_rank = 0
            self.deck = []
            self.player = []
            self.ai = []
            self.selected = [False] * 5
            self.phase = 'draw'
            self._label(self.win, '🂡 PÓKER JURÁSICO (5 CARTAS)', ACC, 14, 'bold')
            self.stat_lbl = self._label(self.win, 'Manos ganadas: 0 · Mejor jugada: -', FG, 10, 'normal')
            self.step_lbl = self._label(self.win, 'PASO 1/2: Haz clic en las cartas que quieras CAMBIAR', '#d4a359', 10, 'bold')

            self.ai_title = self._label(self.win, '🦖 Cartas de Tamagtrex (ocultas hasta el final):', DIM, 9, 'bold')
            af = tk.Frame(self.win, bg=BG)
            af.pack(pady=4)
            self.ai_cards = []
            for _ in range(5):
                lb = tk.Label(af, text='🂠\n?', font=(FONT, 11, 'bold'), width=7, height=3, bg='#0e1711', fg=DIM, relief='flat')
                lb.pack(side='left', padx=4)
                self.ai_cards.append(lb)

            self._label(self.win, '🧑 Tu mano (verde = se queda · amarillo = cambiar):', FG, 9, 'bold')
            cf = tk.Frame(self.win, bg=BG)
            cf.pack(pady=6)
            self.card_btns = []
            for i in range(5):
                b = tk.Button(cf, text='?', font=(FONT, 11, 'bold'), width=8, height=3, bg=BG2, fg=FG,
                              relief='flat', cursor='hand2', command=lambda x=i: self._toggle(x))
                b.pack(side='left', padx=4)
                self.card_btns.append(b)

            self.hand_lbl = self._label(self.win, '', ACC, 11, 'bold')
            self.msg = self._label(self.win, '', DIM, 9, 'italic')

            bf = tk.Frame(self.win, bg=BG)
            bf.pack(pady=8)
            self.draw_btn = tk.Button(bf, text='🔄 Cambiar elegidas y Jugar', font=(FONT, 9, 'bold'), bg=ACC, fg='#041208',
                                      relief='flat', padx=10, pady=6, cursor='hand2', command=self._draw_phase)
            self.draw_btn.pack(side='left', padx=4)
            self.show_btn = tk.Button(bf, text='✋ Quedarme como estoy', font=(FONT, 9, 'bold'), bg=ACC2, fg='#041208',
                                      relief='flat', padx=10, pady=6, cursor='hand2', command=self._showdown)
            self.show_btn.pack(side='left', padx=4)
            self.next_btn = tk.Button(bf, text='🂠 Repartir otra mano', font=(FONT, 9, 'bold'), bg=BG2, fg=FG,
                                      relief='flat', padx=10, pady=6, cursor='hand2', command=self._new_hand)
            self.next_btn.pack(side='left', padx=4)

            self._label(
                self.win,
                'Orden (de menor a mayor): Carta Alta < Pareja < Doble Pareja < Trío < Escalera < Color < Full < Póker < Escalera Color',
                DIM, 8, 'normal',
            )
            self._new_hand()

        @classmethod
        def _card_str(cls, c):
            r, s = c
            return f'{cls.RANK_LBL.get(r, r)}{s}'

        @classmethod
        def _eval_hand(cls, cards):
            vals = sorted((cls.RANKS.index(r) + 2 for r, _ in cards), reverse=True)
            suits = [s for _, s in cards]
            flush = len(set(suits)) == 1
            uniq = sorted(set(vals), reverse=True)
            straight = False
            high_s = 0
            if len(uniq) == 5:
                if uniq[0] - uniq[4] == 4:
                    straight, high_s = True, uniq[0]
                elif uniq == [14, 5, 4, 3, 2]:
                    straight, high_s = True, 5
            counts = {}
            for v in vals:
                counts[v] = counts.get(v, 0) + 1
            groups = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]), reverse=True)
            pat = [cnt for _, cnt in groups]
            tie = [v for v, _ in groups]
            if straight and flush:
                rank = 9 if high_s == 14 else 8
                return (rank, [high_s])
            if pat == [4, 1]:
                return (7, tie)
            if pat == [3, 2]:
                return (6, tie)
            if flush:
                return (5, vals)
            if straight:
                return (4, [high_s])
            if pat == [3, 1, 1]:
                return (3, tie)
            if pat == [2, 2, 1]:
                return (2, tie)
            if pat == [2, 1, 1, 1]:
                return (1, tie)
            return (0, vals)

        def _new_hand(self):
            self.deck = [(r, s) for r in self.RANKS for s in self.SUITS]
            random.shuffle(self.deck)
            self.player = [self.deck.pop() for _ in range(5)]
            self.ai = [self.deck.pop() for _ in range(5)]
            self.selected = [False] * 5
            self.phase = 'draw'
            self.step_lbl.config(text='PASO 1/2: Haz clic en las cartas que quieras CAMBIAR (o quédate como estás)', fg='#d4a359')
            self.ai_title.config(text='🦖 Cartas de Tamagtrex (ocultas hasta el duelo):', fg=DIM)
            for lb in self.ai_cards:
                lb.config(text='🂠\n?', bg='#0e1711', fg=DIM)
            self.msg.config(text='Consejo: si tienes pareja o trío, quédatelos y cambia el resto.', fg=DIM)
            self._render()

        def _toggle(self, idx):
            if self.phase != 'draw':
                return
            self.selected[idx] = not self.selected[idx]
            self.app.snd.play('nota1')
            self._render()

        def _draw_phase(self):
            if self.phase != 'draw':
                return
            for i in range(5):
                if self.selected[i] and self.deck:
                    self.player[i] = self.deck.pop()
            self.selected = [False] * 5
            ai_sc = self._eval_hand(self.ai)
            if ai_sc[0] < 4:
                vals = [c[0] for c in self.ai]
                for i in range(5):
                    r = self.ai[i][0]
                    if vals.count(r) == 1 and self.RANKS.index(r) < 9 and self.deck:
                        self.ai[i] = self.deck.pop()
            self.app.snd.play('nota2')
            self._showdown()

        def _showdown(self):
            if self.phase == 'done':
                return
            self.phase = 'done'
            ps = self._eval_hand(self.player)
            ais = self._eval_hand(self.ai)
            self.best_rank = max(self.best_rank, ps[0])
            self.step_lbl.config(text='PASO 2/2: ¡Duelo de manos resuelto! Pulsa "Repartir otra mano" para seguir.', fg=ACC)
            self.ai_title.config(text=f'🦖 Mano final de Tamagtrex: {self.HAND_NAMES[ais[0]]}', fg=FG)
            for i, c in enumerate(self.ai):
                red_suit = c[1] in ('♥', '♦')
                self.ai_cards[i].config(text=f'{self._card_str(c)}\nDINO', bg='#152419', fg='#ff6b6b' if red_suit else ACC)
            if ps > ais:
                self.wins += 1
                self.msg.config(text=f'🏆 ¡GANAS la mano con {self.HAND_NAMES[ps[0]]} frente a {self.HAND_NAMES[ais[0]]}!', fg=ACC)
                self.app.snd.play('reto')
            elif ps == ais:
                self.msg.config(text=f'🤝 Empate con {self.HAND_NAMES[ps[0]]}. Nadie suma punto.', fg=FG)
            else:
                self.msg.config(text=f'💀 Gana Tamagtrex con {self.HAND_NAMES[ais[0]]}. ¡Reparte otra mano!', fg=RED)
                self.app.snd.play('nota1')
            self._render()

        def _render(self):
            ps = self._eval_hand(self.player)
            self.stat_lbl.config(text=f'Manos ganadas: {self.wins} · Mejor jugada lograda: {self.HAND_NAMES[self.best_rank]}')
            self.hand_lbl.config(text=f'Tu jugada actual: {self.HAND_NAMES[ps[0]]}')
            n_sel = sum(1 for s in self.selected if s)
            for i, c in enumerate(self.player):
                r, s = c
                red_suit = s in ('♥', '♦')
                if self.phase == 'done':
                    bg_col = BG2
                    fg_col = '#ff6b6b' if red_suit else ACC
                    lbl = f'{self._card_str(c)}\nFINAL'
                elif self.selected[i]:
                    bg_col = '#3b2e12'
                    fg_col = '#ffd166'
                    lbl = f'{self._card_str(c)}\n🔄 CAMBIAR'
                else:
                    bg_col = '#162b1c'
                    fg_col = '#ff6b6b' if red_suit else ACC
                    lbl = f'{self._card_str(c)}\n✓ MANTENER'
                self.card_btns[i].config(text=lbl, bg=bg_col, fg=fg_col)
            if self.phase == 'draw':
                self.draw_btn.config(text=f'🔄 Cambiar ({n_sel}) y Jugar', bg=ACC if n_sel > 0 else '#284530')

        def _closing(self):
            self._end('poker', self.wins, self.best_rank)

    # 11. Quien es Quien Jurasico
    class QuienEsQuien(Base):
        CHARS = (
            {'name': 'Rex Rojo', 'emo': '🦖', 'gafas': False, 'sombrero': False, 'carnivoro': True, 'cuernos': False, 'frio': False},
            {'name': 'Tricera Oro', 'emo': '🦕', 'gafas': False, 'sombrero': True, 'carnivoro': False, 'cuernos': True, 'frio': False},
            {'name': 'Raptor Gafas', 'emo': '🦖', 'gafas': True, 'sombrero': False, 'carnivoro': True, 'cuernos': False, 'frio': True},
            {'name': 'Estego Sombrero', 'emo': '🦎', 'gafas': False, 'sombrero': True, 'carnivoro': False, 'cuernos': True, 'frio': True},
            {'name': 'Huevo Corona', 'emo': '🥚', 'gafas': False, 'sombrero': True, 'carnivoro': False, 'cuernos': False, 'frio': False},
            {'name': 'Spino Azul', 'emo': '🐊', 'gafas': True, 'sombrero': False, 'carnivoro': True, 'cuernos': True, 'frio': True},
            {'name': 'Bronto Chef', 'emo': '🦕', 'gafas': True, 'sombrero': True, 'carnivoro': False, 'cuernos': False, 'frio': True},
            {'name': 'Carno Púas', 'emo': '🐉', 'gafas': False, 'sombrero': False, 'carnivoro': True, 'cuernos': True, 'frio': False},
            {'name': 'Ptero Aviador', 'emo': '🦅', 'gafas': True, 'sombrero': True, 'carnivoro': True, 'cuernos': True, 'frio': False},
            {'name': 'Ankilo Casco', 'emo': '🐢', 'gafas': False, 'sombrero': True, 'carnivoro': False, 'cuernos': True, 'frio': True},
            {'name': 'Dino Bebé', 'emo': '🐣', 'gafas': False, 'sombrero': False, 'carnivoro': False, 'cuernos': False, 'frio': False},
            {'name': 'T-Rex Lupa', 'emo': '🦖', 'gafas': True, 'sombrero': False, 'carnivoro': True, 'cuernos': True, 'frio': False},
        )
        QUESTIONS = (
            ('gafas', '👓 ¿Lleva gafas?'),
            ('sombrero', '🎩 ¿Lleva sombrero/corona?'),
            ('carnivoro', '🥩 ¿Es carnívoro?'),
            ('cuernos', '🔱 ¿Tiene cuernos/crestas?'),
            ('frio', '💚 ¿Tonos verdes o azules?'),
        )

        def __init__(self, app, on_end):
            super().__init__(app, '¿Quién es Quién? Jurásico — Tamagtrex', 560, 560, on_end)
            self.wins = 0
            self.secret = None
            self.eliminated = set()
            self.asked = set()
            self.done = False
            self._label(self.win, '🕵 ¿QUIÉN ES QUIÉN? JURÁSICO', ACC, 14, 'bold')
            self.info_lbl = self._label(self.win, 'Haz preguntas para descartar sospechosos y luego haz clic para acusar.', FG, 9, 'normal')
            self.clue_lbl = self._label(self.win, '', ACC, 10, 'bold')

            qf = tk.Frame(self.win, bg=BG)
            qf.pack(pady=6)
            self.qbtns = {}
            for i, (tkey, ttxt) in enumerate(self.QUESTIONS):
                b = tk.Button(qf, text=ttxt, font=(FONT, 8, 'bold'), bg=BG2, fg=FG, relief='flat', padx=8, pady=4,
                              cursor='hand2', command=lambda k=tkey, t=ttxt: self._ask(k, t))
                b.grid(row=i // 3, column=i % 3, padx=4, pady=3, sticky='ew')
                self.qbtns[tkey] = b

            gf = tk.Frame(self.win, bg=BG)
            gf.pack(pady=8)
            self.cbtns = []
            for idx, ch in enumerate(self.CHARS):
                b = tk.Button(gf, text='', font=(FONT, 8, 'bold'), width=16, height=4, bg=BG2, fg=FG,
                              relief='flat', cursor='hand2', command=lambda i=idx: self._guess(i))
                b.grid(row=idx // 4, column=idx % 4, padx=4, pady=4)
                self.cbtns.append(b)

            self.msg = self._label(self.win, '', DIM, 9, 'italic')
            tk.Button(self.win, text='🔄 Nuevo Sospechoso', font=(FONT, 9, 'bold'), bg=ACC2, fg='#041208',
                      relief='flat', padx=12, pady=5, cursor='hand2', command=self._reset).pack(pady=6)
            self._reset()

        def _reset(self):
            self.secret = random.randrange(len(self.CHARS))
            self.eliminated = set()
            self.asked = set()
            self.done = False
            self.clue_lbl.config(text=f'Aciertos: {self.wins} · Preguntas restantes: 4')
            self.msg.config(text='Pregunta rasgos arriba o haz clic en un dino para acusar.', fg=DIM)
            for k, b in self.qbtns.items():
                b.config(bg=BG2, fg=FG)
            self._render()

        def _ask(self, key, label):
            if self.done or key in self.asked or len(self.asked) >= 4:
                return
            self.asked.add(key)
            ans = bool(self.CHARS[self.secret][key])
            for i, ch in enumerate(self.CHARS):
                if bool(ch[key]) != ans:
                    self.eliminated.add(i)
            self.app.snd.play('nota2')
            ans_txt = 'SÍ ✔' if ans else 'NO ✖'
            self.qbtns[key].config(bg='#1d3322', fg=ACC if ans else RED)
            self.clue_lbl.config(text=f'Aciertos: {self.wins} · Preguntas restantes: {4 - len(self.asked)}')
            self.msg.config(text=f'{label} → Tamagtrex dice: ¡{ans_txt}! Quedan {12 - len(self.eliminated)} sospechosos.', fg=ACC if ans else '#d4a359')
            self._render()

        def _guess(self, idx):
            if self.done or idx in self.eliminated:
                return
            self.done = True
            sec = self.CHARS[self.secret]
            if idx == self.secret:
                self.wins += 1
                self.app.snd.play('reto')
                self.msg.config(text=f'🎉 ¡CORRECTO! Era {sec["emo"]} {sec["name"]}. (+55 🪙 al salir)', fg=ACC)
            else:
                self.app.snd.play('susto')
                self.msg.config(text=f'❌ Fallaste: Tamagtrex ocultaba a {sec["emo"]} {sec["name"]}.', fg=RED)
            self._render()

        def _render(self):
            for i, ch in enumerate(self.CHARS):
                tags = []
                tags.append('👓' if ch['gafas'] else '·')
                tags.append('🎩' if ch['sombrero'] else '·')
                tags.append('🥩' if ch['carnivoro'] else '🌿')
                tags.append('🔱' if ch['cuernos'] else '·')
                tags.append('💚' if ch['frio'] else '🧡')
                if i in self.eliminated:
                    self.cbtns[i].config(text=f'✖ {ch["name"]}\n(Descartado)', bg='#0c110d', fg='#435e49')
                elif self.done and i == self.secret:
                    self.cbtns[i].config(text=f'★ {ch["emo"]} {ch["name"]}\n{" ".join(tags)}', bg='#1d4026', fg=ACC)
                else:
                    self.cbtns[i].config(text=f'{ch["emo"]} {ch["name"]}\n{" ".join(tags)}', bg=BG2, fg=FG)

        def _closing(self):
            self._end('quienesquien', self.wins, 0)

    # 12. Reto de Preguntas Retro Consolas (Quiz)
    class RetroQuiz(Base):
        BANK = (
            ('¿Qué consola lanzó Nintendo en Japón en 1983 con el nombre de Famicom?', ('NES', 'SNES', 'Nintendo 64', 'Master System'), 0, 'Famicom fue la versión japonesa de NES.'),
            ('¿Cuántos bits tenía el procesador principal de Super Nintendo (SNES)?', ('8 bits', '16 bits', '32 bits', '64 bits'), 1, 'La SNES lideró la generación de 16 bits.'),
            ('¿Qué mascota protagonizó el gran debut de Sega Mega Drive / Genesis en 1991?', ('Alex Kidd', 'Sonic the Hedgehog', 'Crash Bandicoot', 'Spyro'), 1, 'Sonic nació en 1991 para competir contra Mario.'),
            ('¿Qué consola portátil de 1989 incluía Tetris de serie en la mayoría de packs?', ('Game Gear', 'Atari Lynx', 'Game Boy', 'Neo Geo Pocket'), 2, 'La Game Boy original monocroma arrasó con Tetris.'),
            ('¿Qué consola de Sony debutó en Europa en 1995 usando discos CD-ROM?', ('PlayStation (PS1)', 'PS2', 'PSP', 'Sega Saturn'), 0, 'PS1 revolucionó los juegos 3D en CD.'),
            ('¿Qué juego revolucionó los mundos 3D junto al mando analógico de Nintendo 64?', ('Super Mario 64', 'Sonic Adventure', 'Metal Gear Solid', 'Final Fantasy VII'), 0, 'Super Mario 64 fue el estándar de cámaras y plataformas 3D.'),
            ('¿En qué consola de Sega se lanzó originalmente «Shenmue» y tenía pantalla en la tarjeta VMU?', ('Sega Saturn', 'Mega Drive', 'Sega Dreamcast', 'Game Gear'), 2, 'La Dreamcast introdujo la inolvidable VMU en el mando.'),
            ('¿Cómo se llama el villano clásico con mostacho que secuestra a la Princesa Peach?', ('Wario', 'Bowser', 'Ganondorf', 'Dr. Eggman'), 1, 'Bowser, Rey de los Koopas.'),
            ('¿Qué consola arcade doméstica de SNK era famosa por sus enormes cartuchos de 330 Mega?', ('Neo Geo AES', 'PC Engine', '3DO', 'Atari Jaguar'), 0, 'La Neo Geo AES llevaba la recreativa literal al salón.'),
            ('¿Qué heroína espacial protagoniza la saga «Metroid» de NES y Super Nintendo?', ('Samus Aran', 'Lara Croft', 'Chun-Li', 'Jill Valentine'), 0, 'Samus Aran debutó en NES en 1986.'),
            ('¿En qué año llegó «Pokémon Rojo y Azul» a Europa para Game Boy?', ('1994', '1999', '2004', '1989'), 1, 'En Japón salió en 1996 y en Europa en octubre de 1999.'),
            ('¿Qué famoso título de SNES creó Squaresoft combinando viajes en el tiempo y Akira Toriyama?', ('Secret of Mana', 'Chrono Trigger', 'EarthBound', 'Illusion of Time'), 1, 'Chrono Trigger (1995) sigue considerado una obra maestra.'),
            ('¿Qué consola clásica de 1977 popularizó los cartuchos intercambiables con mandos de joystick?', ('Atari 2600', 'ColecoVision', 'NES', 'Commodore Amiga'), 0, 'La Atari 2600 (VCS) llevó los videojuegos a millones de hogares.'),
            ('¿Qué saga de Konami obliga a infiltrarse en Shadow Moses en PlayStation 1?', ('Silent Hill', 'Castlevania', 'Metal Gear Solid', 'Resident Evil'), 2, 'Solid Snake protagonizó Metal Gear Solid en 1998.'),
            ('¿Qué chip gráfico especial montaban cartuchos de SNES como «Star Fox»?', ('Super FX', 'Mode 8', 'Emotion Engine', 'Blast Processing'), 0, 'El chip Super FX permitía polígonos 3D en SNES.'),
            ('¿Cuál era la consola portátil a color de Sega en 1990 que usaba 6 pilas AA?', ('Game Gear', 'Nomad', 'Lynx', 'WonderSwan'), 0, 'La Game Gear tenía pantalla retroiluminada a color.'),
            ('¿Quién compuso los temas clásicos de Super Mario Bros. y The Legend of Zelda?', ('Nobuo Uematsu', 'Koji Kondo', 'Yoko Shimomura', 'Junichi Masuda'), 1, 'El maestro Koji Kondo.'),
            ('¿Qué clásico de Capcom popularizó los combos y los 6 botones de puño/patada en recreativas?', ('Mortal Kombat', 'Fatal Fury', 'Street Fighter II', 'Tekken'), 2, 'Street Fighter II (1991) definió la lucha 2D.'),
            ('¿Qué estudio británico desarrolló la trilogía «Donkey Kong Country» en SNES?', ('Rare', 'Naughty Dog', 'Capcom', 'Treasure'), 0, 'Rare creó gráficos pre-renderizados inolvidables.'),
            ('¿Qué portátil de Nintendo salió en 2001 con arquitectura de 32 bits sin retroiluminación inicial?', ('Nintendo DS', 'Game Boy Color', 'Game Boy Advance', 'Game Boy Micro'), 2, 'La GBA original fue sucedida por GBA SP con luz.'),
            ('¿Qué juego de PS1 empezaba en la mansión Spencer con zombis y hierbas curativas?', ('Dino Crisis', 'Silent Hill', 'Resident Evil', 'Parasite Eve'), 2, 'Resident Evil (1996) acuñó el Survival Horror.'),
            ('¿Cuál fue la primera consola de Nintendo que utilizó mini-discos ópticos en lugar de cartuchos?', ('Nintendo 64', 'Nintendo GameCube', 'Wii', 'Virtual Boy'), 1, 'GameCube (2001) usó discos ópticos de 8 cm.'),
            ('¿Qué código mítico (Arriba, Arriba, Abajo, Abajo...) nació en los juegos de Konami?', ('Código Konami', 'Game Genie', 'God Mode', 'Debug Key'), 0, '¡El legendario Código Konami (Contra, Gradius...)!'),
            ('¿Qué dino verde montaba Mario debutando en Super Mario World (1990)?', ('Spyro', 'Yoshi', 'Barney', 'Rex'), 1, 'Yoshi debutó en SNES en 1990.'),
        )

        def __init__(self, app, on_end):
            super().__init__(app, 'Reto Retro Consolas — Tamagtrex', 560, 440, on_end)
            self.total_hits = 0
            self.round_hits = 0
            self.qs = []
            self.qi = 0
            self.locked = False
            self._label(self.win, '🕹 RETO RETRO CONSOLAS (QUIZ)', ACC, 14, 'bold')
            self.stat_lbl = self._label(self.win, '', FG, 10, 'normal')
            self.q_lbl = tk.Label(self.win, text='', font=(FONT, 11, 'bold'), bg=BG2, fg=FG,
                                  wraplength=500, justify='center', padx=14, pady=12)
            self.q_lbl.pack(fill='x', padx=18, pady=10)
            self.opt_btns = []
            for i in range(4):
                b = tk.Button(self.win, text='', font=(FONT, 10, 'bold'), bg=BG2, fg=FG, relief='flat',
                              pady=7, cursor='hand2', command=lambda idx=i: self._answer(idx))
                b.pack(fill='x', padx=28, pady=4)
                self.opt_btns.append(b)
            self.msg = self._label(self.win, '', DIM, 9, 'italic')
            self.next_btn = tk.Button(self.win, text='▶ Siguiente / Nueva Ronda', font=(FONT, 10, 'bold'), bg=ACC2, fg='#041208',
                                      relief='flat', padx=14, pady=6, cursor='hand2', command=self._next)
            self.next_btn.pack(pady=8)
            self._start_round()

        def _start_round(self):
            self.qs = random.sample(self.BANK, min(10, len(self.BANK)))
            self.qi = 0
            self.round_hits = 0
            self._show_q()

        def _show_q(self):
            self.locked = False
            q, opts, _, _ = self.qs[self.qi]
            self.stat_lbl.config(text=f'Pregunta {self.qi + 1} / {len(self.qs)} · Aciertos ronda: {self.round_hits} · Total: {self.total_hits}')
            self.q_lbl.config(text=q)
            self.msg.config(text='Elige la respuesta correcta sobre consolas o juegos retro.', fg=DIM)
            for i, b in enumerate(self.opt_btns):
                b.config(text=f'{chr(65 + i)})  {opts[i]}', bg=BG2, fg=FG)
            self.next_btn.config(text='▶ Siguiente pregunta')

        def _answer(self, idx):
            if self.locked:
                return
            self.locked = True
            _, opts, corr, info_txt = self.qs[self.qi]
            if idx == corr:
                self.round_hits += 1
                self.total_hits += 1
                self.opt_btns[idx].config(bg='#1d4026', fg=ACC)
                self.msg.config(text=f'✔ ¡CORRECTO! {info_txt}', fg=ACC)
                self.app.snd.play('reto')
            else:
                self.opt_btns[idx].config(bg='#3d1818', fg=RED)
                self.opt_btns[corr].config(bg='#1d4026', fg=ACC)
                self.msg.config(text=f'✖ Era {opts[corr]}. {info_txt}', fg=RED)
                self.app.snd.play('nota1')
            self.stat_lbl.config(text=f'Pregunta {self.qi + 1} / {len(self.qs)} · Aciertos ronda: {self.round_hits} · Total: {self.total_hits}')
            if self.qi + 1 >= len(self.qs):
                self.next_btn.config(text='🔄 Nueva ronda de 10 preguntas')

        def _next(self):
            if self.qi + 1 < len(self.qs):
                self.qi += 1
                self._show_q()
            else:
                self._start_round()

        def _closing(self):
            self._end('retroquiz', self.total_hits, 0)

    return {
        'tresenraya': TresEnRaya,
        'ppt': PiedraPapelTijera,
        'g2048': Juego2048,
        'buscaminas': Buscaminas,
        'adivina': AdivinaNumero,
        'reflejos': CazaMeteoros,
        'memoria': MemoriaJurasica,
        'snake': SnakeRex,
        'blackjack': Blackjack21,
        'poker': PokerJurasico,
        'quienesquien': QuienEsQuien,
        'retroquiz': RetroQuiz,
    }
