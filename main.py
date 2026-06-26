import tkinter as tk
from tkinter import ttk
from datetime import datetime
history = []

# Conversion Functions
def celsius_to_fahrenheit(temp):
    return (temp * 9 / 5) + 32

def fahrenheit_to_celsius(temp):
    return (temp - 32) * 5 / 9

def celsius_to_kelvin(temp):
    return temp + 273.15

def kelvin_to_celsius(temp):
    return temp - 273.15

def fahrenheit_to_kelvin(temp):
    return (temp - 32) * 5 / 9 + 273.15

def kelvin_to_fahrenheit(temp):
    return (temp - 273.15) * 9 / 5 + 32


def temperature_status(temp):
    if temp < 0:
        return "Freezing"
    elif temp <= 15:
        return "Cold"
    elif temp <= 25:
        return "Moderate"
    elif temp <= 35:
        return "Warm"
    else:
        return "Hot"

# Button Function
def convert_temperature():

    # timestamp
    timestamp = datetime.now().strftime("%H:%M:%S")

    try:
        temperature = float(temp_entry.get())
    except ValueError:
        result_label.config(
            text="Please enter a valid number."
        )
        return

    from_scale = from_unit.get()
    to_scale = to_unit.get()

    # Same Unit Conversion
    if from_scale == to_scale:
        unit_symbols = {
            "Celsius": "°C",
            "Fahrenheit": "°F",
            "Kelvin": "K"
        }

        symbol = unit_symbols[from_scale]

        if from_scale == "Celsius":
            status = temperature_status(temperature)
        elif from_scale == "Fahrenheit":
            status = temperature_status(
                fahrenheit_to_celsius(temperature)
            )
        else:
            status = temperature_status(
                kelvin_to_celsius(temperature)
            )

        result_label.config(
            text=f"{temperature}{symbol} = {temperature}{symbol} | Status: {status}"
        )

        history_text = (
            f"{timestamp} | {temperature}{symbol} → "
            f"{temperature}{symbol} | Status: {status}"
        )

        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    # Celsius → Fahrenheit
    elif from_scale == "Celsius" and to_scale == "Fahrenheit":
        result = celsius_to_fahrenheit(temperature)
        status = temperature_status(temperature)

        result_label.config(
            text=f"{temperature}°C = {result:.2f}°F | Status: {status}"
        )
        history_text = f"{timestamp} | {temperature}°C → {result:.2f}°F | Status: {status}"
        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    # Fahrenheit → Celsius
    elif from_scale == "Fahrenheit" and to_scale == "Celsius":
        result = fahrenheit_to_celsius(temperature)
        status = temperature_status(result)

        result_label.config(
            text=f"{temperature}°F = {result:.2f}°C | Status: {status}"
        )
        history_text = f"{timestamp} | {temperature}°F = {result:.2f}°C| Status: {status}"
        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    # Celsius → Kelvin
    elif from_scale == "Celsius" and to_scale == "Kelvin":
        result = celsius_to_kelvin(temperature)
        status = temperature_status(temperature)

        result_label.config(
            text=f"{temperature}°C = {result:.2f}K | Status: {status}"
        )
        history_text = f"{timestamp} | {temperature}°C → {result:.2f}K | Status: {status}"
        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    # Kelvin → Celsius
    elif from_scale == "Kelvin" and to_scale == "Celsius":
        result = kelvin_to_celsius(temperature)
        status = temperature_status(result)

        result_label.config(
            text=f"{temperature}K = {result:.2f}°C | Status: {status}"
        )
        history_text = f"{timestamp} | {temperature}K → {result:.2f}°C | Status: {status}"
        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    # Fahrenheit → Kelvin
    elif from_scale == "Fahrenheit" and to_scale == "Kelvin":
        result = fahrenheit_to_kelvin(temperature)

        celsius_temp = fahrenheit_to_celsius(temperature)
        status = temperature_status(celsius_temp)

        result_label.config(
            text=f"{temperature}°F = {result:.2f}K | Status: {status}"
        )
        history_text = f"{timestamp} | {temperature}°F → {result:.2f}K | Status: {status}"
        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    # Kelvin → Fahrenheit
    elif from_scale == "Kelvin" and to_scale == "Fahrenheit":
        result = kelvin_to_fahrenheit(temperature)

        celsius_temp = kelvin_to_celsius(temperature)
        status = temperature_status(celsius_temp)

        result_label.config(
            text=f"{temperature}K = {result:.2f}°F | Status: {status}"
        )
        history_text = f"{timestamp} | {temperature}K → {result:.2f}°F | Status: {status}"
        history.append(history_text)
        history_listbox.insert(tk.END, history_text)

    else:
        result_label.config(
            text="This conversion is not available."
        )

# save history
def save_history():
    with open("history.txt", "w", encoding="utf-8") as file:
        for item in history:
            file.write(item + "\n")

    result_label.config(
        text="History saved successfully!"
    )

def clear_fields():
    temp_entry.delete(0, tk.END)

    history.clear()
    history_listbox.delete(0, tk.END)

    result_label.config(
        text="Result will appear here"
    )

    from_unit.current(0)
    to_unit.current(1)


# Main Window
root = tk.Tk()
root.configure(bg="#1e1e1e")
root.title("Temperature Converter Pro")
root.geometry("500x400")


# Heading
heading = tk.Label(
    root,
    text="Temperature Converter Pro",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="#00d4ff"
)
heading.pack(pady=10)


# Temperature Input
temp_label = tk.Label(
    root,
    text="Enter Temperature:",
    bg="#1e1e1e",
    fg="white"
)
temp_label.pack()

temp_entry = tk.Entry(
    root,
    bg="#2d2d2d",
    fg="white",
    insertbackground="white")
temp_entry.pack(pady=5)


# From Unit
from_label = tk.Label(
    root,
    text="From Unit",
    bg="#1e1e1e",
    fg="white"
)
from_label.pack()

from_unit = ttk.Combobox(
    root,
    values=["Celsius", "Fahrenheit", "Kelvin"],
    state="readonly"
)
from_unit.pack(pady=5)
from_unit.current(0)


# To Unit
to_label = tk.Label(
    root,
    text="To Unit",
    bg="#1e1e1e",
    fg="white"
)
to_label.pack()

to_unit = ttk.Combobox(
    root,
    values=["Celsius", "Fahrenheit", "Kelvin"],
    state="readonly"
)
to_unit.pack(pady=5)
to_unit.current(1)


# Result Label
result_label = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 12, "bold"),
    bg="#1e1e1e",
    fg="#00ff88"
)
result_label.pack(pady=10)

# Convert Button
convert_button = tk.Button(
    root,
    text="Convert",
    command=convert_temperature,
    bg="#00d4ff",
    fg="black",
    font=("Arial", 10, "bold")
)
convert_button.pack(pady=10)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    bg="#ff9800"
)
clear_button.pack(pady=5)

# history save button
save_button = tk.Button(
    root,
    text="Save History",
    command=save_history,
    bg="#4caf50"
)

save_button.pack(pady=5)

# History Label
history_label = tk.Label(
    root,
    text="Conversion History:",
    font=("Arial", 12, "bold"),
    bg="#1e1e1e",
    fg="white"
)
history_label.pack(pady=5)

history_listbox = tk.Listbox(
    root,
    width=50,
    height=6,
    bg="#2d2d2d",
    fg="white"
)
history_listbox.pack(pady=5)


root.mainloop()