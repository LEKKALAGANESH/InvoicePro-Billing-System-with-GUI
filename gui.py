import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from inventory import InventoryManager
from invoice import Invoice

class InvoiceProGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("InvoicePro - Billing System")
        self.root.geometry("700x600")
        self.root.configure(bg="#e6f2ff")

        # Load inventory data
        self.inventory_manager = InventoryManager()
        self.inventory_manager.load_products()

        # Style configuration
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TButton", font=("Helvetica", 12), padding=8)
        self.style.configure("TLabel", font=("Helvetica", 12), background="#e6f2ff")
        self.style.configure("TFrame", background="#e6f2ff")

        # Main frame
        self.main_frame = ttk.Frame(self.root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title_label = ttk.Label(self.main_frame, text="InvoicePro Billing System", font=("Helvetica", 22, "bold"))
        title_label.pack(pady=20)

        # Buttons frame
        buttons_frame = ttk.Frame(self.main_frame)
        buttons_frame.pack(pady=20)

        # Buttons
        self.create_button(buttons_frame, "Manage Products", self.manage_products)
        self.create_button(buttons_frame, "Create Invoice", self.create_invoice)
        self.create_button(buttons_frame, "Save & Exit", self.save_and_exit)

        # Status label
        self.status_label = ttk.Label(self.main_frame, text="", foreground="green")
        self.status_label.pack(pady=10)

    def create_button(self, parent, text, command):
        button = ttk.Button(parent, text=text, command=command)
        button.pack(fill=tk.X, pady=5)
        return button

    def manage_products(self):
        ManageProductsWindow(self.root, self.inventory_manager, self.status_label)

    def create_invoice(self):
        CreateInvoiceWindow(self.root, self.inventory_manager, self.status_label)

    def save_and_exit(self):
        self.inventory_manager.save_products()
        messagebox.showinfo("Saved", "Data saved successfully. Exiting...")
        self.root.quit()

class ManageProductsWindow(tk.Toplevel):
    def __init__(self, parent, inventory_manager, status_label):
        super().__init__(parent)
        self.title("Manage Products")
        self.geometry("600x400")
        self.configure(bg="#f9f9f9")
        self.inventory_manager = inventory_manager
        self.status_label = status_label

        # Product list
        self.product_listbox = tk.Listbox(self, font=("Helvetica", 12))
        self.product_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.refresh_product_list()

        # Buttons frame
        buttons_frame = ttk.Frame(self)
        buttons_frame.pack(pady=10)

        ttk.Button(buttons_frame, text="Add Product", command=self.add_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Update Product", command=self.update_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Close", command=self.destroy).pack(side=tk.LEFT, padx=5)

    def refresh_product_list(self):
        self.product_listbox.delete(0, tk.END)
        for product in self.inventory_manager.products:
            self.product_listbox.insert(tk.END, str(product))

    def add_product(self):
        name = simpledialog.askstring("Add Product", "Enter product name:", parent=self)
        if not name:
            return
        price = simpledialog.askfloat("Add Product", "Enter product price:", parent=self)
        if price is None or price < 0:
            messagebox.showerror("Error", "Invalid price", parent=self)
            return
        stock = simpledialog.askinteger("Add Product", "Enter initial stock:", parent=self)
        if stock is None or stock < 0:
            messagebox.showerror("Error", "Invalid stock", parent=self)
            return

        product = self.inventory_manager.add_product(name, price, stock)
        self.refresh_product_list()
        self.status_label.config(text=f"Added product: {product}")

    def update_product(self):
        selection = self.product_listbox.curselection()
        if not selection:
            messagebox.showerror("Error", "No product selected", parent=self)
            return
        index = selection[0]
        product = self.inventory_manager.products[index]

        name = simpledialog.askstring("Update Product", "Enter new name (leave blank to keep current):", parent=self)
        price = simpledialog.askstring("Update Product", "Enter new price (leave blank to keep current):", parent=self)
        stock = simpledialog.askstring("Update Product", "Enter new stock (leave blank to keep current):", parent=self)

        try:
            new_name = name if name else None
            new_price = float(price) if price else None
            new_stock = int(stock) if stock else None
            updated_product = self.inventory_manager.update_product(product.id, new_name, new_price, new_stock)
            self.refresh_product_list()
            self.status_label.config(text=f"Updated product: {updated_product}")
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)

