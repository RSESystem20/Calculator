import tkinter as tk
from tkinter import messagebox


def new_file():
    messagebox.showinfo("New File", "New file created!")


def open_file():
    messagebox.showinfo("Open File", "File opened!")


def save_file():
    messagebox.showinfo("Save File", "File saved!")


def exit_app():
    root.quit()


def about_app():
    messagebox.showinfo("About", "This is a standalone Tkinter menu example.")


# Create main application window
root = tk.Tk()
root.title("Tkinter Menu Example")
root.geometry("400x300")

# Create the menu bar
menu_bar = tk.Menu(root)

# ----- File Menu -----
file_menu = tk.Menu(menu_bar, tearoff=0)  # tearoff=0 removes dashed line
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)
menu_bar.add_cascade(label="File", menu=file_menu)

# ----- Edit Menu -----
edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Cut", command=lambda: messagebox.showinfo("Edit", "Cut action"))
edit_menu.add_command(label="Copy", command=lambda: messagebox.showinfo("Edit", "Copy action"))
edit_menu.add_command(label="Paste", command=lambda: messagebox.showinfo("Edit", "Paste action"))
menu_bar.add_cascade(label="Edit", menu=edit_menu)

# ----- Help Menu -----
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=about_app)
menu_bar.add_cascade(label="Help", menu=help_menu)

# Attach the menu bar to the window
root.config(menu=menu_bar)

# Run the application
root.mainloop()