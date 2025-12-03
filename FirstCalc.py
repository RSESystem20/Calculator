import tkinter as tk
# Function to update expression in the text entry box
def press(num):
    global expression
    expression = expression + str(num)
    equation.set(expression)

# Function for evaluating the final expression
def equalpress():
    try:
        global expression
        total = str(eval(expression))
        equation.set(total)
        expression = ""
    except:
        equation.set(" error ")
        expression = ""

# Function to clear the contents of text entry box
def clear():
    global expression
    expression = ""
    equation.set("")

# Main GUI window
if __name__ == "__main__":
    gui = tk.Tk()
    gui.configure(background="lightgray")
    gui.title("Python Calculator")
    gui.geometry("400x400")

    expression = ""
    equation = tk.StringVar()

    # Entry field
    expression_field = tk.Entry(gui, textvariable=equation, font=('Arial', 20), bd=10, insertwidth=2, width=24,
                                borderwidth=4, relief="ridge")
    expression_field.grid(columnspan=4)

    # Buttons
    buttons = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3),
        ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('/', 4, 3),
    ]

    for (text, row, col) in buttons:
        if text == "=":
            b = tk.Button(gui, text=text, fg="black", bg="lightblue", command=equalpress,
                          height=2, width=7, font=('Arial', 14))
        elif text == "C":
            b = tk.Button(gui, text=text, fg="black", bg="lightcoral", command=clear,
                          height=2, width=7, font=('Arial', 14))
        else:
            b = tk.Button(gui, text=text, fg="black", bg="white", command=lambda t=text: press(t),
                          height=2, width=7, font=('Arial', 14))
        b.grid(row=row, column=col)

    gui.mainloop()