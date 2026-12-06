"""The shop's data. In a real store this would be a database —
the shape is what matters: the agent only learns what its
tools tell it, never the file directly."""

PRODUCTS = {
    "Aurora Headphones": {"price": 129.99, "stock": 14},
    "Nebula Mechanical Keyboard": {"price": 89.50, "stock": 7},
    "Vertex Laptop Stand": {"price": 45.00, "stock": 22},
    "Pulse Smart Watch": {"price": 199.99, "stock": 5},
    "Drift Office Chair": {"price": 249.00, "stock": 3},
    "Echo Ceramic Mug": {"price": 18.75, "stock": 40},
}

ORDERS = []


def find_product(name: str):
    """Forgiving lookup: case-insensitive, partial names match."""
    key = name.strip().lower()
    for product in PRODUCTS:
        if key in product.lower() or product.lower() in key:
            return product
    return None
