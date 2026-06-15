import sqlite3
from tkinter import *
from tkinter import messagebox, ttk
from PIL import Image, ImageTk


class ResultClass:

    def __init__(self, root):
        self.root = root
        self.root.title("Result Management System")
        self.root.geometry("1200x500+80+150")
        self.root.config(bg="white")

        # Create Database Table on initialization if it doesn't exist
        self.init_db()

        # --- Form Variables ---
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_course = StringVar()
        self.var_marks = StringVar()
        self.var_full_marks = StringVar()
        self.roll_list = []

        # Header Title Banner
        title = Label(
            self.root,
            text="Add Student Result",
            font=("goudy old style", 24, "bold"),
            bg="#ff9800",
            fg="#222222",
        )
        title.place(x=10, y=15, width=1180, height=50)

        # ==================== LEFT AREA: GRADES ENTRY FORM ====================

        # Labels
        Label(
            self.root,
            text="Select Student",
            font=("goudy old style", 15, "bold"),
            bg="white",
        ).place(x=50, y=100)
        Label(
            self.root,
            text="Name",
            font=("goudy old style", 15, "bold"),
            bg="white",
        ).place(x=50, y=160)
        Label(
            self.root,
            text="Course",
            font=("goudy old style", 15, "bold"),
            bg="white",
        ).place(x=50, y=220)
        Label(
            self.root,
            text="Marks Obtained",
            font=("goudy old style", 15, "bold"),
            bg="white",
        ).place(x=50, y=280)
        Label(
            self.root,
            text="Full Marks",
            font=("goudy old style", 15, "bold"),
            bg="white",
        ).place(x=50, y=340)

        # Input Components
        self.cmb_student = ttk.Combobox(
            self.root,
            textvariable=self.var_roll,
            values=self.roll_list,
            font=("goudy old style", 13),
            state="readonly",
            justify=CENTER,
        )
        self.cmb_student.place(x=250, y=100, width=150, height=28)
        self.cmb_student.set("Select")

        # Search Button
        btn_search = Button(
            self.root,
            text="Search",
            font=("goudy old style", 13, "bold"),
            bg="#00a2ff",
            fg="white",
            cursor="hand2",
            command=self.search_student,
        )
        btn_search.place(x=415, y=100, width=100, height=28)

        # Read-Only Fields (Auto-populated via Search)
        self.txt_name = Entry(
            self.root,
            textvariable=self.var_name,
            font=("goudy old style", 15),
            bg="#e0e0e0",
            state="readonly",
        )
        self.txt_name.place(x=250, y=160, width=265)

        self.txt_course = Entry(
            self.root,
            textvariable=self.var_course,
            font=("goudy old style", 15),
            bg="#e0e0e0",
            state="readonly",
        )
        self.txt_course.place(x=250, y=220, width=265)

        # Editable Form Entries (Light Yellow Background Tint)
        txt_marks = Entry(
            self.root,
            textvariable=self.var_marks,
            font=("goudy old style", 15),
            bg="#fdfae6",
        )
        txt_marks.place(x=250, y=280, width=265)

        txt_full_marks = Entry(
            self.root,
            textvariable=self.var_full_marks,
            font=("goudy old style", 15),
            bg="#fdfae6",
        )
        txt_full_marks.place(x=250, y=340, width=265)

        # Actions Buttons
        btn_submit = Button(
            self.root,
            text="Submit",
            font=("goudy old style", 15, "bold"),
            bg="#7bed9f",
            fg="black",
            cursor="hand2",
            command=self.add_result,
        )
        btn_submit.place(x=250, y=410, width=120, height=35)

        btn_clear = Button(
            self.root,
            text="Clear",
            font=("goudy old style", 15, "bold"),
            bg="#cbd5e1",
            fg="black",
            cursor="hand2",
            command=self.clear_form,
        )
        btn_clear.place(x=385, y=410, width=120, height=35)

        # ==================== RIGHT AREA: GRAPHIC IMAGE HANDLER ====================

        try:
            # Look for local image file asset first
            self.raw_img = Image.open("images/result.png")
            self.resized_img = self.raw_img.resize((600, 360), Image.LANCZOS)
            self.photo_img = ImageTk.PhotoImage(self.resized_img)
            self.image_label = Label(self.root, bg="white", bd=0, image=self.photo_img)
            self.image_label.place(x=560, y=90, width=600, height=360)
        except Exception:
            # Fallback Option: Generates a beautiful vector dashboard illustration directly inside the app
            self.draw_vector_fallback()

        # Load standard active student roll sequence data inside ComboBox dropdown
        self.fetch_student_rolls()

    # ==================== VECTOR FALLBACK COMPONENT ====================

    def draw_vector_fallback(self):
        """Draws a professional, programmatically rendered replication of the dashboard graphic."""
        canvas = Canvas(self.root, bg="#5ac3d6", bd=0, highlightthickness=0)
        canvas.place(x=560, y=90, width=600, height=360)
        
        # 1. Floating Lightbulb (Top Right)
        canvas.create_oval(490, 35, 525, 70, fill="#ffd166", outline="#f1a706", width=2)
        canvas.create_rectangle(501, 69, 514, 76, fill="#94a3b8", outline="")

        # 2. Stacked Books (Right Side)
        # Blue Book (Bottom)
        canvas.create_rectangle(380, 215, 550, 250, fill="#1d3557", outline="")
        canvas.create_rectangle(535, 220, 550, 245, fill="white", outline="")
        # Green Book (Middle)
        canvas.create_rectangle(365, 175, 535, 210, fill="#2ec4b6", outline="")
        canvas.create_rectangle(520, 180, 535, 205, fill="white", outline="")
        # Red Book (Top)
        canvas.create_rectangle(385, 135, 540, 170, fill="#e63946", outline="")
        canvas.create_rectangle(525, 140, 540, 165, fill="white", outline="")

        # 3. Laptop Computer Base & Bezel
        canvas.create_rectangle(70, 60, 410, 270, fill="#1e293b", outline="#0f172a", width=3)
        canvas.create_rectangle(85, 75, 395, 255, fill="#ffb703", outline="")
        
        # Display Screen Split Accent Background
        canvas.create_polygon(85, 255, 395, 140, 395, 255, fill="#fb8500", outline="")
        
        # Red Central Results Banner
        canvas.create_rectangle(120, 130, 360, 200, fill="#e63946", outline="")
        canvas.create_text(240, 165, text="Results", font=("goudy old style", 34, "bold"), fill="white")
        
        # Lower Laptop Deck (Keyboard Plate)
        canvas.create_polygon(40, 270, 440, 270, 410, 300, 70, 300, fill="#475569", outline="#334155")
        canvas.create_rectangle(210, 288, 270, 297, fill="#334155", outline="")

        # 4. Graduation Mortarboard Cap (Perched on Laptop Corner)
        canvas.create_rectangle(75, 110, 125, 135, fill="#1e293b", outline="")
        canvas.create_polygon(20, 100, 100, 70, 180, 100, 100, 130, fill="#0f172a", outline="")
        # Tassel Accent
        canvas.create_line(100, 100, 60, 125, fill="#ffb703", width=2)
        canvas.create_oval(56, 123, 64, 131, fill="#ffb703", outline="")

        # 5. Open Book at the Base
        canvas.create_polygon(340, 290, 420, 250, 420, 310, 340, 350, fill="white", outline="#cbd5e1")
        canvas.create_polygon(420, 250, 500, 290, 500, 350, 420, 310, fill="#f8fafc", outline="#cbd5e1")
        canvas.create_line(410, 270, 445, 335, fill="#ffb703", width=4) # Pencil marker

        # Retain reference variables in memory
        self.graphic_canvas = canvas

    # ==================== CONTROLLER BACKEND LOGIC ====================

    def init_db(self):
        """Initializes database connections and creates the results matrix schema."""
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS result(
                        rid INTEGER PRIMARY KEY AUTOINCREMENT,
                        roll TEXT,
                        name TEXT,
                        course TEXT,
                        marks TEXT,
                        full_marks TEXT)"""
        )
        con.commit()
        con.close()

    def fetch_student_rolls(self):
        """Fetches active identification rolls directly from the students records table."""
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT roll FROM student")
            rows = cur.fetchall()
            self.roll_list = [str(row[0]) for row in rows]
            self.cmb_student["values"] = self.roll_list
        except Exception as ex:
            messagebox.showerror(
                "Error", f"Failed fetching student sequences: {str(ex)}"
            )
        finally:
            con.close()

    def search_student(self):
        """Searches for a student by roll number to auto-populate Name and Course fields."""
        if self.var_roll.get() == "Select" or self.var_roll.get() == "":
            messagebox.showerror(
                "Error", "Please select a target Roll Number first", parent=self.root
            )
            return

        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute(
                "SELECT name, course FROM student WHERE roll=?",
                (self.var_roll.get(),),
            )
            row = cur.fetchone()
            if row is not None:
                # Update tracking text vars
                self.var_name.set(row[0])
                self.var_course.set(row[1])
            else:
                messagebox.showerror(
                    "Error", "No records matched this Student reference ID", parent=self.root
                )
        except Exception as ex:
            messagebox.showerror("Error", f"Search error exception: {str(ex)}")
        finally:
            con.close()

    def add_result(self):
        """Validates and saves the student's marks to the result table."""
        if self.var_name.get() == "":
            messagebox.showerror(
                "Error",
                "Please search and select a student record profile first",
                parent=self.root,
            )
            return
        if self.var_marks.get() == "" or self.var_full_marks.get() == "":
            messagebox.showerror(
                "Error", "Marks fields are required input data points", parent=self.root
            )
            return

        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            # Check for existing grade sheet submissions to update instead of stacking duplicates
            cur.execute(
                "SELECT * FROM result WHERE roll=? AND course=?",
                (self.var_roll.get(), self.var_course.get()),
            )
            if cur.fetchone() is not None:
                messagebox.showerror(
                    "Error",
                    "A scorecard tracking sheet already exists for this entry reference",
                    parent=self.root,
                )
                return

            cur.execute(
                "INSERT INTO result (roll, name, course, marks, full_marks) VALUES (?,?,?,?,?)",
                (
                    self.var_roll.get(),
                    self.var_name.get(),
                    self.var_course.get(),
                    self.var_marks.get(),
                    self.var_full_marks.get(),
                ),
            )
            con.commit()
            messagebox.showinfo(
                "Success", "Student Grade Report Submitted Successfully", parent=self.root
            )
            self.clear_form()
        except Exception as ex:
            messagebox.showerror("Error", f"Failed saving records: {str(ex)}")
        finally:
            con.close()

    def clear_form(self):
        """Resets all input components and dropdown fields."""
        self.var_roll.set("Select")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marks.set("")
        self.var_full_marks.set("")
        self.fetch_student_rolls()


if __name__ == "__main__":
    root = Tk()
    app = ResultClass(root)
    root.mainloop()