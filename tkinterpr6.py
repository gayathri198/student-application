import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def message1():
    Uname = entry1.get()
    Pword = entry2.get()
    Course = course_var.get()
    gender = gender_var.get()

    if Uname == "" and Pword == "" and Course == "" and gender == 0:
        messagebox.showinfo("Status:", "Blank Details")
        return

    # Course valid?
    valid_courses = ["ECE", "MCA"]

    if Uname == "Admin" and Pword == "1234" and Course in valid_courses and gender in (1, 2):
        messagebox.showinfo("Message", "Valid Credentials")
        root.destroy()
    else:
        messagebox.showerror("Status:", "Invalid Credentials")
        return

    button1.config(text="App Submitted..!")

root = tk.Tk()
root.title("My_First_GUI_App")

tk.Label(root, text="Student Application", background="Gray",
         fg="red", font=18, border=12, width=20, height=3).pack()

# Username
tk.Label(root, width=20, bg="red", fg="White",
         font=("Bookman Old Style", 12), text="Username").place(x=100, y=100)
entry1 = tk.Entry(root, width=40, borderwidth=3, background="cyan")
entry1.place(x=320, y=100)

# Password
tk.Label(root, width=20, bg="blue", fg="White",
         font=("Bookman Old Style", 12), text="Password").place(x=100, y=140)
entry2 = tk.Entry(root, width=40, borderwidth=3, background="cyan", show="*")
entry2.place(x=320, y=140)

# Course label
tk.Label(root, text="Courses", width=20, height=1, bg="gray",
         fg="White", font=("Bookman Old Style", 12)).place(x=100, y=180)

# Combobox
course_var = tk.StringVar()
courselist = ttk.Combobox(root, textvariable=course_var, width=20)
courselist.place(x=320, y=180)
courselist["values"] = ["ECE", "MCA", "CSE", "CSD", "AI", "ML"]
courselist.current(0)

# Gender label
tk.Label(root, text="Gender", width=20, height=1, bg="gray",
         fg="White", font=("Bookman Old Style", 12)).place(x=100, y=220)

# Radiobuttons with variable
gender_var = tk.IntVar()
gender_var.set(0)  # default none selected

rb1 = tk.Radiobutton(root, text="Male", value=1, variable=gender_var, font=12)
rb1.place(x=320, y=220)

rb2 = tk.Radiobutton(root, text="Female", value=2, variable=gender_var, font=12)
rb2.place(x=400, y=220)

# Submit button
button1 = tk.Button(root, text="SUBMIT", width=14, height=2,
                    bg="green", fg="white", command=message1)
button1.place(x=250, y=260)

root.geometry("600x400")
root.mainloop()
