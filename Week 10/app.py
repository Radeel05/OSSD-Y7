import tkinter as tk
from tkinter import messagebox
file_name="users.txt" 

def read_file():
    users={}
    try:
        with open(file_name, "r") as file:
            for line in file:
                username, password = line.strip().split(",")
                users[username] = password
    except FileNotFoundError:
        open(file_name, "w").close()
    return users

def write_file(username, password):
    file = open(file_name, "a")
    file.write(username + "," + password + "\n")
    file.close()


def login():
    username=entry_username.get()
    password=entry_password.get()
    users=read_file()
    if username in users and users[username]==password:
        messagebox.showinfo("success", "Login successful!")
    else:
        messagebox.showerror("Error","Invalid Username or Password")

def signup():
    username=entry_username.get()
    password=entry_password.get()
    users=read_file()
    if username in users:
        messagebox.showwarning("Warning", "Username already exists!")
    elif username ==""or password=="":
        messagebox.showwarning("Warning", "Username and Password cannot be empty!")
    else:
        write_file(username, password)
        messagebox.showinfo("Success", "Account created successfully!")
         

def main():
    global entry_username,entry_password
    label_title=tk.Label(root,text="Login System",font=("Arial", 18))
    label_title.pack(pady=10)

    label_username=tk.Label(root,text="Username")
    label_username.pack()

    entry_username=tk.Entry(root)
    entry_username.pack(pady=5)

    label_password=tk.Label(root,text="Password")
    label_password.pack()

    entry_password=tk.Entry(root, show="*")
    entry_password.pack(pady=5)

    button_login=tk.Button(root,text="Login",width=15,command=login)
    button_login.pack(pady=5)

    button_signup=tk.Button(root,text="Signup",width=15,command=signup)
    button_signup.pack(pady=5)

root = tk.Tk()
root.title("Login System") 
root.geometry("300x250")   

main()

root.mainloop()