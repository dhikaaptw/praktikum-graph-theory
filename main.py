import random
import tkinter as tk
from tkinter import font, messagebox, ttk

from lis import EXAMPLE, MAX_NODES, Node, build_tree, parse_input, solve_lis


HINT = "Pisahkan angka dengan spasi atau koma."


class Application:
    def __init__(self, root):
        self.root = root
        self.output = None
        self.result = None
        root.title("Input LIS")
        root.configure(bg="white", padx=18, pady=16)
        root.minsize(410, 226)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(1, weight=1)

        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure(".", background="white", foreground="black", font=("Helvetica", -14))
        style.configure("TButton", padding=(8, 5), width=0, background="#f6f6f6",
                        bordercolor="#aaa", lightcolor="white", darkcolor="#eee")
        style.map("TButton", background=[("pressed", "#ccc"), ("active", "#e8e8e8")],
                  bordercolor=[("focus", "black")], foreground=[("disabled", "#888")])
        style.configure("TScrollbar", background="#ddd", troughcolor="#f6f6f6",
                        arrowcolor="#444", bordercolor="#eee", arrowsize=12)

        ttk.Label(root, text="Masukkan deret angka", font=("Helvetica", -16, "bold")).grid(
            row=0, column=0, sticky="w", pady=(0, 8))
        self.entry = tk.Text(root, width=42, height=4, wrap="word", undo=True,
                             font=("Menlo", -15), bg="white", fg="black",
                             insertbackground="black", padx=7, pady=6,
                             selectbackground="#333", selectforeground="white",
                             relief="flat", highlightthickness=1,
                             highlightbackground="#999", highlightcolor="black")
        self.entry.grid(row=1, column=0, sticky="nsew")
        self.entry.bind("<Return>", self.calculate)
        self.entry.bind("<KP_Enter>", self.calculate)
        self.entry.bind("<Escape>", lambda e: self.load(""))
        self.entry.bind("<Command-a>", self.select_input)
        self.entry.bind("<Control-a>", self.select_input)
        self.entry.bind("<<Modified>>", self.edited)
        self.hint = ttk.Label(root, text=HINT, foreground="#555", font=("Helvetica", -13),
                              wraplength=365)
        self.hint.grid(row=2, column=0, sticky="w", pady=(6, 12))

        buttons = ttk.Frame(root)
        buttons.grid(row=3, column=0, sticky="ew")
        ttk.Button(buttons, text="Contoh", command=lambda: self.load(EXAMPLE)).pack(side="left")
        ttk.Button(buttons, text="Acak", command=self.randomize).pack(side="left", padx=6)
        ttk.Button(buttons, text="Kosongkan", command=lambda: self.load("")).pack(side="left")
        ttk.Button(buttons, text="Hitung", command=self.calculate).pack(side="right")
        self.load(EXAMPLE)
        root.after_idle(self.select_input)

    def select_input(self, event=None):
        self.entry.focus_set()
        self.entry.tag_add("sel", "1.0", "end-1c")
        self.entry.mark_set("insert", "end-1c")
        return "break"

    def load(self, text):
        self.entry.delete("1.0", "end")
        self.entry.insert("1.0", text)
        self.select_input()
        return "break"

    def randomize(self):
        self.load(" ".join(str(random.randrange(20)) for _ in range(8)))

    def edited(self, event):
        if self.entry.edit_modified():
            self.hint.config(text=HINT, foreground="#555")
            self.entry.edit_modified(False)

    def calculate(self, event=None):
        try:
            values = parse_input(self.entry.get("1.0", "end-1c"))
        except ValueError as error:
            self.hint.config(text=str(error), foreground="black")
            self.entry.focus_set()
            return "break"

        self.result = solve_lis(values)
        self.nodes = build_tree(values)
        if self.output is None:
            self.make_output()
        self.original.set("Deret: " + ", ".join(map(str, values)))
        state = "normal" if self.result.total > 1 else "disabled"
        self.prev.config(state=state)
        self.next.config(state=state)
        self.zoom = 1.0
        self.reset.config(text="100%")
        self.show_path(0)
        self.output.deiconify()
        self.output.lift()
        self.canvas.focus_set()
        return "break"

    def return_to_input(self, event=None):
        self.output.withdraw()
        self.root.deiconify()
        self.root.lift()
        self.select_input()

    def make_output(self):
        win = self.output = tk.Toplevel(self.root)
        win.title("Hasil LIS")
        width = min(1120, win.winfo_screenwidth() - 80)
        height = min(600, win.winfo_screenheight() - 110)
        win.geometry(f"{width}x{height}")
        win.minsize(680, 420)
        win.configure(bg="white", padx=16, pady=12)
        win.protocol("WM_DELETE_WINDOW", self.return_to_input)
        win.bind("<Escape>", self.return_to_input)

        result = ttk.Frame(win)
        result.pack(fill="x", pady=(0, 10))
        result.columnconfigure(0, weight=1)
        self.original = tk.StringVar()
        self.sequence = tk.StringVar()
        self.positions = tk.StringVar()
        for row, var in enumerate((self.original, self.sequence, self.positions)):
            field = tk.Entry(result, textvariable=var, width=1, state="readonly",
                             font=("Helvetica", -17, "bold") if row == 1 else ("Helvetica", -14),
                             relief="flat", highlightthickness=0, readonlybackground="white",
                             fg="black" if row == 1 else "#444", selectbackground="#333",
                             selectforeground="white")
            field.grid(row=row, column=0, sticky="ew", padx=(0, 14), pady=1)
        self.pager = ttk.Frame(result)
        self.pager.grid(row=0, column=1, rowspan=3, sticky="e")
        self.prev = ttk.Button(self.pager, text="←", command=lambda: self.move(-1))
        self.prev.pack(side="left")
        self.page = ttk.Label(self.pager)
        self.page.pack(side="left", padx=10)
        self.page.bind("<Button-1>", self.show_details)
        self.next = ttk.Button(self.pager, text="→", command=lambda: self.move(1))
        self.next.pack(side="left")
        self.make_canvas()

    def make_canvas(self):
        bottom = ttk.Frame(self.output)
        bottom.pack(side="bottom", fill="x", pady=(8, 0))
        ttk.Button(bottom, text="+", command=lambda: self.scale(.2)).pack(side="right")
        self.reset = ttk.Button(bottom, text="100%", command=lambda: self.scale(0))
        self.reset.pack(side="right", padx=3)
        ttk.Button(bottom, text="−", command=lambda: self.scale(-.2)).pack(side="right")
        self.copy_button = ttk.Button(bottom, text="Salin hasil", command=self.copy)
        self.copy_button.pack(side="right", padx=10)
        ttk.Button(bottom, text="Ubah angka", command=self.return_to_input).pack(side="left", padx=(0, 10))
        self.status = ttk.Label(bottom, font=("Helvetica", -13), foreground="#444", width=1)
        self.status.pack(side="left", fill="x", expand=True)

        area = ttk.Frame(self.output)
        area.pack(fill="both", expand=True)
        area.columnconfigure(0, weight=1)
        area.rowconfigure(0, weight=1)
        self.canvas = tk.Canvas(area, bg="white", highlightthickness=1,
                                highlightbackground="#bbb", highlightcolor="#555", takefocus=True)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        bar_x = ttk.Scrollbar(area, orient="horizontal", command=self.canvas.xview)
        bar_y = ttk.Scrollbar(area, orient="vertical", command=self.canvas.yview)
        bar_x.grid(row=1, column=0, sticky="ew")
        bar_y.grid(row=0, column=1, sticky="ns")
        self.canvas.config(xscrollcommand=bar_x.set, yscrollcommand=bar_y.set)
        self.canvas.bind("<Configure>", lambda e: self.draw())
        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(-e.delta, "units"))
        self.canvas.bind("<Shift-MouseWheel>", lambda e: self.canvas.xview_scroll(-e.delta, "units"))
        self.canvas.bind("<Left>", lambda e: self.move(-1))
        self.canvas.bind("<Right>", lambda e: self.move(1))
        self.canvas.bind("<Button-1>", self.select_node)
        self.canvas.tag_bind("vertex", "<Motion>", self.hover)
        self.canvas.tag_bind("vertex", "<Leave>", self.leave)

    def move(self, step):
        if self.result:
            self.show_path((self.rank + step) % self.result.total)

    def show_path(self, rank):
        self.rank = rank
        self.path = self.result.path_at(rank)
        numbers = " → ".join(str(self.result.values[i]) for i in self.path)
        self.sequence.set(f"LIS: {numbers}")
        self.positions.set(f"Panjang: {self.result.longest}      Posisi asal: " +
                           ", ".join(str(i + 1) for i in self.path))
        page = f"Jalur {rank + 1} dari {self.result.total}"
        self.page.config(text=page if len(page) < 25 else "Lihat nomor jalur", cursor="hand2")
        if self.nodes is None:
            self.info = f"Lebih dari {MAX_NODES} simpul. Hanya jalur terpilih yang digambar."
        else:
            self.info = "Klik simpul terbawah untuk memilih jalur."
        self.status.config(text=self.info)
        self.draw()

    def scale(self, step):
        self.zoom = max(.4, min(2, round(self.zoom + step, 1))) if step else 1.0
        self.reset.config(text=f"{self.zoom:.0%}")
        self.draw()

    def show_details(self, event):
        if self.result:
            messagebox.showinfo("Jalur terpanjang",
                                f"Nomor jalur\n{self.rank + 1}\n\nJumlah jalur\n{self.result.total}",
                                parent=self.output)

    def copy(self):
        if not self.result:
            return
        text = (f"{self.original.get()}\n"
                f"Jalur {self.rank + 1} dari {self.result.total}\n{self.sequence.get()}\n{self.positions.get()}")
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.status.config(text="Hasil jalur terpilih sudah disalin.")

    def draw(self):
        if not self.result:
            return
        canvas = self.canvas
        canvas.delete("all")
        nodes = self.nodes
        if nodes is None:
            nodes = [Node(-1, -1, 0, 0)]
            nodes.extend(Node(i, depth - 1, depth, 0) for depth, i in enumerate(self.path, 1))

        cols = max(node.column for node in nodes) + 1
        visible = canvas.winfo_width()
        longest_label = max(len(str(v)) for v in self.result.values)
        cell = max(39, longest_label * 9 + 22)
        fit_x = (visible - 44) / (cols * cell)
        fit_y = (canvas.winfo_height() - 4) / (68 * (self.result.longest + 1))
        base = max(.80, min(1.0, fit_x, fit_y))
        scale = base * self.zoom
        step = cell * scale
        gap = min(88, max(68, (canvas.winfo_height() - 8) / (self.result.longest + 1))) * scale
        radius = 15 * scale
        self.node_font = font.Font(family="Helvetica", size=-max(6, round(13 * scale)), weight="bold")
        width = max(visible - 2, cols * step + 40)
        height = gap * (self.result.longest + 1)
        canvas.configure(scrollregion=(0, 0, width, height))

        self.points = []
        canvas.config(cursor="")
        active = []
        focus_x = width / 2
        for node in nodes:
            x = (node.column - (cols - 1) / 2) * step + width / 2
            y = (node.depth + .5) * gap
            self.points.append((x, y))
            selected = node.depth == 0 or (
                active[node.parent] and node.index == self.path[node.depth - 1]
            )
            active.append(selected)
            if node.depth == 0:
                continue
            if selected and node.depth == 1:
                focus_x = x
            px, py = self.points[node.parent]
            canvas.create_line(px, py + radius, x, y - radius,
                               width=max(1, (3.5 if selected else 1.4) * scale),
                               fill="black" if selected else "#999",
                               tags="highlight" if selected else "edge")
        canvas.tag_raise("highlight")

        self.choices = {}
        self.indices = {}
        for number, node in enumerate(nodes):
            x, y = self.points[number]
            root = node.depth == 0
            title = "Akar" if root else str(self.result.values[node.index])
            half = max(radius, self.node_font.measure(title) / 2 + 6 * scale)
            color = "black" if active[number] else "white"
            outline = "black" if active[number] else "#555"
            tags = (f"node{number}", "vertex")
            self.indices[tags[0]] = node.index
            if self.nodes and node.depth == self.result.longest:
                self.choices[tags[0]] = len(self.choices)
            canvas.create_oval(x-half, y-radius, x+half, y+radius, fill=color,
                               width=max(1, (3 if active[number] else 1.3) * scale),
                               outline=outline, tags=tags)
            canvas.create_text(x, y, text=title, font=self.node_font,
                               fill="white" if active[number] else "black", tags=tags)

        canvas.xview_moveto((focus_x - visible / 2) / width)
        canvas.yview_moveto(0)

    def hover(self, event):
        tags = self.canvas.gettags("current")
        if not tags or tags[0] not in self.indices:
            return
        index = self.indices[tags[0]]
        if index < 0:
            info = "Akar tidak dihitung dalam panjang LIS."
        else:
            info = (f"Posisi {index + 1}    Nilai {self.result.values[index]}    "
                    f"Panjang dari sini: {self.result.lengths[index]}")
        if tags[0] in self.choices:
            self.canvas.config(cursor="hand2")
            info += f"    Klik untuk memilih jalur {self.choices[tags[0]] + 1}"
        self.status.config(text=info)

    def leave(self, event):
        self.canvas.config(cursor="")
        if self.result:
            self.status.config(text=self.info)

    def select_node(self, event):
        self.canvas.focus_set()
        tags = self.canvas.gettags("current")
        if tags and tags[0] in self.choices:
            self.show_path(self.choices[tags[0]])


if __name__ == "__main__":
    window = tk.Tk()
    app = Application(window)
    window.mainloop()
