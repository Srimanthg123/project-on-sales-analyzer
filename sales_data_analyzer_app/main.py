from .logger_config import setup_logger
from .file_operations import read_sales_file, write_summary
from .data_validator import validate_record
from .exceptions import InvalidDataError, FileProcessingError
import os

logger = setup_logger("logs/sales_analyzer.log")

def process_sales(input_path="data/sales_data.txt", output_path="outputs/sales_summary.txt"):
    logger.info("Started Sales Data Analyzer")
    try:
        lines = read_sales_file(input_path)
    except FileProcessingError as e:
        logger.exception("Failed to read input file.")
        return

    total_amount = 0.0
    total_transactions = 0
    summary_lines = []
    for i, raw in enumerate(lines, start=1):
        try:
            parts = [p.strip() for p in raw.split(',')]
            record = validate_record(parts)
            total_amount += record['amount']
            total_transactions += 1
            logger.debug(f"Valid record {i}: {record}")
        except InvalidDataError as e:
            logger.warning(f"Invalid record at line {i}: {raw} | reason: {e}")
        except Exception as e:
            logger.exception(f"Unexpected error processing line {i}: {raw}")

    summary_lines.append(f"Total valid transactions: {total_transactions}")
    summary_lines.append(f"Total sales amount: {total_amount:.2f}")
    write_summary(output_path, summary_lines)
    logger.info("Sales analysis completed. Summary written.")
    logger.info(f"Summary: transactions={total_transactions}, total_amount={total_amount:.2f}")

if __name__ == "__main__":
    process_sales()