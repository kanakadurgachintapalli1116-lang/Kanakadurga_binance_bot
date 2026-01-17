# utils.py

def validate_symbol(symbol):
    """Check if the symbol ends with USDT"""
    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT pairs allowed")

def validate_quantity(qty):
    """Check if quantity is greater than 0"""
    if float(qty) <= 0:
        raise ValueError("Quantity must be greater than 0")