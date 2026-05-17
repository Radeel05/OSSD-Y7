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

def write_file():
    pass


def login():
    pass

def signup():
    pass    

def main():
    pass

root = tk.Tk()
root.title("Login System")    



root.mainloop()