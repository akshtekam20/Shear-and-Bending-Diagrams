import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

def plot_diagrams(length, load, load_type):
    x = np.linspace(0, length, 200)

    if load_type == "UDL":
        # Uniformly Distributed Load
        shear_force = load * (length/2 - x)
        bending_moment = load * x * (length - x) / 2

    elif load_type == "Point Load":
        # Point load at midspan
        P = load
        shear_force = np.where(x < length/2, P/2, -P/2)
        bending_moment = np.where(x < length/2, (P/2)*x, (P/2)*(length-x))

    elif load_type == "Non-Uniform Load":
        # Triangular load increasing from 0 at left to w at right
        w = load
        shear_force = (w * (length - x)**2) / (2*length)
        bending_moment = (w * x * (length - x)**2) / (6*length)

    elif load_type == "Multiple Loads":
        # Example: Two point loads at L/3 and 2L/3
        P = load
        shear_force = np.zeros_like(x)
        bending_moment = np.zeros_like(x)
        for pos in [length/3, 2*length/3]:
            shear_force += np.where(x < pos, P/2, -P/2)
            bending_moment += np.where(x < pos, (P/2)*x, (P/2)*(length-x))

    else:
        messagebox.showerror("Invalid Load Type", "Please select a valid load type.")
        return

    # Plotting
    fig, axs = plt.subplots(2, 1, figsize=(8, 6))

    axs[0].plot(x, shear_force, 'r', linewidth=2)
    axs[0].axhline(0, color='black', linestyle='--')
    axs[0].set_title(f"Shear Force Diagram ({load_type})")
    axs[0].set_xlabel("Beam Length (m)")
    axs[0].set_ylabel("Shear Force (kN)")
    axs[0].grid(True)

    axs[1].plot(x, bending_moment, 'b', linewidth=2)
    axs[1].axhline(0, color='black', linestyle='--')
    axs[1].set_title(f"Bending Moment Diagram ({load_type})")
    axs[1].set_xlabel("Beam Length (m)")
    axs[1].set_ylabel("Bending Moment (kNm)")
    axs[1].grid(True)

    plt.tight_layout()
    plt.show()

def submit():
    try:
        length = float(entry_length.get())
        load = float(entry_load.get())
        load_type = load_var.get()
        plot_diagrams(length, load, load_type)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numeric values.")

# Tkinter GUI
root = tk.Tk()
root.title("Beam Shear & Bending Moment")

tk.Label(root, text="Beam Length (m):").grid(row=0, column=0, padx=10, pady=5)
entry_length = tk.Entry(root)
entry_length.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Load Intensity / Magnitude (kN or kN/m):").grid(row=1, column=0, padx=10, pady=5)
entry_load = tk.Entry(root)
entry_load.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Load Type:").grid(row=2, column=0, padx=10, pady=5)
load_var = tk.StringVar(value="UDL")
load_menu = tk.OptionMenu(root, load_var, "UDL", "Point Load", "Non-Uniform Load", "Multiple Loads")
load_menu.grid(row=2, column=1, padx=10, pady=5)

submit_btn = tk.Button(root, text="Generate Diagrams", command=submit)
submit_btn.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()
