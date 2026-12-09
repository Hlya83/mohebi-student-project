
import tkinter as tk
from tkinter import messagebox
import students as st
import charts


# Colors and fonts
BG = "#1e293b"
FG = "#f1f5f9"
BUTTON = "#3b82f6"
BUTTON_HOVER = "#2563eb"
ENTRY_BG = "#ffffff"

FONT = ("Arial", 11)
TITLE_FONT = ("Arial", 18, "bold")


def style_button(button):
    button.config(
        font=FONT,
        bg=BUTTON,
        fg="white",
        activebackground=BUTTON_HOVER,
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        padx=10,
        pady=5
    )


def open_manager():
    root = tk.Tk()
    root.title("Student Manager")
    root.geometry("500x450")
    root.configure(bg=BG)

    tk.Label(
        root, text="Student Manager",
        font=TITLE_FONT, bg=BG, fg=FG
    ).pack(pady=15)

    tk.Label(root, text="Name:", font=FONT, bg=BG, fg=FG).pack(pady=5)
    entry_name = tk.Entry(root, width=20, font=FONT, bg=ENTRY_BG)
    entry_name.pack(pady=5)

    tk.Label(root, text="Height (m):", font=FONT, bg=BG, fg=FG).pack(pady=5)
    entry_height = tk.Entry(root, width=20, font=FONT, bg=ENTRY_BG)
    entry_height.pack(pady=5)

    tk.Label(root, text="Weight (kg):", font=FONT, bg=BG, fg=FG).pack(pady=5)
    entry_weight = tk.Entry(root, width=20, font=FONT, bg=ENTRY_BG)
    entry_weight.pack(pady=5)

    def add_student():
        name = entry_name.get()
        try:
            height = float(entry_height.get())
            weight = float(entry_weight.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers!")
            return

        student = {
            "name": name,
            "height": height,
            "weight": weight
        }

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
        chart_window.geometry("350x230")
        chart_window.configure(bg=BG)

        tk.Label(
            chart_window,
            text="Student Charts",
            font=TITLE_FONT,
            bg=BG,
            fg=FG
        ).pack(pady=10)

        button1 = tk.Button(
            chart_window,
            text="Average Height and Weight",
            command=charts.show_averages
        )
        style_button(button1)
        button1.pack(pady=5)

        button2 = tk.Button(
            chart_window,
            text="Students Heights",
            command=charts.show_heights
        )
        style_button(button2)
        button2.pack(pady=5)

        button3 = tk.Button(
            chart_window,
            text="Students Weights",
            command=charts.show_weights
        )
        style_button(button3)
        button3.pack(pady=5)

    button1 = tk.Button(root, text="Add student", command=add_student)
    style_button(button1)
    button1.pack(pady=5)

    button2 = tk.Button(root, text="Average height", command=show_average)
    style_button(button2)
    button2.pack(pady=5)

    button3 = tk.Button(root, text="BMI", command=show_bmi)
    style_button(button3)
    button3.pack(pady=5)

    button4 = tk.Button(root, text="Charts", command=show_charts)
    style_button(button4)
    button4.pack(pady=5)

    root.mainloop()


def run():
    root = tk.Tk()
    root.title("Student Login")
    root.geometry("500x400")
    root.configure(bg=BG)

    def validate_login():
        username = username_entry.get()
        password = password_entry.get()

        if username == "student" and password == "12345":
            messagebox.showinfo("Login Successful", "Welcome, Student!")
            root.destroy()
            open_manager()
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid username or password"
            )

    tk.Label(
        root, text="Student Login",
        font=TITLE_FONT, bg=BG, fg=FG
    ).pack(pady=25)

    tk.Label(root, text="Username:", font=FONT, bg=BG, fg=FG).pack(pady=5)
    username_entry = tk.Entry(root, width=20, font=FONT, bg=ENTRY_BG)
    username_entry.pack(pady=5)

    tk.Label(root, text="Password:", font=FONT, bg=BG, fg=FG).pack(pady=5)
    password_entry = tk.Entry(
        root, width=20, show="*", font=FONT, bg=ENTRY_BG
    )
    password_entry.pack(pady=5)

    login_button = tk.Button(
        root, text="Login", command=validate_login
    )
    style_button(login_button)
    login_button.pack(pady=15)

    root.mainloop()


if __name__ == "__main__":
    run()
