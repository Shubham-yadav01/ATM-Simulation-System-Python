import tkinter as tk
from tkinter import messagebox, simpledialog

balance = 10000
pin = "1234"


class ATM:
    def __init__(self, root):
        self.root = root
        self.root.title("ATM Simulation System")
        self.root.geometry("500x500")
        self.root.config(bg="#1e3d59")

        self.login_screen()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def login_screen(self):
        self.clear()

        title = tk.Label(
            self.root,
            text="ATM SIMULATION SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1e3d59",
            fg="white"
        )
        title.pack(pady=30)

        tk.Label(
            self.root,
            text="Enter ATM PIN",
            font=("Arial", 14),
            bg="#1e3d59",
            fg="white"
        ).pack()

        self.pin_entry = tk.Entry(
            self.root,
            font=("Arial", 16),
            show="*",
            justify="center"
        )
        self.pin_entry.pack(pady=15)

        tk.Button(
            self.root,
            text="Login",
            font=("Arial", 13, "bold"),
            bg="green",
            fg="white",
            width=15,
            command=self.check_pin
        ).pack()

    def check_pin(self):
        global pin

        if self.pin_entry.get() == pin:
            self.menu()
        else:
            messagebox.showerror("Error", "Incorrect PIN")

    def menu(self):
        self.clear()

        title = tk.Label(
            self.root,
            text="ATM MENU",
            font=("Arial", 22, "bold"),
            bg="#1e3d59",
            fg="white"
        )
        title.pack(pady=20)

        buttons = [
            ("Balance Inquiry", self.balance_inquiry),
            ("Deposit", self.deposit),
            ("Withdraw", self.withdraw),
            ("Change PIN", self.change_pin),
            ("Exit", self.root.quit)
        ]

        for text, cmd in buttons:
            tk.Button(
                self.root,
                text=text,
                font=("Arial", 14),
                width=20,
                bg="#4CAF50",
                fg="white",
                command=cmd
            ).pack(pady=10)

    def balance_inquiry(self):
        global balance
        messagebox.showinfo("Balance", f"Current Balance : ₹{balance}")

    def deposit(self):
        global balance

        amount = simpledialog.askinteger("Deposit", "Enter Amount")

        if amount is None:
            return

        if amount <= 0:
            messagebox.showerror("Error", "Invalid Amount")
            return

        balance += amount
        messagebox.showinfo("Success", f"₹{amount} Deposited Successfully")

    def withdraw(self):
        global balance

        amount = simpledialog.askinteger("Withdraw", "Enter Amount")

        if amount is None:
            return

        if amount <= 0:
            messagebox.showerror("Error", "Invalid Amount")
            return

        if amount > balance:
            messagebox.showerror("Error", "Insufficient Balance")
        else:
            balance -= amount
            messagebox.showinfo("Success", f"₹{amount} Withdrawn Successfully")

    def change_pin(self):
        global pin

        old = simpledialog.askstring("Change PIN", "Enter Old PIN", show="*")

        if old != pin:
            messagebox.showerror("Error", "Wrong Old PIN")
            return

        new = simpledialog.askstring("Change PIN", "Enter New PIN", show="*")

        if new is None or len(new) != 4 or not new.isdigit():
            messagebox.showerror("Error", "PIN must be 4 digits")
            return

        pin = new
        messagebox.showinfo("Success", "PIN Changed Successfully")


root = tk.Tk()
ATM(root)
root.mainloop()