import tkinter as tk

def click(event):
    global expression
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(expression))
            input_var.set(result)
            expression = result
        except Exception:
            input_var.set("Error")
            expression = ""
    elif text == "C":
        expression = ""
        input_var.set("")
    else:
        expression += text
        input_var.set(expression)


win = tk.Tk()
win.title("Calculator")
win.geometry("300x400")

expression = ""
input_var = tk.StringVar()

entry = tk.Entry(win, textvar=input_var, font="Arial 20 bold", bd=10, relief=tk.GROOVE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

button_frame = tk.Frame(win)
button_frame.pack()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

for row in buttons:
    frame = tk.Frame(button_frame)
    frame.pack(side=tk.TOP, expand=True, fill="both")
    for btn_text in row:
        btn = tk.Button(frame, text=btn_text, font="Arial 18", relief=tk.RAISED, bd=5, height=2, width=5)
        btn.pack(side=tk.LEFT, expand=True, fill="both")
        btn.bind("<Button-1>", click)

win.mainloop()
