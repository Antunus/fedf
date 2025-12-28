import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")
        self.root.geometry("500x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.password_var = tk.StringVar()
        self.length_var = tk.IntVar(value=12)
        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.numbers_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#6b46c1", pady=20)
        title_frame.pack(fill="x")
        
        title_label = tk.Label(
            title_frame,
            text="Password Generator",
            font=("Helvetica", 24, "bold"),
            bg="#6b46c1",
            fg="white"
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Create strong, secure passwords",
            font=("Helvetica", 11),
            bg="#6b46c1",
            fg="white"
        )
        subtitle_label.pack()
        
        # Main content frame
        content_frame = tk.Frame(self.root, bg="#f0f0f0", pady=20, padx=30)
        content_frame.pack(fill="both", expand=True)
        
        # Password display
        password_frame = tk.Frame(content_frame, bg="white", relief="solid", borderwidth=1)
        password_frame.pack(fill="x", pady=(0, 20))
        
        self.password_entry = tk.Entry(
            password_frame,
            textvariable=self.password_var,
            font=("Courier", 14),
            bg="white",
            fg="#333333",
            relief="flat",
            state="readonly",
            justify="center"
        )
        self.password_entry.pack(fill="x", padx=10, pady=15)
        
        # Length slider
        length_frame = tk.Frame(content_frame, bg="#f0f0f0")
        length_frame.pack(fill="x", pady=(0, 15))
        
        length_label = tk.Label(
            length_frame,
            text="Password Length:",
            font=("Helvetica", 11, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        length_label.pack(anchor="w")
        
        slider_frame = tk.Frame(length_frame, bg="#f0f0f0")
        slider_frame.pack(fill="x", pady=(5, 0))
        
        self.length_slider = ttk.Scale(
            slider_frame,
            from_=4,
            to=32,
            variable=self.length_var,
            orient="horizontal",
            command=self.update_length_label
        )
        self.length_slider.pack(side="left", fill="x", expand=True)
        
        self.length_value_label = tk.Label(
            slider_frame,
            text="12",
            font=("Helvetica", 11, "bold"),
            bg="#f0f0f0",
            fg="#6b46c1",
            width=3
        )
        self.length_value_label.pack(side="left", padx=(10, 0))
        
        # Checkboxes
        options_frame = tk.Frame(content_frame, bg="#f0f0f0")
        options_frame.pack(fill="x", pady=(10, 20))
        
        tk.Checkbutton(
            options_frame,
            text="Include Uppercase (A-Z)",
            variable=self.uppercase_var,
            font=("Helvetica", 10),
            bg="#f0f0f0",
            fg="#333333",
            selectcolor="white",
            activebackground="#f0f0f0"
        ).pack(anchor="w", pady=5)
        
        tk.Checkbutton(
            options_frame,
            text="Include Lowercase (a-z)",
            variable=self.lowercase_var,
            font=("Helvetica", 10),
            bg="#f0f0f0",
            fg="#333333",
            selectcolor="white",
            activebackground="#f0f0f0"
        ).pack(anchor="w", pady=5)
        
        tk.Checkbutton(
            options_frame,
            text="Include Numbers (0-9)",
            variable=self.numbers_var,
            font=("Helvetica", 10),
            bg="#f0f0f0",
            fg="#333333",
            selectcolor="white",
            activebackground="#f0f0f0"
        ).pack(anchor="w", pady=5)
        
        tk.Checkbutton(
            options_frame,
            text="Include Symbols (!@#$%...)",
            variable=self.symbols_var,
            font=("Helvetica", 10),
            bg="#f0f0f0",
            fg="#333333",
            selectcolor="white",
            activebackground="#f0f0f0"
        ).pack(anchor="w", pady=5)
        
        # Buttons
        button_frame = tk.Frame(content_frame, bg="#f0f0f0")
        button_frame.pack(fill="x")
        
        generate_btn = tk.Button(
            button_frame,
            text="Generate Password",
            command=self.generate_password,
            font=("Helvetica", 12, "bold"),
            bg="#6b46c1",
            fg="white",
            activebackground="#553c9a",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=12
        )
        generate_btn.pack(fill="x", pady=(0, 10))
        
        copy_btn = tk.Button(
            button_frame,
            text="Copy to Clipboard",
            command=self.copy_to_clipboard,
            font=("Helvetica", 11),
            bg="#e91e63",
            fg="white",
            activebackground="#c2185b",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10
        )
        copy_btn.pack(fill="x")
    
    def update_length_label(self, value):
        self.length_value_label.config(text=str(int(float(value))))
    
    def generate_password(self):
        # Build character set
        charset = ""
        
        if self.uppercase_var.get():
            charset += string.ascii_uppercase
        if self.lowercase_var.get():
            charset += string.ascii_lowercase
        if self.numbers_var.get():
            charset += string.digits
        if self.symbols_var.get():
            charset += string.punctuation
        
        # Check if at least one option is selected
        if not charset:
            messagebox.showwarning(
                "No Characters Selected",
                "Please select at least one character type!"
            )
            return
        
        # Generate password
        length = self.length_var.get()
        password = ''.join(random.choice(charset) for _ in range(length))
        
        self.password_var.set(password)
    
    def copy_to_clipboard(self):
        password = self.password_var.get()
        
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo(
                "Success",
                "Password copied to clipboard!"
            )
        else:
            messagebox.showwarning(
                "No Password",
                "Please generate a password first!"
            )

def main():
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()