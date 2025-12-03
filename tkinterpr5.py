import tkinter as tk
from tkinter import messagebox #user defined
from tkinter import* #inbuilt
from tkinter import ttk
from tkinter import Radiobutton

root=tk.Tk()
root.title("My_First_GUI_App")
tk.Label(root, text="Student Application",background="Gray",fg="red",font=18,border=12,width=20,height=3).pack()

label1=tk.Label(root,width=20,bg="red",fg="White",font=("Bookman Old Sytle",12),text="Username")
label1.place(x=100,y=100)
label2=tk.Label(root,width=20,bg="blue",fg="White",font=("Bookman Old Sytle",12),text="Password")
label2.place(x=100,y=140)

label3=tk.Label(root,text="Courses",width=20,height=1,bg="gray",fg="White",font=("Bookman Old Sytle",12))
label3.place(x=100,y=180)

label4=tk.Label(root,text="Gender",width=20,height=1,bg="gray",fg="White",font=("Bookman Old Sytle",12))
label4.place(x=100,y=220)

rb1=tk.Radiobutton(root,text="Male",value=1,font=12)
rb1.place(x=320,y=220)
rb2=tk.Radiobutton(root,text="Female",value=2,font=12)
rb2.place(x=400,y=220)

n=StringVar()
courselist=ttk.Combobox(root,textvariable=6,width=20,height=1)
courselist.place(x=320,y=180)
courselist["values"]=["ECE","MCA","CSE","CSD","AI","ML"]
courselist.current()

tk.Entry(root,width=40,borderwidth=3,background="cyan").place(x=320,y=100)

entry2=tk.Entry(root,width=40,borderwidth=3,background="cyan",show="*")
entry2.place(x=320,y=140)

def message1():
    messagebox.showinfo("status: ","submitted successfully!...")
    #messagebox.showerror("status: ","Invaild Username or Password")
    #messagebox.showwarning("status: ","Two attempts available..")
    button1.config(text="App Submitted..!")

    
button1=tk.Button(root,text="SUBMIT",width=14,height=2,bg="green",fg="white",command=message1)
button1.place(x=250,y=260)


root.geometry("600x400")
root.mainloop()