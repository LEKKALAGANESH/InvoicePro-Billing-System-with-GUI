# InvoicePro - Billing System with GUI

## Overview
InvoicePro is a comprehensive billing system implemented in Python. It manages product inventory, generates invoices with tax and discount calculations, and saves invoices as text files. The project now features a Tkinter-based graphical user interface (GUI) for enhanced usability.

## Features
- Manage product inventory: add, update, and view products with stock tracking
- Create invoices with customer details, tax rates, and discounts
- Add items to invoices with automatic stock validation and updates
- Calculate totals including subtotal, tax, discount, and final amount
- Save invoices to text files in the `invoices/` directory with unique IDs
- Persistent product data storage using JSON with automatic loading
- Intuitive GUI with advanced styling for better user experience
- Comprehensive error handling and user feedback
- Stock level validation to prevent overselling
- Invoice preview with detailed itemization and calculations
- Automatic stock updates after successful invoice creation
- Customer name and date tracking for all invoices

## Installation
1. Ensure Python 3.x is installed on your system.
2. Clone or download the repository.
3. Navigate to the `InvoicePro` directory.

## Usage
Run the application with:
```
python main.py
```
This will open the GUI interface.

## How to Use Each Feature

### Managing Products
1. Click "Manage Products" to open the product management window.
2. **Add Product**: Click "Add Product", enter name, price, and stock quantity.
3. **Update Product**: Select a product from the list, click "Update Product", modify details.
4. **View Products**: The list shows all products with ID, name, price, and stock.
5. Click "Close" to return to main menu.

### Creating Invoices
1. Click "Create Invoice" to open the invoice creation window.
2. Enter customer name, tax rate (%), and discount rate (%).
3. **Add Item**: Click "Add Item", select product ID from the displayed list, enter quantity.
4. **Stock Validation**: System automatically checks if sufficient stock is available before adding items.
5. **View Current Items**: See added items in the list with product details and calculated prices.
6. **Calculate & Print Bill**: Preview the complete invoice with subtotal, tax, discount, and final total.
7. **Save Invoice & Exit**: Save the invoice to a uniquely named text file and automatically update product stock levels.
8. **Error Handling**: Receive clear error messages for invalid inputs, insufficient stock, or calculation errors.

## Why These Features Were Added

### Product Inventory Management
- **Why**: Retail businesses need to track product availability, prices, and stock levels to manage inventory effectively.
- **Benefit**: Prevents overselling, helps with pricing decisions, and maintains accurate stock records.

### Invoice Generation with Tax and Discounts
- **Why**: Business invoices must include accurate calculations for taxes and discounts, as required by accounting standards and tax regulations.
- **Benefit**: Ensures proper financial record-keeping and compliance with business practices.

### Stock Validation and Updates
- **Why**: Real retail systems automatically reduce stock when items are sold to prevent overselling and maintain inventory accuracy.
- **Benefit**: Prevents selling products that are out of stock and provides real-time inventory updates.

### Persistent Data Storage
- **Why**: Business systems need to maintain data across sessions, similar to how retail software stores product and transaction data.
- **Benefit**: Ensures business data is preserved and can be accessed in future sessions.

### GUI Interface
- **Why**: Point-of-sale and billing systems use graphical interfaces for quick operation by retail staff and managers.
- **Benefit**: Makes the system more efficient for daily business operations and reduces training time.

### Invoice Saving to Files
- **Why**: Businesses need permanent records of transactions for accounting, auditing, and customer reference.
- **Benefit**: Provides a paper trail for all sales transactions and customer billing history.

### Customer Details and Itemized Billing
- **Why**: Invoices must identify customers and list purchased items with quantities and prices for transparency and record-keeping.
- **Benefit**: Allows businesses to track customer purchases and provides detailed billing information.

### Stock Level Validation
- **Why**: Retail businesses must prevent selling products that are out of stock to maintain customer satisfaction and inventory accuracy.
- **Benefit**: Prevents overselling, ensures accurate inventory tracking, and maintains business credibility.

### Automatic Stock Updates
- **Why**: Real retail systems automatically reduce inventory when items are sold to maintain accurate stock levels in real-time.
- **Benefit**: Ensures inventory data stays current and helps with reordering decisions.

### Invoice Preview and Calculations
- **Why**: Businesses need to review invoices before finalizing to ensure accuracy of calculations, taxes, and discounts.
- **Benefit**: Prevents billing errors and provides transparency in pricing calculations.

### Unique Invoice IDs
- **Why**: Each invoice needs a unique identifier for tracking, referencing, and audit purposes, similar to how businesses number their invoices.
- **Benefit**: Enables easy invoice tracking and prevents confusion with duplicate invoice numbers.

### Comprehensive Error Handling
- **Why**: Business applications must handle errors gracefully to prevent data loss and provide clear feedback about validation issues.
- **Benefit**: Improves operational efficiency and reduces user frustration during invoice creation.

## Project Structure
- `product.py`: Defines the Product class for inventory items.
- `invoice_item.py`: Defines the InvoiceItem class for invoice line items.
- `invoice.py`: Defines the Invoice class with calculation and saving methods.
- `inventory.py`: Defines the InventoryManager class for product operations.
- `gui.py`: Implements the Tkinter GUI with windows for product management and invoice creation.
- `main.py`: Entry point to launch the GUI.
- `products.json`: JSON file for storing product data.
- `invoices/`: Directory for saved invoice text files.

## Future Improvements
- Add PDF export for invoices.
- Implement database integration for better performance.
- Add search and filtering capabilities for products and invoices.
- Enhance GUI with charts and reports.
- Add barcode scanning for products.
- Implement customer management system.

## License
MIT License
