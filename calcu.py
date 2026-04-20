import tkinter

button_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "V", "="]
]

right_symbols = ["/", "x", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

# colors
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

# window
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
frame.pack()

label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 30),
    background=color_black,
    foreground=color_white,
    anchor="e"
)
label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# calculator memory
A = None
operator = None
B = None

# helper
def remove_zero_decimal(num):
    if num % 1 == 0:
        return str(int(num))
    return str(num)

def clear_all():
    global A, B, operator
    A = None
    B = None
    operator = None

def button_clicked(value):
    global A, B, operator

    # operators
    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    result = numA + numB
                elif operator == "-":
                    result = numA - numB
                elif operator == "x":
                    result = numA * numB
                elif operator == "/":
                    if numB == 0:
                        label["text"] = "Error"
                        return
                    result = numA / numB

                label["text"] = remove_zero_decimal(result)
                clear_all()

        else:
            if operator is None:
                A = label["text"]
                label["text"] = "0"
            operator = value

    # top buttons
    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    # numbers & dot
    else:
        if value == ".":
            if "." not in label["text"]:
                label["text"] += value
        else:
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value


# create buttons
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 18),
            width=4,
            height=2,
            command=lambda v=value: button_clicked(v)
        )

        # styling
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)

        button.grid(row=row + 1, column=column, padx=1, pady=1)

# center window
window.update()
w = window.winfo_width()
h = window.winfo_height()
sw = window.winfo_screenwidth()
sh = window.winfo_screenheight()

x = int((sw / 2) - (w / 2))
y = int((sh / 2) - (h / 2))

window.geometry(f"{w}x{h}+{x}+{y}")

window.mainloop()