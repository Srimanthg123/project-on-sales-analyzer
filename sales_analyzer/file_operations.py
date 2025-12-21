from sales_analyzer.exceptions import SalesDataError
def read_sales_file(filepath: str):
    with open(filepath, "r") as file:
        return file.readlines()