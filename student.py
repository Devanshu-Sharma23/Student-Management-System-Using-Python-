from tkinter import *
from tkinter import ttk
import sqlite3
from tkinter import messagebox
from PIL import Image, ImageTk

class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1200x500+80+150")
        self.root.config(bg="white")
        
        # 1. Declare Form Variables
        self.setup_variables()
        
        # 2. Render GUI Components (Labels, Entries, ComboBoxes)
        self.create_form_widgets()
        
        # 3. Fetch Active Courses from DB to Populate ComboBox
        self.fetch_course()
        
        # 4. Render Search Bar & Treeview Grid
        self.create_data_grid()
        
        # 5. Fetch Active Data on Startup
        self.show_records()

    def setup_variables(self):
        """Initializes all Tkinter string variables for data binding."""
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_course = StringVar()
        self.var_admission = StringVar()
        self.var_state = StringVar()
        self.var_city = StringVar()
        self.var_pin = StringVar()
        self.var_search = StringVar()
        self.course_list = ["Select"]

    def create_form_widgets(self):
        """Builds the left-side entry form and control buttons."""
        # Title Banner
        title = Label(self.root, text="Manage Student Details", font=("goudy old style", 20, "bold"), bg="#0f5257", fg="white")
        title.place(x=10, y=15, width=580, height=40)

        # Row 1: Roll No & DOB
        Label(self.root, text="Roll No.", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=75)
        self.txt_roll = Entry(self.root, textvariable=self.var_roll, font=("goudy old style", 15), bg="#fdfae6")
        self.txt_roll.place(x=100, y=75, width=150)

        Label(self.root, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=265, y=75)
        Entry(self.root, textvariable=self.var_dob, font=("goudy old style", 15), bg="#fdfae6").place(x=415, y=75, width=175)

        # Row 2: Name & Contact
        Label(self.root, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=120)
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="#fdfae6").place(x=100, y=120, width=150)

        Label(self.root, text="Contact No.", font=("goudy old style", 15, "bold"), bg="white").place(x=265, y=120)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="#fdfae6").place(x=415, y=120, width=175)

        # Row 3: Email & Course Selection
        Label(self.root, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=165)
        Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15), bg="#fdfae6").place(x=100, y=165, width=150)

        Label(self.root, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=265, y=165)
        self.cmb_course = ttk.Combobox(self.root, textvariable=self.var_course, values=self.course_list, font=("goudy old style", 13), state="readonly", justify=CENTER)
        self.cmb_course.place(x=415, y=165, width=175)
        self.cmb_course.current(0)

        # Row 4: Gender & Admission Date
        Label(self.root, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=210)
        self.cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender, values=("Select Gender", "Male", "Female", "Other"), font=("goudy old style", 13), state="readonly", justify=CENTER)
        self.cmb_gender.place(x=100, y=210, width=150)
        self.cmb_gender.current(0)

        Label(self.root, text="Admission", font=("goudy old style", 15, "bold"), bg="white").place(x=265, y=210)
        Entry(self.root, textvariable=self.var_admission, font=("goudy old style", 15), bg="#fdfae6").place(x=415, y=210, width=175)

        # Row 5: State, City & Pin
        Label(self.root, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=255)
        Entry(self.root, textvariable=self.var_state, font=("goudy old style", 15), bg="#fdfae6").place(x=100, y=255, width=130)

        Label(self.root, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=240, y=255)
        Entry(self.root, textvariable=self.var_city, font=("goudy old style", 15), bg="#fdfae6").place(x=290, y=255, width=130)

        Label(self.root, text="Pin Code", font=("goudy old style", 15, "bold"), bg="white").place(x=430, y=255)
        Entry(self.root, textvariable=self.var_pin, font=("goudy old style", 15), bg="#fdfae6").place(x=520, y=255, width=70)

        # Row 6: Address Box
        Label(self.root, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=300)
        self.txt_address = Text(self.root, font=("goudy old style", 15), bg="#fdfae6")
        self.txt_address.place(x=100, y=300, width=490, height=100)

        # CRUD Control Buttons
        Button(self.root, text="Save", font=("goudy old style", 14, "bold"), bg="#0080ff", fg="white", cursor="hand2", command=self.add_record).place(x=100, y=415, width=115, height=35)
        Button(self.root, text="Update", font=("goudy old style", 14, "bold"), bg="#4caf50", fg="white", cursor="hand2", command=self.update_record).place(x=225, y=415, width=115, height=35)
        Button(self.root, text="Delete", font=("goudy old style", 14, "bold"), bg="#ff4d4d", fg="white", cursor="hand2", command=self.delete_record).place(x=350, y=415, width=115, height=35)
        Button(self.root, text="Clear", font=("goudy old style", 14, "bold"), bg="#546e7a", fg="white", cursor="hand2", command=self.clear_form).place(x=475, y=415, width=115, height=35)

    def create_data_grid(self):
        """Builds the search functionality and the interactive table frame."""
        Label(self.root, text="Search | Roll No.", font=("goudy old style", 16, "bold"), bg="white").place(x=620, y=15)
        Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15), bg="#fdfae6").place(x=780, y=15, width=180, height=30)
        Button(self.root, text="Search", font=("goudy old style", 14, "bold"), bg="#00a2ff", fg="white", cursor="hand2", command=self.search_record).place(x=975, y=15, width=120, height=30)

        # Treeview Container
        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.place(x=620, y=65, width=475, height=385)

        scrolly = Scrollbar(table_frame, orient=VERTICAL)
        scrollx = Scrollbar(table_frame, orient=HORIZONTAL)

        self.StudentTable = ttk.Treeview(table_frame, columns=("roll", "name", "email", "gender", "dob"), xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.StudentTable.xview)
        scrolly.config(command=self.StudentTable.yview)

        self.StudentTable.heading("roll", text="Roll No.")
        self.StudentTable.heading("name", text="Name")
        self.StudentTable.heading("email", text="Email")
        self.StudentTable.heading("gender", text="Gender")
        self.StudentTable.heading("dob", text="D.O.B")
        self.StudentTable["show"] = "headings"
        
        self.StudentTable.column("roll", width=70)
        self.StudentTable.column("name", width=90)
        self.StudentTable.column("email", width=120)
        self.StudentTable.column("gender", width=70)
        self.StudentTable.column("dob", width=90)
        self.StudentTable.pack(fill=BOTH, expand=1)
        
        # Row Select Event Binding
        self.StudentTable.bind("<ButtonRelease-1>", self.get_data)

    # ==================== DATABASE CRUD OPERATIONS ====================

    def fetch_course(self):
        """Fetches dynamic course list data straight from database."""
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT name FROM course")
            rows = cur.fetchall()
            self.course_list = ["Select"]
            if len(rows) > 0:
                for row in rows:
                    self.course_list.append(row[0])
            self.cmb_course['values'] = self.course_list
        except Exception as ex:
            messagebox.showerror("Error", f"Fetch Course Error: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def add_record(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Roll Number is required", parent=self.root)
                return
            cur.execute("SELECT * FROM student WHERE roll=?", (self.var_roll.get(),))
            if cur.fetchone() is not None:
                messagebox.showerror("Error", "Roll Number already exists", parent=self.root)
                return
            
            cur.execute("INSERT INTO student(roll, name, email, gender, dob, contact, course, admission, state, city, pin, address) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (
                self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                self.var_dob.get(), self.var_contact.get(), self.var_course.get(), self.var_admission.get(),
                self.var_state.get(), self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", END)
            ))
            con.commit()
            messagebox.showinfo("Success", "Student Registered Successfully", parent=self.root)
            self.show_records()
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}")
        finally:
            con.close()

    def show_records(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM student")
            rows = cur.fetchall()
            self.StudentTable.delete(*self.StudentTable.get_children())
            for row in rows:
                self.StudentTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Fetch Error: {str(ex)}")
        finally:
            con.close()

    def get_data(self, ev):
        self.txt_roll.config(state='readonly')
        r = self.StudentTable.focus()
        content = self.StudentTable.item(r)
        row = content['values']
        if row:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            cur.execute("SELECT * FROM student WHERE roll=?", (row[0],))
            full_row = cur.fetchone()
            con.close()
            
            if full_row:
                self.var_roll.set(full_row[0])
                self.var_name.set(full_row[1])
                self.var_email.set(full_row[2])
                self.var_gender.set(full_row[3])
                self.var_dob.set(full_row[4])
                self.var_contact.set(full_row[5])
                self.var_admission.set(full_row[6])
                self.var_course.set(full_row[7])
                self.var_state.set(full_row[8])
                self.var_city.set(full_row[9])
                self.var_pin.set(full_row[10])
                self.txt_address.delete('1.0', END)
                self.txt_address.insert(END, full_row[11])

    def update_record(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Select a record to update", parent=self.root)
                return
            cur.execute("UPDATE student SET name=?, email=?, gender=?, dob=?, contact=?, course=?, admission=?, state=?, city=?, pin=?, address=? WHERE roll=?", (
                self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
                self.var_contact.get(), self.var_course.get(), self.var_admission.get(), self.var_state.get(),
                self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", END), self.var_roll.get()
            ))
            con.commit()
            messagebox.showinfo("Success", "Student Record Updated", parent=self.root)
            self.show_records()
        except Exception as ex:
            messagebox.showerror("Error", f"Update Error: {str(ex)}")
        finally:
            con.close()

    def delete_record(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Select a record to delete", parent=self.root)
                return
            confirm = messagebox.askyesno("Confirm", "Do you really want to delete this record?", parent=self.root)
            if confirm:
                cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
                con.commit()
                messagebox.showinfo("Success", "Record deleted successfully", parent=self.root)
                self.clear_form()
        except Exception as ex:
            messagebox.showerror("Error", f"Delete Error: {str(ex)}")
        finally:
            con.close()

    def search_record(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM student WHERE roll=?", (self.var_search.get(),))
            row = cur.fetchone()
            if row is not None:
                self.StudentTable.delete(*self.StudentTable.get_children())
                self.StudentTable.insert('', END, values=row)
            else:
                messagebox.showerror("Error", "No records matched this Roll Number", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Search Error: {str(ex)}")
        finally:
            con.close()

    def clear_form(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_contact.set("")
        self.var_course.set("Select")
        self.var_admission.set("")
        self.var_state.set("")
        self.var_city.set("")
        self.var_pin.set("")
        self.var_search.set("")
        self.txt_address.delete('1.0', END)
        self.txt_roll.config(state="normal")
        self.fetch_course()
        self.show_records()

if __name__ == "__main__":
    root = Tk()
    app = StudentClass(root)
    root.mainloop() 