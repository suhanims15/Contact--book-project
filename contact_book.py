import tkinter as tk
from tkinter import messagebox

class ContactManagerApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Contact Manager - CodSoft Custom Task")
        self.master.geometry("700x450")
        self.master.configure(bg="#f2f2f2")

        self.data_store = {}   # key = phone, value = dict of details
        self.active_key = None

        self.build_layout()

    def build_layout(self):
        header = tk.Label(self.master, text="Contact Manager", font=("Segoe UI", 20, "bold"), bg="#f2f2f2")
        header.pack(pady=10)

        main_frame = tk.Frame(self.master, bg="#f2f2f2")
        main_frame.pack(fill="both", expand=True)

        
        form = tk.Frame(main_frame, bg="#f2f2f2")
        form.pack(side="left", padx=20, pady=10)

        labels = ["Name", "Phone", "Email", "Address"]
        self.vars = {}

        for i, text in enumerate(labels):
            tk.Label(form, text=text, bg="#f2f2f2", font=("Segoe UI", 11)).grid(row=i, column=0, sticky="w", pady=4)
            var = tk.StringVar()
            self.vars[text.lower()] = var
            tk.Entry(form, textvariable=var, width=30).grid(row=i, column=1, pady=4)

        tk.Button(form, text="➕ Save Contact", width=22, command=self.save_contact).grid(row=5, column=0, columnspan=2, pady=6)
        tk.Button(form, text="✏️ Modify Contact", width=22, command=self.modify_contact).grid(row=6, column=0, columnspan=2, pady=6)
        tk.Button(form, text="🗑 Remove Contact", width=22, command=self.remove_contact).grid(row=7, column=0, columnspan=2, pady=6)
        tk.Button(form, text="🔄 Clear Form", width=22, command=self.clear_form).grid(row=8, column=0, columnspan=2, pady=6)

       
        side = tk.Frame(main_frame, bg="#f2f2f2")
        side.pack(side="right", fill="both", expand=True, padx=10)

        tk.Label(side, text="Search by Name or Phone", bg="#f2f2f2", font=("Segoe UI", 11)).pack(anchor="w")
        self.search_box = tk.Entry(side)
        self.search_box.pack(fill="x", pady=4)

        tk.Button(side, text="Search", command=self.run_search).pack(anchor="e", pady=2)

        self.view_box = tk.Listbox(side, font=("Consolas", 11))
        self.view_box.pack(fill="both", expand=True, pady=6)
        self.view_box.bind("<<ListboxSelect>>", self.load_from_list)

        tk.Button(side, text="Show All Contacts", command=self.refresh_list).pack(pady=4)

    def save_contact(self):
        phone = self.vars["phone"].get().strip()
        if not phone:
            messagebox.showwarning("Missing", "Phone number is required as unique ID.")
            return

        self.data_store[phone] = {
            "name": self.vars["name"].get(),
            "email": self.vars["email"].get(),
            "address": self.vars["address"].get()
        }

        self.refresh_list()
        self.clear_form()

    def modify_contact(self):
        if not self.active_key:
            messagebox.showinfo("Select Contact", "Pick a contact from the list first.")
            return

        self.data_store[self.active_key] = {
            "name": self.vars["name"].get(),
            "email": self.vars["email"].get(),
            "address": self.vars["address"].get()
        }

        self.refresh_list()
        self.clear_form()
        self.active_key = None

    def remove_contact(self):
        if not self.active_key:
            messagebox.showinfo("Select Contact", "Pick a contact to delete.")
            return

        del self.data_store[self.active_key]
        self.refresh_list()
        self.clear_form()
        self.active_key = None

    def run_search(self):
        key = self.search_box.get().lower()
        self.view_box.delete(0, tk.END)

        for phone, info in self.data_store.items():
            if key in phone or key in info["name"].lower():
                self.view_box.insert(tk.END, f"{info['name']} | {phone}")

    def refresh_list(self):
        self.view_box.delete(0, tk.END)
        for phone, info in self.data_store.items():
            self.view_box.insert(tk.END, f"{info['name']} | {phone}")

    def load_from_list(self, event):
        sel = self.view_box.curselection()
        if not sel:
            return

        text = self.view_box.get(sel[0])
        name, phone = text.split(" | ")

        self.active_key = phone
        info = self.data_store[phone]

        self.vars["name"].set(name)
        self.vars["phone"].set(phone)
        self.vars["email"].set(info["email"])
        self.vars["address"].set(info["address"])

    def clear_form(self):
        for v in self.vars.values():
            v.set("")


if __name__ == "__main__":
    root = tk.Tk()
    ContactManagerApp(root)
    root.mainloop()
