from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox

def login():
    email = email_entry.get()
    if email:
        messagebox.showinfo("Login", f"Attempting login for: {email}")
    else:
        messagebox.showwarning("Error", "Please enter an email")

root = Tk()
root.title("Student Form")

root.geometry('500x600')
root.configure(background='#00704A')

try:
    img = Image.open('C:\\Users\\mohit_a2o9gf3\\Downloads\\icons8-ico-58.png')
    resize_img = img.resize((100, 70))
    img_tk = ImageTk.PhotoImage(resize_img)

    img_label = Label(root, image=img_tk, bg='#00704A')
    img_label.pack(pady=(30, 10))
except Exception as e:
    print(f"Image not found: {e}")

# --- Text Label ---
text_label = Label(root, text="GIET GUI", font=('Algerian', 24, 'bold'), bg='#00704A', fg='white')
text_label.pack(pady=10)

# --- Email Section ---
email_label = Label(root, text="Email", font=('Arial', 12, 'bold'), bg='#00704A', fg='white')
email_label.pack(pady=(20, 0))

# Changed fg to black so you can actually see what you type!
email_entry = Entry(root, font=('Arial', 14), fg='black', bg='white', width=25)
email_entry.pack(pady=5)

# --- Password Section ---
password_label = Label(root, text="Password", font=('Arial', 12, 'bold'), bg='#00704A', fg='white')
password_label.pack(pady=(15, 0))

# Added show="*" for security
password_entry = Entry(root, font=('Arial', 14), fg='black', bg='white', width=25, show="*")
password_entry.pack(pady=5)

# --- Login Button ---
# Added 'cursor' and 'command'
login_btn = Button(root, text="LOGIN", font=('Arial', 12, 'bold'), 
                   bg='#0beedb', fg='black', width=15, 
                   activebackground='#08c7b8', cursor="hand2",
                   command=login)
login_btn.pack(pady=30)


root.mainloop()