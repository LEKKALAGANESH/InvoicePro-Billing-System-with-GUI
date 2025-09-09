import json
from product import Product

class InventoryManager:
    def __init__(self):
        self.products = []
    
    def add_product(self, name, price, stock=0):
        """Add a new product to inventory"""
        product_id = len(self.products) + 1
        new_product = Product(product_id, name, price, stock)
        self.products.append(new_product)
        return new_product
    
    def update_product(self, product_id, name=None, price=None, stock=None):
        """Update an existing product"""
        product = self.find_product_by_id(product_id)
        if not product:
            raise ValueError("Product not found")
        
        if name is not None:
            product.name = name
        if price is not None:
            product.price = price
        if stock is not None:
            product.stock = stock
        
        return product
    
    def find_product_by_id(self, product_id):
        """Find a product by its ID"""
        for product in self.products:
            if product.id == product_id:
                return product
        return None
    
    def find_product_by_name(self, name):
        """Find products by name (case-insensitive search)"""
        return [product for product in self.products if name.lower() in product.name.lower()]
    
    def view_products(self):
        """Display all products in inventory"""
        if not self.products:
            print("No products in inventory.")
            return
        
        print("\n" + "="*60)
        print("PRODUCT INVENTORY")
        print("="*60)
        for product in self.products:
            print(product)
        print("="*60)
    
    def load_products(self, filename="products.json"):
        """Load products from JSON file"""
        try:
            with open(filename, 'r') as f:
                products_data = json.load(f)
                self.products = [Product.from_dict(data) for data in products_data]
        except FileNotFoundError:
            print("Products file not found. Starting with empty inventory.")
        except json.JSONDecodeError:
            print("Error reading products file. Starting with empty inventory.")
    
    def save_products(self, filename="products.json"):
        """Save products to JSON file"""
        with open(filename, 'w') as f:
            json.dump([product.to_dict() for product in self.products], f, indent=2)
    
    def get_available_products(self):
        """Get list of products with available stock"""
        return [product for product in self.products if product.stock > 0]
