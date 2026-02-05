import mysql.connector as con
import datetime
import time
import random
import csv
import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext


#creating the database
first = con.connect(host="localhost", user="root", passwd="nik3248hil")
first_cr = first.cursor()

first_cr.execute("create database if not exists samay")
first_cr.execute("use samay")



#table for login interface
first_cr.execute("create table if not exists login(username varchar(50), password int)")
first_cr.execute("create table if not exists parking(Owner varchar(40), vehno int(4), vehtype varchar(12), vehentry datetime, vehexit datetime, duration float, amount float, paymode varchar(12))")

root=tk.Tk()
root.title("login window")
root.geometry("450x450")
root.config(bg="lightgreen")

def login():
    username=simpledialog.askstring("user","Enter your username:")
    password=simpledialog.askinteger("input","Enter your password:")
    data=(username.upper(), password)
    q="select * from login where username=%s and password=%s"
    first_cr.execute(q, data)
    result=first_cr.fetchall()
    if result:
        messagebox.showinfo("output","you have logined successfully")

        
        next=tk.Toplevel(root)

        #new interface for operations
        next.title("operations")
        next.geometry("250x250")
        next.config(bg="lightblue")
        cn = con.connect(host="localhost", user="root", passwd="nik3248hil")
        cr = cn.cursor()

        

        def park():
            
            own=simpledialog.askstring("Parking", "Enter the name of the owner of vehicle: ")
            vehno = int(simpledialog.askstring("Parking", "Enter the number of your vehicle: "))
            messagebox.showinfo("prices","rate of 2 wheeler (2w)= $20 \n rate of 4 wheeler (4w)=$40")
            vehtype = simpledialog.askstring("Parking", "Enter type of vehicle (2w or 4w): ")
            entry = simpledialog.askstring("Parking", "Enter the entry time (yyyy-mm-dd hh:mm): ")
            exit = simpledialog.askstring("Parking", "Enter the exit time (-mm-dyyyyd hh:mm): ")
            ent = datetime.datetime.strptime(entry, "%Y-%m-%d %H:%M")
            ext = datetime.datetime.strptime(exit, "%Y-%m-%d %H:%M")
            durtn = (ext - ent).total_seconds() / 3600
            durtn = round(durtn, 2)

            if vehtype == "4w":
                rate = 40
            else:
                rate = 20
            amt = round(rate * durtn, 2)

            messagebox.showinfo("Amount", f"The amount you have to pay = ₹{amt}")

            paych = int(simpledialog.askstring("Payment", "Enter payment mode:\n1. UPI\n2. Cash/Card"))

            if paych == 1:
                paymd = "upi"
            else:
                paymd = "cash"

            # Creating table
            

            data = (own.upper(),vehno, vehtype, ent, ext, durtn, amt, paymd)
            q = "insert into parking values(%s,%s,%s,%s,%s,%s,%s,%s)"
            first_cr.execute(q, data)
            first.commit()

            messagebox.showinfo("Payment", "Payment recorded successfully! Thank you.")

        def location():
            n = simpledialog.askstring("Parking Location", "Enter your vehicle number:")
            c = simpledialog.askstring("Parking Location", "Enter your vehicle type:")
            a = random.randint(1, 15)
            f = open("virat.csv", "w", newline="")
            w = csv.writer(f)
            rec = [[n, c, a]]
            w.writerows(rec)
            f.close()
            
            messagebox.showinfo("Location", "Move forward to park toward parking no. {}".format(a))


        #enquiry by the customer
        def enquiry():
            top = tk.Toplevel(root)
            top.title("Enquiry Window")
            top.geometry("500x400")

            def eqno():
                n = simpledialog.askstring("Enquiry", "Enter the number of your vehicle:")
                data = (n,)
                q = "select * from parking where vehno=%s"
                first_cr.execute(q, data)
                result = first_cr.fetchall()
                show_result(result)

            def eqdate():
                n = simpledialog.askstring("Enquiry", "Enter the date (yyyy-mm-dd):")
                data = (n,)
                q = "select * from parking where date(vehentry)=%s"
                first_cr.execute(q, data)
                result = first_cr.fetchall()
                show_result(result)

            def eqtype():
                n = simpledialog.askstring("Enquiry", "Enter the type of your vehicle (2w/4w):")
                data = (n,)
                q = "select * from parking where vehtype=%s"
                first_cr.execute(q, data)
                result = first_cr.fetchall()
                show_result(result)

            def eqmd():
                n = simpledialog.askstring("Enquiry", "Enter payment mode (upi or cash):")
                data = (n,)
                q = "select * from parking where paymode=%s"
                first_cr.execute(q, data)
                result = first_cr.fetchall()
                show_result(result)

            def show_result(result):
                output.delete(1.0, tk.END)
                if result:
                    for i in result:
                        output.insert(tk.END, "{}\n".format(i))
                else:
                    output.insert(tk.END, "No matching records found.\n")

            
            tk.Button(top, text="By Vehicle No", command=eqno, width=25).pack(pady=2)
            tk.Button(top, text="By Date", command=eqdate, width=25).pack(pady=2)
            tk.Button(top, text="By Vehicle Type", command=eqtype, width=25).pack(pady=2)
            tk.Button(top, text="By Payment Mode", command=eqmd, width=25).pack(pady=2)
            tk.Button(top, text="Close", command=top.destroy, width=25).pack(pady=5)

            output = scrolledtext.ScrolledText(top, width=60, height=15)
            output.pack(pady=5)
        tk.Button(next, text="1. Pay for Parking", command=park, width=25, height=2, bg="white").pack(pady=5)
        tk.Button(next, text="2. Get parking location", command=location, width=25, height=2, bg="white").pack(pady=5)
        tk.Button(next, text="3. Enquiry", command=enquiry, width=25, height=2, bg="white").pack(pady=5)
        tk.Button(next, text="4. Exit", command=next.destroy, width=25, height=2, bg="tomato").pack(pady=10)
    else:
        messagebox.showinfo("output","username doesn't exist sign in first")


def signin():
    username=simpledialog.askstring("input","Enter your username:")
    password=simpledialog.askinteger("input","Enter your password:")
    data=(username.upper(), password)
    q="insert into login values(%s,%s)"
    first_cr.execute(q, data)
    first.commit()
    messagebox.showinfo("output","you have signined successfully")
def back():
    root.destroy
    messagebox.showinfo("ouput","Thank You For Visiting")



tk.Label(root, text="  THE PARKING HUB  ", font=("Arial", 16, "bold"), bg="lightgreen").pack(pady=15)
tk.Button(root, text=" Login", command=login, width=25, height=2, bg="white").pack(pady=10)
tk.Button(root, text="Sign In", command=signin, width=25, height=2, bg="white").pack(pady=10)
tk.Button(root, text="Exit", command=back, width=25, height=2, bg="white").pack(pady=10)
tk.Label(root, text="Developed by: ", font=("Arial", 12, ), bg="lightgreen").pack(pady=5)
tk.Label(root, text="Nikhil Chaurasia ", font=("Arial", 14, "bold"), bg="lightgreen").pack(pady=1)
tk.Label(root, text="Keshav Tyagi ", font=("Arial", 14, "bold"), bg="lightgreen").pack(pady=1)
tk.Label(root, text="Hitesh Ahuja ", font=("Arial", 14, "bold"), bg="lightgreen").pack(pady=1)

root.mainloop()