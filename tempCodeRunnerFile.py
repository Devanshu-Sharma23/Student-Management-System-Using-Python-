from tkinter import *
from tkinter import ttk
import sqlite3
from tkinter import messagebox
from PIL import Image, ImageTk

class CourseClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="white")
        self.root.focus_force()

        #--- title---
        title = Label(self.root, text="Manage Course Details", font=("goudy old style", 20, "bold"), bg="#033054", fg="white")
        title.place(x=10, y=15, width=1180, height=35)
        
        # ===== Variables =====
        self.var_name = StringVar()
        self.var_duration = StringVar()
        self.var_charges = StringVar()
        self.var_search = StringVar()

        # ===== Left Side =====
        lbl_course = Label(self.root, text="Course Name", font=("goudy old style", 15, "bold"), bg="white")
        lbl_course.place(x=10, y=80)

        lbl_duration = Label(self.root, text="Duration", font=("goudy old style", 15, "bold"), bg="white")
        lbl_duration.place(x=10, y=130)

        lbl_charges = Label(self.root, text="Charges", font=("goudy old style", 15, "bold"), bg="white")
        lbl_charges.place(x=10, y=180)

        lbl_desc = Label(self.root, text="Description", font=("goudy old style", 15, "bold"), bg="white")
        lbl_desc.place(x=10, y=230)

        self.txt_desc = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_desc.place(x=150, y=230, width=500, height=120)

        # ===== Input Fields =====
        self.txt_course = Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow")
        self.txt_course.place(x=150, y=80, width=300)

        self.txt_duration = Entry(self.root, textvariable=self.var_duration, font=("goudy old style", 15), bg="lightyellow")
        self.txt_duration.place(x=150, y=130, width=300)

        self.txt_charges = Entry(self.root, textvariable=self.var_charges, font=("goudy old style", 15), bg="lightyellow")
        self.txt_charges.place(x=150, y=180, width=300)

        # ===== Buttons Linked to Commands =====
        btn_save = Button(self.root, text="Save", font=("goudy old style", 15, "bold"), bg="#2196f3", fg="white", cursor="hand2", command=self.add)
        btn_save.place(x=150, y=400, width=120, height=40)

        btn_update = Button(self.root, text="Update", font=("goudy old style", 15, "bold"), bg="#4caf50", fg="white", cursor="hand2", command=self.update)
        btn_update.place(x=290, y=400, width=120, height=40)

        btn_delete = Button(self.root, text="Delete", font=("goudy old style", 15, "bold"), bg="#ff5722", fg="white", cursor="hand2", command=self.delete)
        btn_delete.place(x=430, y=400, width=120, height=40)

        btn_clear = Button(self.root, text="Clear", font=("goudy old style", 15, "bold"), bg="#607d8b", fg="white", cursor="hand2", command=self.clear)
        btn_clear.place(x=570, y=400, width=120, height=40)

        # ===== Search Section =====
        lbl_search = Label(self.root, text="Course Name", font=("goudy old style", 15, "bold"), bg="white")
        lbl_search.place(x=720, y=80)

        self.txt_search = Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15), bg="lightyellow")
        self.txt_search.place(x=860, y=80, width=180)

        # FIXED: Added command=self.search
        btn_search = Button(self.root, text="Search", font=("goudy old style", 15, "bold"), bg="#03a9f4", fg="white", cursor="hand2", command=self.search)
        btn_search.place(x=1050, y=78, width=120, height=35)

        # ===== Table =====
        frame = Frame(self.root, bd=2, relief=RIDGE)
        frame.place(x=700, y=130, width=480, height=320)

        scrolly = Scrollbar(frame, orient=VERTICAL)
        scrollx = Scrollbar(frame, orient=HORIZONTAL)

        self.CourseTable = ttk.Treeview(
            frame,
            columns=("cid", "name", "duration", "charges", "desc"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("cid", text="Course ID")
        self.CourseTable.heading("name", text="Course Name")
        self.CourseTable.heading("duration", text="Duration")
        self.CourseTable.heading("charges", text="Charges")
        self.CourseTable.heading("desc", text="Description")

        self.CourseTable["show"] = "headings"

        self.CourseTable.column("cid", width=80)
        self.CourseTable.column("name", width=120)
        self.CourseTable.column("duration", width=100)
        self.CourseTable.column("charges", width=100)
        self.CourseTable.column("desc", width=250)

        self.CourseTable.pack(fill=BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

#--------------------------------------------------------------------------------------------
    def get_data(self, ev):
        r = self.CourseTable.focus()
        content = self.CourseTable.item(r)
        row = content["values"]

        if row:
            self.var_name.set(row[1])
            self.var_duration.set(row[2])
            self.var_charges.set(row[3])
            self.txt_desc.delete('1.0', END)
            self.txt_desc.insert(END, row[4])

    def show(self):
        con = sqlite3.connect("RMS.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course")
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert("", END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def add(self):
        con = sqlite3.connect('RMS.db')
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Course Name must be required", parent=self.root)
            else:
                cur.execute("select * from course where name=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Error", "Course Name already present", parent=self.root)
                else:
                    cur.execute("INSERT INTO course (name,duration,charges,description) VALUES (?,?,?,?)",
                        (
                            self.var_name.get(),
                            self.var_duration.get(),
                            self.var_charges.get(),
                            self.txt_desc.get("1.0", END).strip()
                        )
                    )
                    con.commit()
                    messagebox.showinfo("Success", "Course added successfully", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def update(self):
        con = sqlite3.connect('RMS.db')
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Course Name is required", parent=self.root)
                return

            cur.execute("SELECT * FROM course WHERE name=?", (self.var_name.get(),))
            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Please select a course from the list first", parent=self.root)
            else:
                cur.execute("""
                    UPDATE course
                    SET duration=?,
                        charges=?,
                        description=?
                    WHERE name=?
                """, (
                    self.var_duration.get(),
                    self.var_charges.get(),
                    self.txt_desc.get("1.0", END).strip(),
                    self.var_name.get()
                ))
                con.commit()
                messagebox.showinfo("Success", "Course Updated Successfully", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def delete(self):
        con = sqlite3.connect('RMS.db')
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Course Name is required to delete", parent=self.root)
                return
            
            cur.execute("SELECT * FROM course WHERE name=?", (self.var_name.get(),))
            row = cur.fetchone()
            
            if row is None:
                messagebox.showerror("Error", "Select a valid Course from the list to delete", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you really want to delete this course?", parent=self.root)
                if op == True:
                    cur.execute("DELETE FROM course WHERE name=?", (self.var_name.get(),))
                    con.commit()
                    messagebox.showinfo("Delete", "Course Deleted Successfully", parent=self.root)
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    # NEW: Search Functionality
    def search(self):
        con = sqlite3.connect('RMS.db')
        cur = con.cursor()
        try:
            if self.var_search.get() == "":
                messagebox.showerror("Error", "Search field cannot be empty", parent=self.root)
                return
            
            # Use LIKE syntax so typing 'Py' will search and find 'Python'
            cur.execute("SELECT * FROM course WHERE name LIKE ?", ('%' + self.var_search.get() + '%',))
            rows = cur.fetchall()
            
            # Clear old content from the table
            self.CourseTable.delete(*self.CourseTable.get_children())
            
            if len(rows) != 0:
                for row in rows:
                    self.CourseTable.insert("", END, values=row)
            else:
                messagebox.showinfo("No Results", "No matching course found!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear(self):
        self.var_name.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.var_search.set("")
        self.txt_desc.delete('1.0', END)
        self.show()

if __name__ == "__main__":
    root = Tk()
    obj = CourseClass(root)
    root.mainloop()