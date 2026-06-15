import sqlite3
from tkinter import *
from tkinter import messagebox, ttk


class ViewResultClass:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x500+80+150")
        self.root.config(bg="white")

        # --- Form Variables ---
        self.var_search = StringVar()

        # Header Title Banner
        title = Label(
            self.root,
            text="View Student Results",
            font=("goudy old style", 24, "bold"),
            bg="#ff9800",
            fg="#222222",
        )
        title.place(x=10, y=15, width=1180, height=50)

        # ==================== SEARCH BAR LAYER ====================
        
        lbl_search = Label(
            self.root,
            text="Search By | Roll No.",
            font=("goudy old style", 18, "bold"),
            bg="white",
        )
        lbl_search.place(x=240, y=100)

        txt_search = Entry(
            self.root,
            textvariable=self.var_search,
            font=("goudy old style", 15),
            bg="#fdfae6",
            bd=1,
            relief=SOLID,
        )
        txt_search.place(x=460, y=103, width=150, height=28)

        btn_search = Button(
            self.root,
            text="Search",
            font=("goudy old style", 14, "bold"),
            bg="#00a2ff",
            fg="white",
            cursor="hand2",
            bd=0,
            command=self.search_record,
        )
        btn_search.place(x=630, y=101, width=100, height=30)

        btn_clear = Button(
            self.root,
            text="Clear",
            font=("goudy old style", 14, "bold"),
            bg="#7f8c8d",
            fg="white",
            cursor="hand2",
            bd=0,
            command=self.clear_form,
        )
        btn_clear.place(x=745, y=101, width=100, height=30)

        # ==================== DATA TREEVIEW GRID ====================
        
        table_frame = Frame(self.root, bd=1, relief=SOLID, bg="white")
        table_frame.place(x=140, y=170, width=920, height=220)

        # Scrollbar configurations
        scrolly = Scrollbar(table_frame, orient=VERTICAL)
        scrollx = Scrollbar(table_frame, orient=HORIZONTAL)

        # Treeview Configuration matching the 6 layout columns exactly
        self.ResultTable = ttk.Treeview(
            table_frame,
            columns=("roll", "name", "course", "marks", "full_marks", "percentage"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set,
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.ResultTable.xview)
        scrolly.config(command=self.ResultTable.yview)

        # Row Header Assignment
        self.ResultTable.heading("roll", text="Roll No")
        self.ResultTable.heading("name", text="Name")
        self.ResultTable.heading("course", text="Course")
        self.ResultTable.heading("marks", text="Marks Obtained")
        self.ResultTable.heading("full_marks", text="Total Marks")
        self.ResultTable.heading("percentage", text="Percentage")
        self.ResultTable["show"] = "headings"

        # Width and Alignment Settings
        self.ResultTable.column("roll", width=120, anchor=CENTER)
        self.ResultTable.column("name", width=160, anchor=CENTER)
        self.ResultTable.column("course", width=160, anchor=CENTER)
        self.ResultTable.column("marks", width=150, anchor=CENTER)
        self.ResultTable.column("full_marks", width=150, anchor=CENTER)
        self.ResultTable.column("percentage", width=150, anchor=CENTER)
        
        self.ResultTable.pack(fill=BOTH, expand=1)

        # Treeview Custom Layout Styling to create clean grid lines
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", font=("goudy old style", 13, "bold"), background="#ffffff")
        style.configure("Treeview", font=("goudy old style", 12), rowheight=32, background="#ffffff", fieldbackground="#ffffff")

        # ==================== LOWER CONTROL ACTION ====================
        
        btn_delete = Button(
            self.root,
            text="Delete",
            font=("goudy old style", 15, "bold"),
            bg="#f44336",
            fg="white",
            cursor="hand2",
            bd=0,
            command=self.delete_record,
        )
        btn_delete.place(x=525, y=415, width=150, height=35)

        # Auto-fetch records on initialization window link
        self.show_all_records()

    # ==================== DATABASE CRUD OPERATIONS ====================

    def show_all_records(self):
        """Fetches active scorecards from database and computes percentages dynamically."""
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            # Ensure database matrix table profile context exists safely
            cur.execute("CREATE TABLE IF NOT EXISTS result(rid INTEGER PRIMARY KEY AUTOINCREMENT, roll TEXT, name TEXT, course TEXT, marks TEXT, full_marks TEXT)")
            
            cur.execute("SELECT roll, name, course, marks, full_marks FROM result")
            rows = cur.fetchall()
            self.ResultTable.delete(*self.ResultTable.get_children())
            
            for row in rows:
                try:
                    obtained = float(row[3])
                    total = float(row[4])
                    percentage = f"{(obtained / total) * 100:.2f}%" if total > 0 else "0.00%"
                except (ValueError, ZeroDivisionError):
                    percentage = "0.00%"

                # Pack values to include calculated field array metric
                display_row = (row[0], row[1], row[2], row[3], row[4], percentage)
                self.ResultTable.insert("", END, values=display_row)
        except Exception as ex:
            messagebox.showerror("Error", f"Failed fetching scorecard database values: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def search_record(self):
        """Filters tracking table view scope relative to individual student identification roll."""
        if self.var_search.get() == "":
            messagebox.showerror("Error", "Please enter a Roll Number to filter search records", parent=self.root)
            return

        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT roll, name, course, marks, full_marks FROM result WHERE roll=?", (self.var_search.get(),))
            row = cur.fetchone()
            
            if row is not None:
                self.ResultTable.delete(*self.ResultTable.get_children())
                try:
                    percentage = f"{(float(row[3]) / float(row[4])) * 100:.2f}%"
                except Exception:
                    percentage = "0.00%"
                
                display_row = (row[0], row[1], row[2], row[3], row[4], percentage)
                self.ResultTable.insert("", END, values=display_row)
            else:
                messagebox.showerror("Error", "No student results found matching this Roll Number", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Search operational failure exception: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def delete_record(self):
        """Deletes selected scorecard entries entirely from tracking indexes."""
        selected_item = self.ResultTable.focus()
        if not selected_item:
            messagebox.showerror("Error", "Please select a row record from the table grid first", parent=self.root)
            return

        row_values = self.ResultTable.item(selected_item)["values"]
        roll_no = row_values[0]

        confirm = messagebox.askyesno("Confirm", f"Do you really want to delete the result for Roll No: {roll_no}?", parent=self.root)
        if confirm:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            try:
                cur.execute("DELETE FROM result WHERE roll=?", (str(roll_no),))
                con.commit()
                messagebox.showinfo("Success", "Student result dropped successfully", parent=self.root)
                self.clear_form()
            except Exception as ex:
                messagebox.showerror("Error", f"Database delete action failure: {str(ex)}", parent=self.root)
            finally:
                con.close()

    def clear_form(self):
        """Resets tracking variables and pulls data metrics context updates."""
        self.var_search.set("")
        self.show_all_records()


if __name__ == "__main__":
    root = Tk()
    app = ViewResultClass(root)
    root.mainloop()