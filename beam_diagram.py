import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk

def plot_diagrams(length, load, load_type):
    x = np.linspace(0, length, 500)

    reaction_text = ""

    if load_type == "UDL":
        w = load
        R1 = R2 = w * length / 2
        shear_force = w * (length/2 - x)
        bending_moment = w * x * (length - x) / 2
        reaction_text = (
            "UDL Case:\n"
            f"Total Load = w*L = {w*length:.2f} kN\n"
            f"Reactions: R1 = R2 = {R1:.2f} kN\n"
            "Shear Equation: V(x) = w*(L/2 - x)\n"
            "Moment Equation: M(x) = w*x*(L-x)/2"
        )

    elif load_type == "Point Load":
        P = load
        R1 = R2 = P / 2
        shear_force = np.zeros_like(x)
        shear_force[x < length/2] = P/2
        shear_force[x >= length/2] = -P/2
        bending_moment = np.where(x < length/2, (P/2)*x, (P/2)*(length-x))
        reaction_text = (
            "Point Load at Midspan:\n"
            f"Total Load = P = {P:.2f} kN\n"
            f"Reactions: R1 = R2 = {R1:.2f} kN\n"
            "Shear: V(x) = +P/2 (x<L/2), -P/2 (x>L/2)\n"
            "Moment: M(x) = (P/2)*x (x<L/2), (P/2)*(L-x) (x>L/2)"
        )

    elif load_type == "Non-Uniform Load":
        w = load
        total_load = w * length / 2
        centroid = 2 * length / 3
        R1 = total_load * (length - centroid) / length
        R2 = total_load - R1
        shear_force = (w * (length - x)**2) / (2*length)
        bending_moment = (w * x * (length - x)**2) / (6*length)
        reaction_text = (
            "Triangular Load:\n"
            f"Total Load = w*L/2 = {total_load:.2f} kN\n"
            "Centroid at 2L/3 from left\n"
            f"Reactions: R1 = {R1:.2f} kN, R2 = {R2:.2f} kN\n"
            "Shear: V(x) = w*(L-x)^2 / (2L)\n"
            "Moment: M(x) = w*x*(L-x)^2 / (6L)"
        )

    elif load_type == "Multiple Loads":
        P = load
        loads = [(P, length/3), (P, 2*length/3)]
        total_load = sum([P for P, _ in loads])
        R1 = sum([P*(length-a)/length for P,a in loads])
        R2 = total_load - R1
        shear_force = np.full_like(x, R1) 
        bending_moment = np.zeros_like(x)
        for P, a in loads:
            shear_force[x >= a] -= P
            bending_moment += np.where(x < a, (P*(length-a)/length)*x, (P*a/length)*(length-x))
        reaction_text = (
            "Multiple Point Loads:\n"
            f"Total Load = {total_load:.2f} kN\n"
            f"Reactions: R1 = {R1:.2f} kN, R2 = {R2:.2f} kN\n"
            "By default Multiple loads are acting at L/3 and 2L/3 positions."
        )

    else:
        root.eval('tk::PlaceWindow . center')
        ttk.showerror("Invalid Load Type", "Please select a valid load type.")
        return

    fig, axs = plt.subplots(3, 1, figsize=(8, 12))
    axs[0].step(x, shear_force, where='post', color='r', linewidth=2)
    axs[0].axhline(0, color='black', linestyle='--')
    axs[0].set_title(f"Shear Force Diagram ({load_type})", pad=15)
    axs[0].set_xlabel("Beam Length (m)")
    axs[0].set_ylabel("Shear Force (kN)")
    axs[0].grid(True)

    axs[1].plot(x, bending_moment, 'b', linewidth=2)
    axs[1].axhline(0, color='black', linestyle='--')
    axs[1].set_title(f"Bending Moment Diagram ({load_type})")
    axs[1].set_xlabel("Beam Length (m)")
    axs[1].set_ylabel("Bending Moment (kNm)")
    axs[1].grid(True)

    axs[2].axis("off")
    axs[2].text(
        0.05, 1.0,
        reaction_text,
        fontsize=9,   # smaller font
        va="top",
        ha="left"
    )
    plt.subplots_adjust(hspace=0.5)
    plt.show()

def submit():
    try:
        length = float(entry_length.get())
        load = float(entry_load.get())
        load_type = load_var.get()
        plot_diagrams(length, load, load_type)
    except ValueError:
        root.eval('tk::PlaceWindow . center')
        ttk.showerror("Invalid Input", "Please enter numeric values.")

# Tkinter GUI
root = tk.Tk()
root.title("Shear Force & Bending Moment")

tk.Label(root, text="Beam Length (m):").grid(row=0, column=0, padx=10, pady=5)
entry_length = tk.Entry(root)
entry_length.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Load Intensity / Magnitude (kN or kN/m):").grid(row=1, column=0, padx=10, pady=5)
entry_load = tk.Entry(root)
entry_load.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Load Type:").grid(row=2, column=0, padx=10, pady=5)
load_var = tk.StringVar(value="UDL")
load_menu = ttk.Combobox(root, textvariable=load_var, state="readonly")
load_menu['values'] = ("UDL", "Point Load", "Non-Uniform Load", "Multiple Loads")
load_menu.grid(row=2, column=1, padx=10, pady=5)
load_menu.current(0)

submit_btn = tk.Button(root, text="Generate Diagrams", command=submit)
submit_btn.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()
