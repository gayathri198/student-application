import tkinter as tk
root=tk.Tk()
root.title("My_First_GUI_App")
tk.Label(root, text="Student Application",background="Gray",fg="red",font=18,border=12,width=20,height=3).pack()

label1=tk.Label(root,width=20,bg="red",fg="White",font=("Bookman Old Sytle",12),text="Username")
label1.place(x=100,y=100)
label2=tk.Label(root,width=20,bg="blue",fg="White",font=("Bookman Old Sytle",12),text="Password")
label2.place(x=100,y=140)

root.geometry("600x400")
root.mainloop()