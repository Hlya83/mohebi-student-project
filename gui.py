import tkinter as tk
from tkinter import messagebox
import students as st
import charts


def open_manager():
    root = tk.Tk()
    root.title("Student Manager")
    root.geometry("500x400")

    tk.Label(root, text="Name:").pack(pady=5)
    entry_name = tk.Entry(root, width=20)
    entry_name.pack(pady=5)

    tk.Label(root, text="Height (m):").pack(pady=5)
    entry_height = tk.Entry(root, width=20)
    entry_height.pack(pady=5)

    tk.Label(root, text="Weight (kg):").pack(pady=5)
    entry_weight = tk.Entry(root, width=20)
    entry_weight.pack(pady=5)

    def add_student():
        name = entry_name.get()
        try:
            height = float(entry_height.get())
            weight = float(entry_weight.get())
        except ValueError:
            messagebox.showerror("Error", "You need to import Digit")
            return

        student = {"name": name,
                   "height": height,
                   "weight": weight}
        st.students.append(student)
        messagebox.showinfo("Done", "Student added")

    def show_average():
        messagebox.showinfo(
            "Average height",
            str(st.average_height())
        )

    def show_bmi():
        messagebox.showinfo(
            "BMI",
            str(st.bmi_calculate())
        )

    def show_charts():
        if len(st.students) == 0:
            messagebox.showwarning(
                "Warning",
                "No data available!"
            )
            return

        chart_window = tk.Toplevel(root)
        chart_window.title("Student Charts")
        chart_window.geometry("300x200")

        tk.Button(
            chart_window,
            text="Average Height and Weight",
            command=charts.show_averages
        ).pack(pady=5)

        tk.Button(
            chart_window,
            text="Students Heights",
            command=charts.show_heights
        ).pack(pady=5)

        tk.Button(
            chart_window,
            text="Students Weights",
            command=charts.show_weights
        ).pack(pady=5)

    tk.Button(root, text="Add student", command=add_student).pack(pady=5)
    tk.Button(root, text="Average height", command=show_average).pack(pady=5)
    tk.Button(root, text="BMI", command=show_bmi).pack(pady=5)
    tk.Button(root, text="Charts", command=show_charts).pack(pady=5)

    root.mainloop()


def run():
    # Create the main window
    root = tk.Tk()
    root.title("Student Login")
    root.geometry("500x400")

    # Function to validate login
    def validate_login():
        username = username_entry.get()
        password = password_entry.get()

        # Example: hard-coded credentials for demonstration
        if username == "student" and password == "12345":
            messagebox.showinfo("Login Successful", "Welcome, Student!")
            root.destroy()
            open_manager()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    # Username label and entry
    tk.Label(root, text="Username:").pack(pady=5)
    username_entry = tk.Entry(root, width=20)
    username_entry.pack(pady=5)

    # Password label and entry
    tk.Label(root, text="Password:").pack(pady=5)
    password_entry = tk.Entry(root, width=20, show="*")
    password_entry.pack(pady=5)

    # Login button
    tk.Button(root, text="Login", command=validate_login).pack(pady=10)

    # Start the event loop
    root.mainloop()
