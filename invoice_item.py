class InvoiceItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.total_price = product.price * quantity
    
    def get_total_price(self):
        """Get the total price for this item"""
        return self.total_price
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity} = ${self.total_price:.2f}"
