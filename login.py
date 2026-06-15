import os
import sqlite3
from tkinter import *
from tkinter import messagebox
from dashboard import RMS  # Import your dashboard class


class LoginClass:

    def __init__(self, root):
        self.root = root
        self.root.title("Login System - Result Management System")
        self.root.geometry("450x500+450+100")
        self.root.config(bg="white")
        self.root.focus_force()

        # --- Variables ---
        self.var_username = StringVar()
        self.var_password = StringVar()

        # Header Color Theme Title (Matching the Dashboard Deep Blue #033054)
        title = Label(
            self.root,
            text="System Login",
            font=("goudy old style", 22, "bold"),
            bg="#033054",
            fg="white",
        )
        title.place(x=0, y=0, relwidth=1, height=60)

        # ==================== LOGIN FORM WINDOW ====================
        
        # Username Layer
        lbl_user = Label(
            self.root,
            text="Username",
            font=("goudy old style", 16, "bold"),
            bg="white",
            fg="gray",
        )
        lbl_user.place(x=50, y=120)
        
        txt_user = Entry(
            self.root,
            textvariable=self.var_username,
            font=("times new roman", 15),
            bg="#fdfae6",
            bd=1,
            relief=SOLID,
        )
        txt_user.place(x=50, y=155, width=350, height=35)

        # Password Layer
        lbl_pass = Label(
            self.root,
            text="Password",
            font=("goudy old style", 16, "bold"),
            bg="white",
            fg="gray",
        )
        lbl_pass.place(x=50, y=220)
        
        txt_pass = Entry(
            self.root,
            textvariable=self.var_password,
            show="*",
            font=("times new roman", 15),
            bg="#fdfae6",
            bd=1,
            relief=SOLID,
        )
        txt_pass.place(x=50, y=255, width=350, height=35)

        # --- Control Action Buttons ---
        btn_login = Button(
            self.root,
            text="Login",
            font=("goudy old style", 16, "bold"),
            bg="#0b5377",
            fg="white",
            cursor="hand2",
            bd=0,
            command=self.login_auth,
        )
        btn_login.place(x=50, y=340, width=165, height=40)

        btn_clear = Button(
            self.root,
            text="Clear",
            font=("goudy old style", 16, "bold"),
            bg="#7f8c8d",
            fg="white",
            cursor="hand2",
            bd=0,
            command=self.clear_form,
        )
        btn_clear.place(x=235, y=340, width=165, height=40)

        # Footer Notice
        lbl_note = Label(
            self.root,
            text="Default Admin Credentials:\nUsername: admin  |  Password: admin",
            font=("goudy old style", 11, "italic"),
            bg="white",
            fg="orange",
        )
        lbl_note.place(x=50, y=420, width=350)

    # ==================== SYSTEM CONTROLLERS ====================

    def login_auth(self):
        """Validates entry point credentials and transitions layout safely."""
        if self.var_username.get() == "" or self.var_password.get() == "":
            messagebox.showerror("Error", "All fields are required!", parent=self.root)
            return

        # Core hardcoded authentication (Perfect standard for single-admin panels)
        if self.var_username.get() == "admin" and self.var_password.get() == "admin":
            messagebox.showinfo("Success", f"Welcome back, {self.var_username.get()}!", parent=self.root)
            
            # Close the login window safely
            self.root.destroy()
            
            # Start the Main Dashboard Application
            dash_root = Tk()
            obj = RMS(dash_root)
            dash_root.mainloop()
        else:
            messagebox.showerror("Error", "Invalid Username or Password!", parent=self.root)

    def clear_form(self):
        self.var_username.set("")
        self.var_password.set("")


if __name__ == "__main__":
    root = Tk()
    app = LoginClass(root)
    root.mainloop()