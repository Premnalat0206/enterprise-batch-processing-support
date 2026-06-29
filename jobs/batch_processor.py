from datetime import datetime
import os

from utils.logger import get_logger
from utils.validator import load_data, validate_data
from utils.file_handler import (
    save_valid_records,
    save_invalid_records,
    archive_input_file
)
from utils.report_generator import generate_report
from utils.config_loader import load_config
from database.db_manager import save_batch_execution


class BatchProcessor:

    def __init__(self):

        self.logger = get_logger()

        self.config = load_config()

        self.input_folder = self.config["input_folder"]

    def get_input_file(self):
        """
        Returns the first CSV file present in the input folder.
        """

        files = [
            file
            for file in os.listdir(self.input_folder)
            if file.endswith(".csv")
        ]

        if not files:
            raise FileNotFoundError(
                "No CSV file found inside input folder."
            )

        return os.path.join(self.input_folder, files[0])

    def log_failed_batch(self, start_time):
        """
        Logs failed batch execution into MySQL.
        """

        end_time = datetime.now()

        save_batch_execution(
            summary={
                "total_records": 0,
                "valid_records": 0,
                "invalid_records": 0
            },
            start_time=start_time,
            end_time=end_time,
            batch_name=self.config["batch_name"],
            status="FAILED"
        )

    def run(self):

        start_time = datetime.now()

        try:

            self.logger.info("=" * 60)
            self.logger.info("Batch Execution Started")

            # Find input file automatically
            input_file = self.get_input_file()

            self.logger.info(f"Input File Found : {input_file}")

            # Load Data
            records = load_data(input_file)

            self.logger.info("Input File Loaded Successfully")

            # Validate Data
            valid_records, invalid_records, summary = validate_data(records)

            self.logger.info(f"Total Records     : {summary['total_records']}")
            self.logger.info(f"Valid Records     : {summary['valid_records']}")
            self.logger.info(f"Invalid Records   : {summary['invalid_records']}")

            # Save Valid Records
            save_valid_records(valid_records)
            self.logger.info("Valid records saved successfully.")

            # Save Invalid Records
            save_invalid_records(invalid_records)
            self.logger.info("Rejected records saved successfully.")

            # Archive File
            archive_input_file(input_file)
            self.logger.info("Input file archived successfully.")

            # Generate Report
            end_time = datetime.now()

            generate_report(summary, start_time, end_time)

            # Save Batch History
            save_batch_execution(
                summary=summary,
                start_time=start_time,
                end_time=end_time,
                batch_name=self.config["batch_name"],
                status="SUCCESS"
            )

            self.logger.info("Batch report generated.")
            self.logger.info("Batch history saved to MySQL.")

            self.logger.info("Batch Completed Successfully")
            self.logger.info("=" * 60)

        except FileNotFoundError as e:

            self.log_failed_batch(start_time)

            self.logger.exception(e)

        except PermissionError as e:

            self.log_failed_batch(start_time)

            self.logger.exception(e)

        except Exception as e:

            self.log_failed_batch(start_time)

            self.logger.exception(f"Unexpected Error : {e}")