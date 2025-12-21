from sales_analyzer.file_operations import read_sales_file
from sales_analyzer.data_validator import validate_record
from sales_analyzer.exceptions import SalesDataError
from sales_analyzer.logger_config import setup_logger

logger = setup_logger()

def main():
    total_sales = 0
    valid_records = 0

    logger.info("Sales Analyzer started")

    try:
        records = read_sales_file("data/sales_data.txt")

        for record in records:
            try:
                product, qty, price = validate_record(record)
                sale_amount = qty * price
                total_sales += sale_amount
                valid_records += 1
                logger.info(f"Processed {product}: {sale_amount}")
            except SalesDataError as e:
                logger.error(f"Invalid record '{record.strip()}': {e}")

        print("----- SALES SUMMARY -----")
        print(f"Valid Transactions: {valid_records}")
        print(f"Total Sales Amount: ₹{total_sales}")

    except FileNotFoundError:
        logger.error("Sales data file not found")

if __name__ == "__main__":
    main()