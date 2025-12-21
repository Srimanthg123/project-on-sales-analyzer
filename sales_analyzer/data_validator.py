from sales_analyzer.exceptions import SalesDataError

def validate_record(record: str):
    parts = record.strip().split(",")

    if len(parts) != 3:
        raise SalesDataError("Invalid record format")

    product, quantity, price = parts

    if not quantity.isdigit():
        raise SalesDataError("Quantity must be numeric")

    try:
        price = float(price)
    except ValueError:
        raise SalesDataError("Price must be numeric")

    if int(quantity) <= 0 or price <= 0:
        raise SalesDataError("Quantity and price must be greater than zero")

    return product, int(quantity), price