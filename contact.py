import tkinter as tk
from tkinter import messagebox, simpledialog

class ContactBookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book")
        self.contacts = [] 

        top_frame = tk.Frame(root)
        top_frame.pack(pady=10)

        tk.Button(top_frame, text="Add Contact", width=15, command=self.add_contact).grid(row=0, column=0, padx=5)
        tk.Button(top_frame, text="Search Contact", width=15, command=self.search_contact).grid(row=0, column=1, padx=5)
        tk.Button(top_frame, text="Refresh List", width=15, command=self.refresh_contacts).grid(row=0, column=2, padx=5)

        self.listbox = tk.Listbox(root, width=60, font=("Arial", 11))
        self.listbox.pack(padx=10, pady=10)
        self.listbox.bind('<Double-Button-1>', self.view_contact)

        bottom_frame = tk.Frame(root)
        bottom_frame.pack(pady=5)

        tk.Button(bottom_frame, text="Update Selected", width=15, command=self.update_contact).grid(row=0, column=0, padx=5)
        tk.Button(bottom_frame, text="Delete Selected", width=15, command=self.delete_contact).grid(row=0, column=1, padx=5)

        self.refresh_contacts()

    def add_contact(self):
        contact = self.prompt_contact_details()
        if contact:
            self.contacts.append(contact)
            self.refresh_contacts()
            messagebox.showinfo("Contact Added", f"Contact '{contact['name']}' added.")

    def refresh_contacts(self):
        self.listbox.delete(0, tk.END)
        for contact in self.contacts:
            display = f"{contact['name']} | {contact['phone']}"
            self.listbox.insert(tk.END, display)

    def get_selected_index(self):
        sel = self.listbox.curselection()
        return sel[0] if sel else None

    def view_contact(self, event=None):
        idx = self.get_selected_index()
        if idx is not None:
            contact = self.contacts[idx]
            info = (
                f"Name: {contact['name']}\n"
                f"Phone: {contact['phone']}\n"
                f"Email: {contact['email']}\n"
                f"Address: {contact['address']}"
            )
            messagebox.showinfo("Contact Details", info)
        else:
            messagebox.showwarning("No selection", "Select a contact to view.")

    def search_contact(self):
        term = simpledialog.askstring("Search", "Enter name or phone:")
        if not term:
            return
        results = [
            c for c in self.contacts
            if term.lower() in c['name'].lower() or term in c['phone']
        ]
        self.listbox.delete(0, tk.END)
        for contact in results:
            display = f"{contact['name']} | {contact['phone']}"
            self.listbox.insert(tk.END, display)
        if not results:
            messagebox.showinfo("No Results", f"No contacts found for '{term}'.")

    def update_contact(self):
        idx = self.get_selected_index()
        if idx is not None:
            contact = self.contacts[idx]
            updated = self.prompt_contact_details(contact)
            if updated:
                self.contacts[idx] = updated
                self.refresh_contacts()
                messagebox.showinfo("Updated", "Contact updated.")
        else:
            messagebox.showwarning("No selection", "Select a contact to update.")

    def delete_contact(self):
        idx = self.get_selected_index()
        if idx is not None:
            contact = self.contacts[idx]
            confirm = messagebox.askyesno("Delete", f"Delete contact '{contact['name']}'?")
            if confirm:
                del self.contacts[idx]
                self.refresh_contacts()
                messagebox.showinfo("Deleted", "Contact deleted.")
        else:
            messagebox.showwarning("No selection", "Select a contact to delete.")

    def prompt_contact_details(self, contact=None):
        name = simpledialog.askstring("Contact Name", "Enter name:", initialvalue=contact['name'] if contact else "")
        if not name:
            return None
        phone = simpledialog.askstring("Phone Number", "Enter phone:", initialvalue=contact['phone'] if contact else "")
        if not phone:
            return None
        email = simpledialog.askstring("Email", "Enter email:", initialvalue=contact['email'] if contact else "")
        if not email:
            email = ""
        address = simpledialog.askstring("Address", "Enter address:", initialvalue=contact['address'] if contact else "")
        if not address:
            address = ""
        return {"name": name.strip(), "phone": phone.strip(), "email": email.strip(), "address": address.strip()}

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBookApp(root)
    root.mainloop()