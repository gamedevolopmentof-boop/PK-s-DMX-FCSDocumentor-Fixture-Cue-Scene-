import tkinter as tk
from tkinter import messagebox, simpledialog
import os

# ---------------- Setup files ----------------
folder = os.path.dirname(os.path.abspath(__file__))
fixtures_file = os.path.join(folder, "fixtures.txt")
cues_file = os.path.join(folder, "cues.txt")
scenes_file = os.path.join(folder, "scenes.txt")

for file in [fixtures_file, cues_file, scenes_file]:
    if not os.path.exists(file):
        open(file, "w").close()

# ---------------- Helper functions ----------------
def add_fixture():
    address = simpledialog.askstring("Add Fixture", "Enter fixture address:")
    if not address: return
    x = simpledialog.askstring("Add Fixture", "Enter X coordinate:")
    if not x: return
    y = simpledialog.askstring("Add Fixture", "Enter Y coordinate:")
    if not y: return
    with open(fixtures_file, "a") as f:
        f.write(f"{address} {x} {y}\n")
    messagebox.showinfo("Success", f"Fixture {address} added!")

def view_entries(file_path, headers):
    with open(file_path, "r") as f:
        lines = f.readlines()
    if not lines:
        messagebox.showinfo("View", f"No {headers[0]} added yet.")
        return
    display = "   ".join(headers) + "\n" + "-"*50 + "\n"
    for line in lines:
        display += line
    messagebox.showinfo(f"{headers[0]} List", display)

def remove_entry(file_path, key_index, key_name):
    key = simpledialog.askstring(f"Remove {key_name}", f"Enter {key_name} number:")
    if key is None: return
    with open(file_path, "r") as f:
        lines = f.readlines()
    with open(file_path, "w") as f:
        found = False
        for line in lines:
            parts = line.strip().split()
            if len(parts) > key_index and parts[key_index].rstrip(':') != key:
                f.write(line)
            else:
                found = True
    if found:
        messagebox.showinfo("Success", f"{key_name} {key} removed.")
    else:
        messagebox.showwarning("Not Found", f"{key_name} {key} not found.")

def add_numbered_entry(file_path, entry_type):
    with open(file_path, "r") as f:
        lines = f.readlines()
    next_number = 1
    numbers = [int(line.split(":")[0].strip()) for line in lines if line.strip()]
    if numbers: next_number = max(numbers) + 1
    
    entries = []
    while True:
        fixture = simpledialog.askstring(f"{entry_type} Fixtures", "Enter fixture address (or leave blank to finish):")
        if not fixture: break
        pan = simpledialog.askstring(f"{entry_type} Fixtures", f"Enter Pan for fixture {fixture}:")
        tilt = simpledialog.askstring(f"{entry_type} Fixtures", f"Enter Tilt for fixture {fixture}:")
        entries.append(f"{fixture} {pan} {tilt}")
    if not entries:
        messagebox.showwarning("No Fixtures", f"No fixtures entered for this {entry_type}.")
        return
    line = f"{next_number}: " + ", ".join(entries) + "\n"
    with open(file_path, "a") as f:
        f.write(line)
    messagebox.showinfo("Success", f"{entry_type} {next_number} added.")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("PK's DMX Plugin - MA3 DMX Console")
root.geometry("600x650")
root.resizable(False, False)
root.configure(bg="#1C1C1C")  # dark background like MA3

# Title
title = tk.Label(root, text="PK's DMX Plugin", font=("Arial", 22, "bold"), fg="#00FF00", bg="#1C1C1C")
title.pack(pady=20)

# ---------------- Panels ----------------
def create_panel(root, title_text, bg_color):
    frame = tk.LabelFrame(root, text=title_text, padx=10, pady=10, font=("Arial", 12, "bold"), fg="white", bg=bg_color, bd=3)
    frame.pack(padx=10, pady=5, fill="x")
    return frame

# Fixtures panel (gray)
fixtures_frame = create_panel(root, "Fixtures", "#3C3C3C")
tk.Button(fixtures_frame, text="Add Fixture", width=25, command=add_fixture, bg="#AAAAAA").pack(pady=2)
tk.Button(fixtures_frame, text="View Fixtures", width=25, command=lambda: view_entries(fixtures_file, ["Address","X","Y"]), bg="#AAAAAA").pack(pady=2)
tk.Button(fixtures_frame, text="Remove Fixture", width=25, command=lambda: remove_entry(fixtures_file, 0, "Fixture Address"), bg="#AAAAAA").pack(pady=2)

# Cues panel (blue)
cues_frame = create_panel(root, "Cues", "#2B3A67")
tk.Button(cues_frame, text="Add Cue", width=25, command=lambda: add_numbered_entry(cues_file, "Cue"), bg="#4C6EF5").pack(pady=2)
tk.Button(cues_frame, text="View Cues", width=25, command=lambda: view_entries(cues_file, ["Number", "Fixtures(Pan Tilt)"]), bg="#4C6EF5").pack(pady=2)
tk.Button(cues_frame, text="Remove Cue", width=25, command=lambda: remove_entry(cues_file, 0, "Cue"), bg="#4C6EF5").pack(pady=2)

# Scenes panel (purple)
scenes_frame = create_panel(root, "Scenes", "#5E2A6D")
tk.Button(scenes_frame, text="Add Scene", width=25, command=lambda: add_numbered_entry(scenes_file, "Scene"), bg="#A05FA0").pack(pady=2)
tk.Button(scenes_frame, text="View Scenes", width=25, command=lambda: view_entries(scenes_file, ["Number", "Fixtures(Pan Tilt)"]), bg="#A05FA0").pack(pady=2)
tk.Button(scenes_frame, text="Remove Scene", width=25, command=lambda: remove_entry(scenes_file, 0, "Scene"), bg="#A05FA0").pack(pady=2)

# Other buttons panel
other_frame = tk.Frame(root, bg="#1C1C1C")
other_frame.pack(pady=10)

def show_instructions():
    messagebox.showinfo("Instructions",
                        "1. Run Roblox Studio as Administrator\n"
                        "2. Run this program as Administrator\n"
                        "3. Keep both open")

def show_credits():
    messagebox.showinfo("Credits", "PK's DMX Plugin\nCreated by PK")

tk.Button(other_frame, text="Instructions", width=15, command=show_instructions, bg="#3C3C3C", fg="white").pack(side="left", padx=5)
tk.Button(other_frame, text="Credits", width=15, command=show_credits, bg="#3C3C3C", fg="white").pack(side="left", padx=5)
tk.Button(other_frame, text="Exit", width=15, command=root.quit, bg="#FF4C4C", fg="white").pack(side="left", padx=5)

root.mainloop()
