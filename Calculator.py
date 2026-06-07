
import tkinter as tk

calculation = ""

def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)
    text_result.delete("1.0", tk.END)
    text_result.insert("1.0", calculation)

def evaluate_calculation():
    global calculation
    try:
        result = str(eval(calculation))
        calculation = result
        text_result.delete("1.0", tk.END)
        text_result.insert("1.0", result)
    except:
        clear_field()
        text_result.insert("1.0", "Error")

def clear_field():
    global calculation
    calculation = ""
    text_result.delete("1.0", tk.END)

# Main Window
root = tk.Tk()
root.title("Calculator")
root.geometry("420x450")

# Display
text_result = tk.Text(root, height=2, width=16,
                      font=("Arial", 20), borderwidth=5)
text_result.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Number Buttons
tk.Button(root, text="1", command=lambda: add_to_calculation(1),
          width=5, height=2, font=("Arial", 18)).grid(row=1, column=0)

tk.Button(root, text="2", command=lambda: add_to_calculation(2),
          width=5, height=2, font=("Arial", 18)).grid(row=1, column=1)

tk.Button(root, text="3", command=lambda: add_to_calculation(3),
          width=5, height=2, font=("Arial", 18)).grid(row=1, column=2)

tk.Button(root, text="+", command=lambda: add_to_calculation("+"),
          width=5, height=2, font=("Arial", 18)).grid(row=1, column=3)

tk.Button(root, text="4", command=lambda: add_to_calculation(4),
          width=5, height=2, font=("Arial", 18)).grid(row=2, column=0)

tk.Button(root, text="5", command=lambda: add_to_calculation(5),
          width=5, height=2, font=("Arial", 18)).grid(row=2, column=1)

tk.Button(root, text="6", command=lambda: add_to_calculation(6),
          width=5, height=2, font=("Arial", 18)).grid(row=2, column=2)

tk.Button(root, text="-", command=lambda: add_to_calculation("-"),
          width=5, height=2, font=("Arial", 18)).grid(row=2, column=3)

tk.Button(root, text="7", command=lambda: add_to_calculation(7),
          width=5, height=2, font=("Arial", 18)).grid(row=3, column=0)

tk.Button(root, text="8", command=lambda: add_to_calculation(8),
          width=5, height=2, font=("Arial", 18)).grid(row=3, column=1)

tk.Button(root, text="9", command=lambda: add_to_calculation(9),
          width=5, height=2, font=("Arial", 18)).grid(row=3, column=2)

tk.Button(root, text="*", command=lambda: add_to_calculation("*"),
          width=5, height=2, font=("Arial", 18)).grid(row=3, column=3)

tk.Button(root, text="C", command=clear_field,
          width=5, height=2, font=("Arial", 18)).grid(row=4, column=0)

tk.Button(root, text="0", command=lambda: add_to_calculation(0),
          width=5, height=2, font=("Arial", 18)).grid(row=4, column=1)

tk.Button(root, text="=", command=evaluate_calculation,
          width=5, height=2, font=("Arial", 18)).grid(row=4, column=2)

tk.Button(root, text="/", command=lambda: add_to_calculation("/"),
          width=5, height=2, font=("Arial", 18)).grid(row=4, column=3)

root.mainloop()

