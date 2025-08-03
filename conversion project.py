import tkinter as tk
from tkinter import ttk

# Conversion logic
def convert_units():
    value = float(entry_value.get())
    category = combo_category.get()
    from_unit = combo_from.get()
    to_unit = combo_to.get()

    result = None

    if category == "Length":
        factors = {
            "Meter": 1,
            "Kilometer": 1000,
            "Centimeter": 0.01,
            "Millimeter": 0.001,
            "Inch": 0.0254,
            "Foot": 0.3048
        }
        result = value * (factors[from_unit] / factors[to_unit])

    elif category == "Temperature":
        if from_unit == "Celsius" and to_unit == "Fahrenheit":
            result = (value * 9/5) + 32
        elif from_unit == "Fahrenheit" and to_unit == "Celsius":
            result = (value - 32) * 5/9
        elif from_unit == "Celsius" and to_unit == "Kelvin":
            result = value + 273.15
        elif from_unit == "Kelvin" and to_unit == "Celsius":
            result = value - 273.15
        elif from_unit == "Kelvin" and to_unit == "Fahrenheit":
            result = (value - 273.15) * 9/5 + 32
        elif from_unit == "Fahrenheit" and to_unit == "Kelvin":
            result = (value - 32) * 5/9 + 273.15
        else:
            result = value  # same units

    elif category == "Pressure":
        factors = {
            "Pascal": 1,
            "Bar": 100000,
            "Atmosphere": 101325,
            "PSI": 6894.76
        }
        result = value * (factors[from_unit] / factors[to_unit])

    elif category == "Force":
        factors = {
            "Newton": 1,
            "Kilonewton": 1000,
            "Dyne": 1e-5,
            "Pound-force": 4.44822
        }
        result = value * (factors[from_unit] / factors[to_unit])

    if result is not None:
        label_result.config(text=f"Result: {result:.4f} {to_unit}")
    else:
        label_result.config(text="Invalid conversion.")

# Dropdown options
unit_options = {
    "Length": ["Meter", "Kilometer", "Centimeter", "Millimeter", "Inch", "Foot"],
    "Temperature": ["Celsius", "Fahrenheit", "Kelvin"],
    "Pressure": ["Pascal", "Bar", "Atmosphere", "PSI"],
    "Force": ["Newton", "Kilonewton", "Dyne", "Pound-force"]
}

# GUI window
root = tk.Tk()
root.title("Engineering Unit Converter")
root.geometry("400x350")
root.resizable(False, False)

# Widgets
tk.Label(root, text="Engineering Unit Converter", font=("Helvetica", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Enter value:").grid(row=0, column=0)
entry_value = tk.Entry(frame)
entry_value.grid(row=0, column=1)

tk.Label(frame, text="Category:").grid(row=1, column=0)
combo_category = ttk.Combobox(frame, values=list(unit_options.keys()), state="readonly")
combo_category.grid(row=1, column=1)
combo_category.current(0)

tk.Label(frame, text="From Unit:").grid(row=2, column=0)
combo_from = ttk.Combobox(frame, state="readonly")
combo_from.grid(row=2, column=1)

tk.Label(frame, text="To Unit:").grid(row=3, column=0)
combo_to = ttk.Combobox(frame, state="readonly")
combo_to.grid(row=3, column=1)

def update_units(event):
    category = combo_category.get()
    units = unit_options[category]
    combo_from.config(values=units)
    combo_to.config(values=units)
    combo_from.current(0)
    combo_to.current(1)

combo_category.bind("<<ComboboxSelected>>", update_units)
update_units(None)  # Initialize first set

tk.Button(root, text="Convert", command=convert_units).pack(pady=10)
label_result = tk.Label(root, text="Result: ", font=("Helvetica", 12))
label_result.pack()

root.mainloop()
