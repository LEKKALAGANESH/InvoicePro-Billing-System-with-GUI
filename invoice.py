import json
from datetime import datetime
from invoice_item import InvoiceItem

class Invoice:
    def __init__(self, customer_name, tax_rate=0.0, discount=0.0):
        self.invoice_id = self._generate_id()
        self.customer_name = customer_name
        self.items = []
        self.subtotal = 0.0
        self.tax_rate = tax_rate
        self.tax_amount = 0.0
        self.discount = discount
        self.discount_amount = 0.0
        self.total = 0.0
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _generate_id(self):
        """Generate a unique invoice ID based on timestamp"""
        return f"INV-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    
    def add_item(self, product, quantity):
        """Add an item to the invoice"""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        
        # Check stock availability
        product.validate_stock(quantity)
        
        # Create invoice item
        item = InvoiceItem(product, quantity)
        self.items.append(item)
        
        # Update product stock
        product.update_stock(-quantity)
        
        return item
    
    def calculate_total(self):
        """Calculate subtotal, tax, discount, and total"""
        self.subtotal = sum(item.get_total_price() for item in self.items)
        self.discount_amount = self.subtotal * (self.discount / 100)
        taxable_amount = self.subtotal - self.discount_amount
        self.tax_amount = taxable_amount * (self.tax_rate / 100)
        self.total = taxable_amount + self.tax_amount
        
        return self.total
    
    def print_invoice(self):
        """Print the invoice in a structured format"""
        print("\n" + "="*50)
        print(f"INVOICE: {self.invoice_id}")
        print(f"Date: {self.date}")
        print(f"Customer: {self.customer_name}")
        print("-"*50)
        
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item}")
        
        print("-"*50)
        print(f"Subtotal: ${self.subtotal:.2f}")
        if self.discount > 0:
            print(f"Discount ({self.discount}%): -${self.discount_amount:.2f}")
        if self.tax_rate > 0:
            print(f"Tax ({self.tax_rate}%): +${self.tax_amount:.2f}")
        print(f"TOTAL: ${self.total:.2f}")
        print("="*50)
    
    def save_invoice(self):
        """Save invoice to a text file"""
        filename = f"invoices/invoice_{self.invoice_id}.txt"
        with open(filename, 'w') as f:
            f.write(f"INVOICE: {self.invoice_id}\n")
            f.write(f"Date: {self.date}\n")
            f.write(f"Customer: {self.customer_name}\n")
            f.write("-"*50 + "\n")
            
            for i, item in enumerate(self.items, 1):
                f.write(f"{i}. {item}\n")
            
            f.write("-"*50 + "\n")
            f.write(f"Subtotal: ${self.subtotal:.2f}\n")
            if self.discount > 0:
                f.write(f"Discount ({self.discount}%): -${self.discount_amount:.2f}\n")
            if self.tax_rate > 0:
                f.write(f"Tax ({self.tax_rate}%): +${self.tax_amount:.2f}\n")
            f.write(f"TOTAL: ${self.total:.2f}\n")
            f.write("="*50 + "\n")
        
        return filename
    
    def to_dict(self):
        """Convert invoice to dictionary for potential JSON storage"""
        return {
            "invoice_id": self.invoice_id,
            "customer_name": self.customer_name,
            "date": self.date,
            "items": [
                {
                    "product_id": item.product.id,
                    "product_name": item.product.name,
                    "quantity": item.quantity,
                    "unit_price": item.product.price,
                    "total_price": item.total_price
                } for item in self.items
            ],
            "subtotal": self.subtotal,
            "tax_rate": self.tax_rate,
            "tax_amount": self.tax_amount,
            "discount": self.discount,
            "discount_amount": self.discount_amount,
            "total": self.total
        }
