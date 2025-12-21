from .exceptions import InvalidDataError

def validate_record(parts: list):
    """
    Expecting: [product_name, quantity, amount]
    quantity and amount must be numeric and > 0
    """
    if len(parts) != 3:
        raise InvalidDataError("Record does not have 3 fields.")
    product, qty_str, amt_str = parts
    try:
        qty = int(qty_str)
        amt = float(amt_str)
    except ValueError:
        raise InvalidDataError("Quantity or amount not numeric.")
    if qty <= 0 or amt <= 0:
        raise InvalidDataError("Quantity and amount must be > 0.")
    return {"product": product.strip(), "quantity": qty, "amount": amt}