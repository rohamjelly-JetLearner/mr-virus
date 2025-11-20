from tkinter import*
from tkinter import messagebox
root=Tk()
root.geometry('200x200')
label=Label(root,text='help')
label.pack()

messagebox.showinfo('show info','heres some info')
messagebox.showwarning('WARNING','THERES A VIRUS ON YOUR COMPUTER')
messagebox.showerror('error','E-R-R-O-R')
messagebox.askquestion('Question','Are you feeling OK?')
messagebox.askokcancel('beep boop','This will save your computer')
messagebox.askretrycancel('ARE YOU SURE?','Pls dont get rid of mr virus,are you sure you want to continue?')




root.mainloop()