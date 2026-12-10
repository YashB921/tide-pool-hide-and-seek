
import tkinter as tk
from tkinter import messagebox

# Tidepool Hide-and-Seek Game

class TidepoolGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Tidepool Hide-and-Seek")
        self.root.geometry("950x680")
        self.root.configure(bg="#e7f6f7")
        self.root.resizable(False, False)

        self.found = 0
        self.total_creatures = 5
        self.revealed = set()

        self.rocks = [
            (110, 280, 220, 365),
            (300, 240, 410, 330),
            (500, 300, 615, 390),
            (700, 245, 815, 335),
            (170, 420, 285, 500),
            (390, 420, 510, 500),
            (620, 420, 740, 500),
            (800, 410, 900, 490)
        ]

        self.creatures = ["🦀", "🐚", "⭐", "🐙", "🐟", None, None, None]

        self.create_header()
        self.create_canvas()
        self.create_footer()
        self.draw_scene()

    def create_header(self):
        header = tk.Frame(self.root, bg="#e7f6f7")
        header.pack(fill="x", pady=12)

        title = tk.Label(
            header,
            text="🌊 Tidepool Hide-and-Seek",
            font=("Arial", 24, "bold"),
            bg="#e7f6f7",
            fg="#075985"
        )
        title.pack()

        subtitle = tk.Label(
            header,
            text="Discover the little creatures hiding behind the rocks!",
            font=("Arial", 12),
            bg="#e7f6f7",
            fg="#356879"
        )
        subtitle.pack(pady=5)

    def create_canvas(self):
        self.canvas = tk.Canvas(
            self.root,
            width=900,
            height=480,
            bg="#8bd3df",
            highlightthickness=3,
            highlightbackground="#287b91"
        )
        self.canvas.pack(pady=5)

    def create_footer(self):
        footer = tk.Frame(self.root, bg="#e7f6f7")
        footer.pack(fill="x", pady=10)

        self.counter_label = tk.Label(
            footer,
            text="Creatures Found: 0 / 5",
            font=("Arial", 16, "bold"),
            bg="#e7f6f7",
            fg="#075985"
        )
        self.counter_label.pack()

        self.message_label = tk.Label(
            footer,
            text="Click on a rock to discover what is hiding!",
            font=("Arial", 11),
            bg="#e7f6f7",
            fg="#356879"
        )
        self.message_label.pack(pady=5)

        reset_button = tk.Button(
            footer,
            text="🔄 Reset Game",
            font=("Arial", 11, "bold"),
            bg="#0284c7",
            fg="white",
            activebackground="#0369a1",
            activeforeground="white",
            command=self.reset_game,
            padx=18,
            pady=7,
            relief="flat",
            cursor="hand2"
        )
        reset_button.pack(pady=5)

    def draw_scene(self):
        self.canvas.delete("all")

        # Water background
        self.canvas.create_rectangle(
            0, 0, 900, 480,
            fill="#8bd3df", outline=""
        )

        # Water surface
        self.canvas.create_oval(
            -50, -40, 950, 90,
            fill="#b5edf0", outline=""
        )

        # Sandy tidepool floor
        self.canvas.create_rectangle(
            0, 350, 900, 480,
            fill="#e8d4a6", outline=""
        )

        # Water ripples
        for x in range(40, 900, 130):
            self.canvas.create_arc(
                x, 80, x + 90, 120,
                start=0, extent=180,
                style="arc", outline="#e0ffff", width=3
            )

        # Seaweed
        for x in [45, 850]:
            self.canvas.create_line(
                x, 420, x - 15, 350, x + 5, 300,
                fill="#23834b", width=7, smooth=True
            )
            self.canvas.create_line(
                x + 10, 420, x + 30, 355, x + 15, 320,
                fill="#31965a", width=6, smooth=True
            )

        # Bubbles
        for x, y in [(80, 160), (250, 120), (460, 170),
                     (650, 115), (820, 165), (550, 220)]:
            self.canvas.create_oval(
                x, y, x + 17, y + 17,
                outline="white", width=2
            )

        # Draw creatures behind rocks
        for i, (x1, y1, x2, y2) in enumerate(self.rocks):
            if self.creatures[i]:
                self.canvas.create_text(
                    (x1 + x2) // 2,
                    (y1 + y2) // 2,
                    text=self.creatures[i],
                    font=("Arial", 36),
                    tags=(f"creature_{i}",)
                )

        # Draw clickable rocks over creatures
        for i, (x1, y1, x2, y2) in enumerate(self.rocks):
            tag = f"rock_{i}"

            self.canvas.create_oval(
                x1, y1, x2, y2,
                fill="#647b83",
                outline="#425a64",
                width=3,
                tags=(tag,)
            )

            self.canvas.create_oval(
                x1 + 18, y1 + 12,
                x1 + 45, y1 + 30,
                fill="#9aadb1",
                outline="",
                tags=(tag,)
            )

            self.canvas.create_text(
                (x1 + x2) // 2,
                (y1 + y2) // 2,
                text="?",
                font=("Arial", 22, "bold"),
                fill="white",
                tags=(tag,)
            )

            self.canvas.tag_bind(
                tag,
                "<Button-1>",
                lambda event, index=i: self.reveal_creature(index)
            )

        # Instruction
        self.canvas.create_text(
            450, 30,
            text="CLICK THE ROCKS TO FIND SEA CREATURES!",
            font=("Arial", 13, "bold"),
            fill="#075985"
        )

    def reveal_creature(self, index):
        if index in self.revealed:
            self.message_label.config(
                text="You already checked this rock!"
            )
            return

        self.revealed.add(index)

        # Remove the rock to reveal what is underneath
        self.canvas.itemconfigure(
            f"rock_{index}",
            state="hidden"
        )

        creature = self.creatures[index]

        if creature:
            self.found += 1
            self.message_label.config(
                text=f"Wonderful! You discovered {creature}!"
            )
        else:
            self.message_label.config(
                text="Only sand and bubbles here! Try another rock."
            )

        self.counter_label.config(
            text=f"Creatures Found: {self.found} / {self.total_creatures}"
        )

        if self.found == self.total_creatures:
            self.message_label.config(
                text="🎉 Amazing! You found all five sea creatures!"
            )
            messagebox.showinfo(
                "Congratulations!",
                "You discovered all five hidden tidepool creatures!"
            )

    def reset_game(self):
        self.found = 0
        self.revealed.clear()

        self.counter_label.config(
            text="Creatures Found: 0 / 5"
        )

        self.message_label.config(
            text="Click on a rock to discover what is hiding!"
        )

        self.draw_scene()


if __name__ == "__main__":
    root = tk.Tk()
    game = TidepoolGame(root)
    root.mainloop()
