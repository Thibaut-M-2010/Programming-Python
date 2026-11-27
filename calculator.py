import tkinter

# game setup
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "✓", "⌫"],
    ["="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)  # 5
column_count = len(button_values[0])  # 4
MAX_DIGITS = 10  # Maximum number of digits allowed in the display

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

# window setup
window = tkinter.Tk()  # create window
window.title("Calculator")
window.resizable(False, False)

frame = tkinter .Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_black,
                      foreground=color_white, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(len(button_values[row])):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=column_count-1, height=1,
                                command=lambda value=value: button_clicked(value))

        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)

        if value == "=":
            button.grid(row=row+1, column=column,
                        columnspan=column_count, sticky="we")
        else:
            button.grid(row=row+1, column=column)

frame.pack()

# A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None


def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    text = str(num)

    if len(text) > MAX_DIGITS:
        if "." in text and "e" not in text:
            text = text[:MAX_DIGITS].rstrip("0").rstrip(".")
        else:
            text = f"{float(num):.4g}"
    return text


def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None


def calculate():
    global A, B, operator, label
    B = label["text"]
    numA = float(A)
    numB = float(B)

    if operator == "+":
        label["text"] = remove_zero_decimal(numA + numB)
    elif operator == "-":
        label["text"] = remove_zero_decimal(numA - numB)
    elif operator == "×":
        label["text"] = remove_zero_decimal(numA * numB)
    elif operator == "÷":
        if numB == 0:
            label["text"] = "Error"
        else:
            label["text"] = remove_zero_decimal(numA / numB)


def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    if label["text"] == "Error" and value != "AC":
        clear_all()
        label["text"] = "0"

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                calculate()
                clear_all()

        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            else:
                calculate()
                A = label["text"]
                label["text"] = "0"

            operator = value

    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"

        elif value == "+/-":
            if label["text"] != "0":
                result = float(label["text"]) * -1
                label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    else:  # digits, ., √ or ⌫
        if value == "⌫":
            if len(label["text"]) > 1:
                label["text"] = label["text"][:-1]

            if label["text"] == "-":
                label["text"] = "0"
            else:
                label["text"] = "0"

        if value == ".":
            if value not in label["text"] and len(label["text"]) < MAX_DIGITS:
                label["text"] += value

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            elif len(label["text"]) < MAX_DIGITS:
                label["text"] += value

        elif value == "✓":
            num = float(label["text"])
            if num < 0:
                label["text"] = "Error"
                clear_all()
            else:
                result = num ** 0.5
                label["text"] = remove_zero_decimal(result)


# center the window
window.update()  # update window with the new size dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

# format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()