class CreateInvoiceWindow(tk.Toplevel):
    def __init__(self, parent, inventory_manager, status_label):
        super().__init__(parent)
        self.title("Create Invoice")
        self.geometry("700x500")
        self.configure(bg="#f9f9f9")
        self.inventory_manager = inventory_manager
        self.status_label = status_label

        self.invoice = None

        # Customer name
        ttk.Label(self, text="Customer Name:", font=("Helvetica", 12)).pack(pady=5)
        self.customer_name_entry = ttk.Entry(self, font=("Helvetica", 12))
        self.customer_name_entry.pack(pady=5, fill=tk.X, padx=10)

        # Tax rate
        ttk.Label(self, text="Tax Rate (%):", font=("Helvetica", 12)).pack(pady=5)
        self.tax_rate_entry = ttk.Entry(self, font=("Helvetica", 12))
        self.tax_rate_entry.pack(pady=5, fill=tk.X, padx=10)

        # Discount
        ttk.Label(self, text="Discount (%):", font=("Helvetica", 12)).pack(pady=5)
        self.discount_entry = ttk.Entry(self, font=("Helvetica", 12))
        self.discount_entry.pack(pady=5, fill=tk.X, padx=10)

        # Items listbox
        ttk.Label(self, text="Invoice Items:", font=("Helvetica", 12)).pack(pady=5)
        self.items_listbox = tk.Listbox(self, font=("Helvetica", 12))
        self.items_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Buttons frame
        buttons_frame = ttk.Frame(self)
        buttons_frame.pack(pady=10)

        ttk.Button(buttons_frame, text="Add Item", command=self.add_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Calculate & Print Bill", command=self.calculate_and_print).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Save Invoice & Exit", command=self.save_and_exit).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Cancel", command=self.destroy).pack(side=tk.LEFT, padx=5)

    def add_item(self):
        product_id = simpledialog.askinteger("Add Item", "Enter product ID:", parent=self)
        if product_id is None:
            return
        quantity = simpledialog.askinteger("Add Item", "Enter quantity:", parent=self)
        if quantity is None or quantity <= 0:
            messagebox.showerror("Error", "Invalid quantity", parent=self)
            return

        product = self.inventory_manager.find_product_by_id(product_id)
        if not product:
            messagebox.showerror("Error", "Product not found", parent=self)
            return

        try:
            if not self.invoice:
                customer_name = self.customer_name_entry.get()
                if not customer_name:
                    messagebox.showerror("Error", "Customer name is required", parent=self)
                    return
                tax_rate = self.tax_rate_entry.get()
                discount = self.discount_entry.get()
                try:
                    tax_rate = float(tax_rate) if tax_rate else 0.0
                    discount = float(discount) if discount else 0.0
                except ValueError:
                    messagebox.showerror("Error", "Invalid tax or discount value", parent=self)
                    return
                self.invoice = Invoice(customer_name, tax_rate, discount)

            item = self.invoice.add_item(product, quantity)
            self.items_listbox.insert(tk.END, str(item))
            self.status_label.config(text=f"Added item: {item}")
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)

    def calculate_and_print(self):
        if not self.invoice or not self.invoice.items:
            messagebox.showerror("Error", "No items in invoice", parent=self)
            return
        total = self.invoice.calculate_total()
        self.invoice.print_invoice()
        messagebox.showinfo("Invoice Total", f"Total amount: ${total:.2f}", parent=self)
        self.status_label.config(text="Calculated invoice total")

    def save_and_exit(self):
        if not self.invoice or not self.invoice.items:
            messagebox.showerror("Error", "No items to save", parent=self)
            return
        self.invoice.calculate_total()
        filename = self.invoice.save_invoice()
        self.inventory_manager.save_products()
        messagebox.showinfo("Saved", f"Invoice saved to: {filename}", parent=self)
        self.status_label.config(text="Invoice saved")
        self.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = InvoiceProGUI(root)
    root.mainloop()
