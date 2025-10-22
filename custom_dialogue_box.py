import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog
from tkinter import ttk

class FileApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Project 2 - Custom Dialog Boxes and Menu System")
        self.root.geometry("600x400")

        self.filename = None
        self.text_area = tk.Text(self.root, wrap="word")
        self.text_area.pack(fill="both", expand=True, padx=5, pady=5)

        self.create_menu()
        self.create_toolbar()

    # ------------------ MENU ------------------
    def create_menu(self):
        menubar = tk.Menu(self.root)
        filemenu = tk.Menu(menubar, tearoff=0)

        filemenu.add_command(label="New", command=self.new_file)
        filemenu.add_command(label="Open", command=self.open_file)
        filemenu.add_command(label="Save", command=self.save_file)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=self.exit_app)

        menubar.add_cascade(label="File", menu=filemenu)
        self.root.config(menu=menubar)

    # ------------------ TOOLBAR ------------------
    def create_toolbar(self):
        toolbar = ttk.Frame(self.root, padding=5)
        toolbar.pack(side="top", fill="x")

        ttk.Button(toolbar, text="New", command=self.new_file).pack(side="left", padx=2)
        ttk.Button(toolbar, text="Open", command=self.open_file).pack(side="left", padx=2)
        ttk.Button(toolbar, text="Save", command=self.save_file).pack(side="left", padx=2)

    # ------------------ FILE OPERATIONS ------------------
    def new_file(self):
        if self.confirm_save_changes():
            self.text_area.delete(1.0, tk.END)
            self.filename = None
            self.root.title("Untitled - File Editor")

    def open_file(self):
        filename = simpledialog.askstring("Open File", "Enter the filename to open:")
        if filename:
            try:
                with open(filename, "r") as file:
                    content = file.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.END, content)
                    self.filename = filename
                    self.root.title(f"{filename} - File Editor")
            except FileNotFoundError:
                messagebox.showerror("Error", f"File '{filename}' not found!")

    def save_file(self):
        if not self.filename:
            filename = simpledialog.askstring("Save File", "Enter the filename to save:")
            if not filename:
                return
            self.filename = filename

        with open(self.filename, "w") as file:
            content = self.text_area.get(1.0, tk.END)
            file.write(content)
        messagebox.showinfo("Saved", f"File '{self.filename}' saved successfully!")

    def exit_app(self):
        if self.confirm_save_changes():
            if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
                self.root.destroy()

    # ------------------ CUSTOM DIALOG ------------------
    def confirm_save_changes(self):
        """Custom confirmation before closing or clearing text."""
        if self.text_area.get(1.0, tk.END).strip():  # If there's content
            response = messagebox.askyesnocancel("Save Changes",
                                                 "Do you want to save changes before proceeding?")
            if response:  # Yes
                self.save_file()
                return True
            elif response is None:  # Cancel
                return False
        return True  # No content or No selected

# ------------------ MAIN ------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = FileApp(root)
    root.mainloop()
