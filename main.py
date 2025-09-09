import tkinter as tk
from gui import InvoiceProGUI

def main():
    """Main entry point for InvoicePro"""
    root = tk.Tk()
    app = InvoiceProGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
