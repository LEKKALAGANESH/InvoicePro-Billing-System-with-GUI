import json

class Product:
    def __init__(self, product_id, name, price, stock=0):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock
    
    def update_stock(self, quantity):
        """Update product stock quantity"""
        if self.stock + quantity < 0:
            raise ValueError("Insufficient stock")
        self.stock += quantity
    
    def validate_stock(self, quantity):
        """Check if sufficient stock is available"""
        if quantity > self.stock:
            raise ValueError(f"Insufficient stock. Available: {self.stock}, Requested: {quantity}")
        return True
    
    def to_dict(self):
        """Convert product object to dictionary for JSON storage"""
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "stock": self.stock
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create product object from dictionary"""
        return cls(data["id"], data["name"], data["price"], data["stock"])
    
    def __str__(self):
        return f"Product {self.id}: {self.name} - ${self.price:.2f} (Stock: {self.stock})"
