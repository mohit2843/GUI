from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox

# --- Functions ---
def login():
    email = email_entry.get()
    password = password_entry.get()
    if email == "mohit@giet.edu" and password == "1234":
        messagebox.showinfo("Success", "Login Successful!")
    elif not email:
        messagebox.showwarning("Error", "Please enter an email")
    else:
        messagebox.showerror("Failed", "Invalid Credentials")

def toggle_password():
    if password_entry.cget('show') == '●':
        password_entry.config(show='')
        show_btn.config(text="Hide Password")
    else:
        password_entry.config(show='●')
        show_btn.config(text="Show Password")

# Button Hover Effects
def on_enter(e):
    login_btn['background'] = '#B89B3C' # Darker gold

def on_leave(e):
    login_btn['background'] = '#D9BE52' # Original gold

root = Tk()
root.title("GIET Student Portal")
root.geometry('450x650')

# Colors
card_color = "#102A43"
accent_color = "#D9BE52"

# --- Background Image ---
try:
    bg_img = Image.open(r"C:\Users\mohit_a2o9gf3\OneDrive\Desktop\GUI\mohit.png")
    bg_img = bg_img.resize((450, 650), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_img)
    bg_label = Label(root, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except Exception as e:
    root.configure(background=card_color)

# --- Login Card ---
login_card = Frame(root, bg=card_color, padx=30, pady=30, highlightthickness=1, highlightbackground=accent_color)
login_card.place(relx=0.5, rely=0.5, anchor=CENTER)

# --- Logo ---
try:
    logo_img = Image.open(r'C:\Users\mohit_a2o9gf3\OneDrive\Desktop\GUI\m.png')
    logo_img = logo_img.resize((80, 80), Image.Resampling.LANCZOS)
    logo_tk = ImageTk.PhotoImage(logo_img)
    img_label = Label(login_card, image=logo_tk, bg=card_color)
    img_label.image = logo_tk 
    img_label.pack(pady=(0, 10))
except:
    Label(login_card, text="🎓", font=('Arial', 50), bg=card_color, fg=accent_color).pack()

# --- UI Elements ---
text_label = Label(login_card, text="GIET LOGIN", font=('Helvetica', 18, 'bold'), bg=card_color, fg=accent_color)
text_label.pack(pady=(0, 20))

# Email
Label(login_card, text="Institutional Email", font=('Arial', 9), bg=card_color, fg='white').pack(anchor=W)
email_entry = Entry(login_card, font=('Arial', 12), fg='#334E68', bg='#F0F4F8', width=25, borderwidth=0)
email_entry.pack(pady=(5, 15), ipady=6)

# Password
Label(login_card, text="Password", font=('Arial', 9), bg=card_color, fg='white').pack(anchor=W)
password_entry = Entry(login_card, font=('Arial', 12), fg='#334E68', bg='#F0F4F8', width=25, borderwidth=0, show="●")
password_entry.pack(pady=(5, 0), ipady=6)

# Show/Hide Password Button
show_btn = Button(login_card, text="Show Password", command=toggle_password, font=('Arial', 8, 'underline'), 
                  bg=card_color, fg=accent_color, bd=0, cursor="hand2", activebackground=card_color, activeforeground="white")
show_btn.pack(anchor=E, pady=(2, 10))

# Login Button
login_btn = Button(login_card, text="SIGN IN", font=('Arial', 11, 'bold'), 
                   bg=accent_color, fg=card_color, width=20, 
                   activebackground='#B89B3C', cursor="hand2",
                   borderwidth=0, command=login)
login_btn.pack(pady=(10, 0), ipady=4)

# Bind hover effects
login_btn.bind("<Enter>", on_enter)
login_btn.bind("<Leave>", on_leave)

root.mainloop()