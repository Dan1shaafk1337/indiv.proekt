import tkinter as tk

WINDOW_TITLE = "Шашки"
CELL_SIZE = 70
BOARD_SIZE = 8
MARGIN = 20

BG_COLOR = "#EFEAE0"


def main():
    window = tk.Tk()
    window.title(WINDOW_TITLE)
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)

    canvas_width = CELL_SIZE * BOARD_SIZE + MARGIN * 2
    canvas_height = CELL_SIZE * BOARD_SIZE + MARGIN * 2
    canvas = tk.Canvas(
        window,
        width=canvas_width,
        height=canvas_height,
        bg=BG_COLOR,
        highlightthickness=0
    )
    canvas.pack(padx=10, pady=10)

    # тут позже будет доска и шашки
    canvas.create_text(
        canvas_width // 2,
        canvas_height // 2,
        text="Шашки\n(пока только каркас проекта)",
        font=("Arial", 16),
        fill="#444444"
    )

    window.mainloop()


if __name__ == "__main__":
    main()
