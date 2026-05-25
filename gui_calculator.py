import tkinter as tk


def button_click(value):
    current_text = display_var.get()

    if current_text == "0" or current_text == "错误":
        display_var.set(value)
    else:
        display_var.set(current_text + value)


def clear_display():
    display_var.set("0")


def delete_last():
    current_text = display_var.get()

    if len(current_text) <= 1 or current_text == "错误":
        display_var.set("0")
    else:
        display_var.set(current_text[:-1])


def calculate_result():
    expression = display_var.get()
    expression = expression.replace("x", "*").replace("÷", "/")

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        display_var.set(str(result))
    except Exception:
        display_var.set("错误")


window = tk.Tk()
window.title("Python 计算器")
window.geometry("320x430")
window.resizable(False, False)

display_var = tk.StringVar(value="0")

display = tk.Entry(
    window,
    textvariable=display_var,
    font=("Microsoft YaHei", 26),
    justify="right",
    bd=8,
    relief="ridge",
)
display.pack(fill="both", padx=12, pady=12, ipady=12)

buttons_frame = tk.Frame(window)
buttons_frame.pack(fill="both", expand=True, padx=12, pady=8)

buttons = [
    ["C", "DEL", "÷", "x"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "(", ")"],
]

for row_index, row in enumerate(buttons):
    buttons_frame.rowconfigure(row_index, weight=1)

    for column_index, text in enumerate(row):
        buttons_frame.columnconfigure(column_index, weight=1)

        if text == "C":
            command = clear_display
        elif text == "DEL":
            command = delete_last
        elif text == "=":
            command = calculate_result
        else:
            command = lambda value=text: button_click(value)

        button = tk.Button(
            buttons_frame,
            text=text,
            font=("Microsoft YaHei", 18),
            command=command,
        )
        button.grid(
            row=row_index,
            column=column_index,
            sticky="nsew",
            padx=4,
            pady=4,
        )

window.mainloop()
