from tkinter import *
master = Tk()
master.geometry('800x500+500+200')
myText = StringVar()
Label(master,text = "Flavours Restaurant",fg = "crimson",font=("Arial", 13, "bold")).grid(row = 0,column = 25)
Label(master,text = "Fries",font=("Arial", 10, "bold")).grid(row = 1)
Label(master,text = "Noodles",font=("Arial", 10, "bold")).grid(row = 2)
Label(master,text = "Soup",font=("Arial", 10, "bold")).grid(row = 3)
Label(master,text = "Burger",font=("Arial", 10, "bold")).grid(row =4)
Label(master,text = "Sandwich",font=("Arial", 10, "bold")).grid(row = 5)
Label(master,text = "Drinks",font=("Arial", 10, "bold")).grid(row = 6)
e1 = Entry(master)
e2 = Entry(master)
e3 = Entry(master)
e4 = Entry(master)
e5 = Entry(master)
e6 = Entry(master)
e1.grid(row = 1,column = 1,padx = 10)
e2.grid(row = 2,column = 1,padx = 10)
e3.grid(row = 3,column = 1,padx = 10)
e4.grid(row = 4,column = 1,padx = 10)
e5.grid(row = 5,column = 1,padx = 10)
e6.grid(row = 6,column = 1,padx = 10)
e1.config(bg="lightskyblue", fg="black",relief = "groove")
e2.config(bg="lightskyblue", fg="black",relief = "groove")
e3.config(bg="lightskyblue", fg="black",relief = "groove")
e4.config(bg="lightskyblue", fg="black",relief = "groove")
e5.config(bg="lightskyblue", fg="black",relief = "groove")
e6.config(bg="lightskyblue", fg="black",relief = "groove")
Label(master,text = "30/-",font=("Arial", 10, "bold")).grid(row = 1,column = 25)
Label(master,text = "30/-",font=("Arial", 10, "bold")).grid(row = 2,column = 25)
Label(master,text = "10/-",font=("Arial", 10, "bold")).grid(row = 3,column = 25)
Label(master,text = "25/-",font=("Arial", 10, "bold")).grid(row = 4,column = 25)
Label(master,text = "35/-",font=("Arial", 10, "bold")).grid(row = 5,column = 25)
Label(master,text = "15/-",font=("Arial", 10, "bold")).grid(row = 6,column = 25)
Label(master,text = "Cost of meal",font=("Arial", 10, "bold")).grid(row = 1,column = 50)
Label(master,text = "Service Charge",font=("Arial", 10, "bold")).grid(row = 2,column = 50)
Label(master,text = "Sales Tax",font=("Arial", 10, "bold")).grid(row = 3,column = 50)
Label(master,text = "Sub Total",font=("Arial", 10, "bold")).grid(row = 4,column = 50)
Label(master,text = "Total Cost",font=("Arial", 10, "bold")).grid(row = 5,column = 50)
e7 = Entry(master)
e8 = Entry(master)
e9 = Entry(master)
e10 = Entry(master)
e11 = Entry(master)
e7.grid(row = 1,column = 51)
e8.grid(row = 2,column = 51)
e9.grid(row = 3,column = 51)
e10.grid(row = 4,column = 51)
e11.grid(row = 5,column = 51)
e6.config(bg="lightskyblue", fg="black",relief = "groove")
e7.config(bg="lightskyblue", fg="black",relief = "groove")
e8.config(bg="lightskyblue", fg="black",relief = "groove")
e9.config(bg="lightskyblue", fg="black",relief = "groove")
e10.config(bg="lightskyblue", fg="black",relief = "groove")
e11.config(bg="lightskyblue", fg="black",relief = "groove")
Label(master,text = "15%",font=("Arial", 10, "bold")).grid(row = 2,column = 52)
Label(master,text = "5%",font=("Arial", 10, "bold")).grid(row = 3,column = 52)
def total():
    if(e1.get().isdigit()):
        fri = float(e1.get())*30
    else:
        fri = 0
    if(e2.get().isdigit()):
        noo = float(e2.get())*30
    else:
        noo = 0
    if(e3.get().isdigit()):
        sou = float(e3.get())*10
    else:
        sou = 0
    if(e4.get().isdigit()):
        bur = float(e4.get())*25
    else:
        bur = 0
    if(e5.get().isdigit()):
        san = float(e5.get())*35
    else:
        san = 0
    if(e6.get().isdigit()):
        dri = float(e6.get())*15
    else:
        dri = 0
    e7.delete(0,END)
    com = fri+noo+sou+bur+san+dri
    e7.insert(0,com)
    SC = (com*15)/100.0
    e8.delete(0,END)
    e8.insert(0,SC)
    ST = (com*5)/100.0
    e9.delete(0,END)
    e9.insert(0,ST)
    SUB = SC+ST
    e10.delete(0,END)
    e10.insert(0,SUB)
    TC = com+SUB
    e11.delete(0,END)
    e11.insert(0,TC)
def clear():
    e1.delete(0,END)
    e2.delete(0,END)
    e3.delete(0,END)
    e4.delete(0,END)
    e5.delete(0,END)
    e6.delete(0,END)
    e7.delete(0,END)
    e8.delete(0,END)
    e9.delete(0,END)
    e10.delete(0,END)
    e11.delete(0,END)
b1 = Button(master,text = "Total",command = total)
b1.grid(row = 8,column = 1)
b2 = Button(master,text = "Reset",command = clear)
b2.grid(row = 8,column = 25)
b3 = Button(master,text = "Quit",command = master.destroy)
b3.grid(row = 8,column = 50)
master.mainloop()
