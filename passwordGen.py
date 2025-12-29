import random
import string
import tkinter as tk
from tkinter import messagebox
import pyperclip as piperclip

def generate_password(length,isUpper=True, isLower=True, isDigit=True, isSymbol=True):
    len=length
    if not length.isdigit():
        messagebox.showerror("Error", "Please enter a valid number for password length.")
        return
    length = int(length)
    # len_entry.get().strip()
    if not len.isdigit():
        messagebox.showerror("Error", "Please enter a valid number for password length.")
        return
    else:
        len=int(len)
        try:    
            
            if len <8:
                messagebox.showwarning("Warning", "Password length should be at least 8 characters for better security.")
                return
            else:
                char_pool = ''
                if isUpper:
                    char_pool += string.ascii_uppercase
                if isLower:
                    char_pool += string.ascii_lowercase
                if isDigit:
                    char_pool += string.digits
                if isSymbol:
                    char_pool += string.punctuation

                if not char_pool:
                    raise ValueError("At least one character type must be selected")
                    
                password = ''.join(random.choice(char_pool) for _ in range(length))
                return password                

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for password length.")
            return      

# copy to clipboard function
def copy_to_clipboard(password):
    piperclip.copy(password)
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# Main GUI window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.configure( bg="#f0f0f0" )
root.resizable(False, False)

# Title Label
tk.Label(root, text="Password Generator", font=("Helvetica", 16), bg="#f0f0f0")

# Length of Password
tk.Label(root,text="Password Generator",font=("Arial",14)).pack()
len_entry=tk.Entry(root,font=("Arial",14))
len_entry.insert(0,12)
len_entry.pack(pady=10)

# Checkboxes for chracter types
upper_var = tk.BooleanVar(value=True)
upper_check = tk.Checkbutton(root, text="Include Uppercase Letters", 
                             variable=upper_var, bg="#f0f0f0")
upper_check.pack()
lower_var = tk.BooleanVar(value=True)
lower_check = tk.Checkbutton(root, text="Include Lowercase Letters", 
                             variable=lower_var, bg="#f0f0f0")
lower_check.pack()
digit_var = tk.BooleanVar(value=True)
digit_check = tk.Checkbutton(root, text="Include Digits", 
                             variable=digit_var, bg="#f0f0f0")
digit_check.pack()
symbol_var = tk.BooleanVar(value=True)
symbol_check = tk.Checkbutton(root, text="Include Symbols", 
                              variable=symbol_var, bg="#f0f0f0")
symbol_check.pack()

# Generate Button
if tk.Button(root,text="Generate Password",font=("Arial",14),
          command=lambda:messagebox
          .showinfo("Generated Password",
                    generate_password(length=(len_entry.get().strip()),
                                      isUpper=upper_var.get(),
                                      isLower=lower_var.get(),
                                      isDigit=digit_var.get(),
                                      isSymbol=symbol_var.get())),
                                      cursor="hand2").pack(pady=20):
    # Result Display
    result_entry=tk.Entry(root,font=("Arial",14))
    result_entry.pack(pady=10)
    pass
else:
    messagebox.showerror("Error", "Failed to generate password.")

# Copy to Clipboard Button
tk.Button(root,text="Copy to Clipboard",font=("Arial",14),
         command=lambda:copy_to_clipboard(result_entry.get()),
         cursor="hand2").pack(pady=10)

root.mainloop()