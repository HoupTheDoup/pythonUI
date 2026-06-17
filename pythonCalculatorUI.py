import customtkinter as ctk
import random
import string

ctk.set_appearance_mode("dark")

def generate_password():
    length = int(slider.get())
    chars = ""
    
    if var_lower.get(): chars += string.ascii_lowercase
    if var_upper.get(): chars += string.ascii_uppercase
    if var_digits.get(): chars += string.digits
    if var_special.get(): chars += "!,.?@#$%&"
    
    if not chars:
        chars = string.ascii_lowercase 
        
    password = "".join(random.choice(chars) for _ in range(length))
    
    output.configure(state="normal")
    output.delete("1.0", "end")
    output.insert("1.0", password)
    output.configure(state="disabled")

def copy_password():
    password = output.get("1.0", "end-1c")
    if password:
        app.clipboard_clear()
        app.clipboard_append(password)

def update_length_label(value):
    label.configure(text=f"Дължина на паролата: {int(value)}")

app = ctk.CTk()
app.geometry("400x550")
app.title("Генератор на пароли")

label = ctk.CTkLabel(app, text="Дължина на паролата: 12", font=("Arial", 16, "bold"))
label.pack(pady=15)

slider = ctk.CTkSlider(app, from_=8, to=32, command=update_length_label)
slider.set(12)
slider.pack(pady=10)

var_lower = ctk.BooleanVar(value=True)
var_upper = ctk.BooleanVar(value=True)
var_digits = ctk.BooleanVar(value=True)
var_special = ctk.BooleanVar(value=True)

checkbox_frame = ctk.CTkFrame(app, fg_color="transparent")
checkbox_frame.pack(pady=15)

chk_lower = ctk.CTkCheckBox(checkbox_frame, text="a-z", variable=var_lower)
chk_lower.grid(row=0, column=0, padx=15, pady=10, sticky="w")

chk_upper = ctk.CTkCheckBox(checkbox_frame, text="A-Z", variable=var_upper)
chk_upper.grid(row=0, column=1, padx=15, pady=10, sticky="w")

chk_digits = ctk.CTkCheckBox(checkbox_frame, text="0-9", variable=var_digits)
chk_digits.grid(row=1, column=0, padx=15, pady=10, sticky="w")

chk_special = ctk.CTkCheckBox(checkbox_frame, text="!,.?@#$%&", variable=var_special)
chk_special.grid(row=1, column=1, padx=15, pady=10, sticky="w")

btn = ctk.CTkButton(app, text="Генерирай", command=generate_password)
btn.pack(pady=10)

output = ctk.CTkTextbox(app, height=50, width=300, font=("Arial", 16))
output.pack(pady=15)

copy_btn = ctk.CTkButton(app, text="Копирай", fg_color="gray", hover_color="darkgray", command=copy_password)
copy_btn.pack(pady=5)

def fix_mac_render():
    app.geometry("401x551")
    app.geometry("400x550")

app.after(500, fix_mac_render)
app.mainloop()