import tkinter as tk
from tkinter import ttk
from time import strftime
import os

clock=tk.Tk()
clock.title("Clock")
clock.config(bg="purple")
clock.attributes("-topmost",True)
clock.geometry("260x60")
clock.resizable(False,False)

rem = tk.IntVar(value=0)
rem2 = tk.IntVar(value=0)
remh = tk.IntVar(value=0)
rem2h = tk.IntVar(value=0)
go = tk.BooleanVar(value=False)

def remainingSet():
    def clear():
        rem_frame.destroy()
        go.set(value=True)
        rem.set(value=(rem2.get()+int(strftime("%M"))))
        remh.set(value=(rem2h.get()+int(strftime("%H"))))
        remaining_label.pack(anchor="s")
        
    clock.geometry("250x100")
    remaining_label.pack_forget()
    rem_frame=tk.Frame(clock,bg="purple")
    rem_frame.columnconfigure(0,weight=2)
    rem_frame.columnconfigure(1,weight=1)
    rem_frame.columnconfigure(2,weight=1)
             
    entry = tk.Entry(rem_frame,textvariable=rem2h,width=3,highlightbackground="purple")
    entry.grid(column=0,row=0,sticky="w")
    entry = tk.Entry(rem_frame,textvariable=rem2,width=3,highlightbackground="purple")
    entry.grid(column=1,row=0,sticky="w")

    but=tk.Button(rem_frame,text="Ok",command=clear,highlightbackground="purple")
    but.grid(column=2,row=0,sticky="e")

    rem_frame.pack(anchor='s')


def updateTime():
    string = strftime('%H:%M:%S %p')
    clock_label.config(text=string)
    getRemain = rem.get()
    getRemainh = remh.get()
    remain = getRemain - int(strftime("%M"))
    remainh = getRemainh - int(strftime("%H"))

    if remain < 0 and remainh > 0:
        getRemain+=60
        getRemainh-=1
        remain+=60
        remainh-=1
        rem.set(value=getRemain)
        remh.set(value=getRemainh)
        print("Plues 60")
        print(f"hours: {remainh}  min: {remain}")

    if getRemain != 0 and go.get() == True:
        remaining_label.config(text=f"{remainh}h {remain} Min Remaining")
    if remain < 0 and go.get() == True:
        remaining_label.config(text="")
        go.set(value=False)
        remaining_label.pack_forget()
        clock.geometry("250x60")
    
    clock.after(1000,updateTime)

#Menu Bar
menuBar = tk.Menu(clock)
menu1 = tk.Menu(menuBar)
menu1.add_command(label="Count Down",command=remainingSet)
menuBar.add_cascade(label="Additions",menu=menu1)
clock.config(menu=menuBar)

#Clock
clock_label = tk.Label(clock, font=('calibri', 40, 'bold'),background='purple',foreground='white')
clock_label.pack(anchor="center")

#Time remaining
remaining_label = tk.Label(clock, font=('calibri', 20, 'bold'),background='purple',foreground='red')

updateTime()

clock.mainloop()