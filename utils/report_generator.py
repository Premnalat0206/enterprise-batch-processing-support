from datetime import datetime
import os


def generate_report(summary, start_time, end_time):

    execution_time = end_time - start_time

    report_folder = "reports"
    os.makedirs(report_folder, exist_ok=True)

    report_file = os.path.join(report_folder, "daily_report.txt")

    with open(report_file, "w") as file:

        file.write("=" * 60 + "\n")
        file.write("      DAILY BATCH EXECUTION REPORT\n")
        file.write("=" * 60 + "\n\n")

        file.write(
            "Project Name      : Enterprise Batch Processing & Production Support Simulator\n"
        )

        file.write(
            "Batch Name        : Customer Transaction Batch\n"
        )

        file.write(
            f"Execution Date    : {datetime.now().strftime('%d-%m-%Y')}\n"
        )

        file.write(
            f"Start Time        : {start_time.strftime('%H:%M:%S')}\n"
        )

        file.write(
            f"End Time          : {end_time.strftime('%H:%M:%S')}\n"
        )

        file.write(
            f"Execution Time    : {execution_time.total_seconds():.2f} Seconds\n\n"
        )

        file.write(
            f"Total Records     : {summary['total_records']}\n"
        )

        file.write(
            f"Valid Records     : {summary['valid_records']}\n"
        )

        file.write(
            f"Rejected Records  : {summary['invalid_records']}\n\n"
        )

        status = "SUCCESS"

        if summary["invalid_records"] > 0:
            status = "COMPLETED WITH ERRORS"

        file.write(f"Batch Status      : {status}\n")

        file.write("\n")
        file.write("=" * 60 + "\n")