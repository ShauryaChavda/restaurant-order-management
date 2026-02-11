import tkinter as tk
from tkinter import ttk, messagebox
class restaurantordermanagement:
    def __init__(self,scr):
        self.scr=scr
        self.scr.title("Restaurant Management Application")
        self.menuitems={"FRIES MEAL":2, "LUNCH MEAL":2, "BURGER MEAL":3, "PIZZA MEAL":4,"CHEESEBURGER": 2.5, "DRINKS":1}
        self.exchangerate=90
        self.setupbackground(scr)
        frame=ttk.Frame(scr)
        frame.place(relx=0.5,rely=0.5,anchor=tk.CENTER)
        ttk.Label(frame,text="Restaurant Order Management",font=("Arial", 20, "bold")).grid(row=0,columnspan=3,padx=10,pady=10)
        self.menulabels={}
        self.menuquantities={}
        for i, (item, price) in enumerate(self.menuitems.items(),start=1):
            label=ttk.Label(frame,text=f"{item} (${price}):", font=("Arial, 12"))
            label.grid(row=i,column=0,padx=10,padx=5)
            quantityentry=ttk.Entry(frame,width=5)
            quantityentry.grid(row=i,column=1,padx=10,padx=5)
            self.menuquantities[item]=quantityentry
        self.currencyvar=tk.StringVar()
        ttk.Label(frame,text="Currency:", font=("Arial", 12)).grid(row=len(self.menuitems)+1,column=0,padx=10,pady=5)
        currencydropdown=ttk.Combobox(frame,textvariable=self.currencyvar,state="readonly",width=18,values=("USD", "INR"))
        currencydropdown.grid(row=len(self.menuitems)+1,column=1,padx=10,pady=5)
        