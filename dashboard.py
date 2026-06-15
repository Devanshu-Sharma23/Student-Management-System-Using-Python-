from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from course import CourseClass
from student import StudentClass
from result import ResultClass
from view_result import ViewResultClass

class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")
        
        # --- icons ---
        try:
            self.logo_dash = ImageTk.PhotoImage(file="images/logo_p.png")
        except Exception:
            self.logo_dash = None

        # --- title ---
        title = Label(self.root, text="Student Result Management System", padx=10, compound=LEFT, image=self.logo_dash, font=("goudy old style", 20, "bold"), bg="#033054", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)

        # --- menu ---
        M_Frame = LabelFrame(self.root, text="Menu", font=("times new roman", 15), bg="white")
        M_Frame.place(x=0, y=80, width=1350, height=80)

        btn_course = Button(M_Frame, text="Course", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white", cursor="hand2", command=self.add_course)
        btn_course.place(x=20, y=5, width=200, height=40)
        
        btn_student = Button(M_Frame, text="Student", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white", cursor="hand2", command=self.add_student)
        btn_student.place(x=240, y=5, width=200, height=40)
        
        btn_result = Button(M_Frame, text="Result", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white", cursor="hand2", command=self.add_result)
        btn_result.place(x=460, y=5, width=200, height=40)
        
        btn_view_Student_result = Button(M_Frame, text="Student Result View", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white", cursor="hand2", command=self.view_result)
        btn_view_Student_result.place(x=680, y=5, width=200, height=40)
        
        # FIXED: Added Logout button into the gap (x=900) to complete the menu sequence
        btn_logout = Button(M_Frame, text="Logout", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white", cursor="hand2", command=self.logout)
        btn_logout.place(x=900, y=5, width=200, height=40)
        
        btn_exit = Button(M_Frame, text="Exit", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white", cursor="hand2", command=self.exit_app)
        btn_exit.place(x=1120, y=5, width=200, height=40)

        # --- content_Window ---
        try:
            self.bg_img = Image.open("images/bg.png")
            self.bg_img = self.bg_img.resize((920, 350), Image.Resampling.LANCZOS)
            self.bg_img = ImageTk.PhotoImage(self.bg_img)
            
            self.lbl_bg = Label(self.root, image=self.bg_img)
            self.lbl_bg.place(x=400, y=180, width=920, height=350)
        except Exception:
            self.lbl_bg = Label(self.root, text="Dashboard BG Image Placeholder", bg="#f3f4f6", font=("goudy old style", 15))
            self.lbl_bg.place(x=400, y=180, width=920, height=350)

        self.lbl_course = Label(self.root, text="Total Course\n[ 0 ]", font=("goudy old style", 20), bd=10, relief=RIDGE, bg="#e43b06", fg="white")
        self.lbl_course.place(x=400, y=530, width=300, height=100)

        self.lbl_student = Label(self.root, text="Total Students\n[ 0 ]", font=("goudy old style", 20), bd=10, relief=RIDGE, bg="#0676ad", fg="white")
        self.lbl_student.place(x=710, y=530, width=300, height=100)

        self.lbl_result = Label(self.root, text="Total Results\n[ 0 ]", font=("goudy old style", 20), bd=10, relief=RIDGE, bg="#038074", fg="white")
        self.lbl_result.place(x=1020, y=530, width=300, height=100)

        # --- footer ---
        footer = Label(self.root, text=" SRM-Student Result Management System\n Contact Us For Any Technical Issue: 123-456-7890", font=("goudy old style", 12), bg="#262626", fg="white")
        footer.pack(side=BOTTOM, fill=X)

    # --- Window Navigation Handlers ---
    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CourseClass(self.new_win)

    def add_student(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = StudentClass(self.new_win)
    
    def add_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ResultClass(self.new_win)
    
    def view_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ViewResultClass(self.new_win)
        
    def logout(self):
        op = messagebox.askyesno("Logout Confirmation", "Do you really want to log out?", parent=self.root)
        if op == True:
            # Destroys dashboard window. If you have a login screen later, you can link it here.
            self.root.destroy()

    def exit_app(self):
        op = messagebox.askyesno("Exit Confirmation", "Do you really want to exit the application?", parent=self.root)
        if op == True:
            self.root.destroy()
        
    def logout(self):
        op = messagebox.askyesno("Logout Confirmation", "Do you really want to log out?", parent=self.root)
        if op == True:
            self.root.destroy()  
            import os
            os.system("python login.py")


if __name__ == "__main__":
    root = Tk()
    obj = RMS(root)
    root.mainloop()