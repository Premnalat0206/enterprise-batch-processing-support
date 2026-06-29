import csv


def load_data(file_path):
    """
    Reads CSV file and returns all records.
    """
    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def validate_record(record, transaction_ids):
    """
    Validates a single record.
    Returns (True, "") if valid.
    Returns (False, error_reason) if invalid.
    """

    # Duplicate Transaction ID
    if record["transaction_id"] in transaction_ids:
        return False, "Duplicate Transaction ID"

    # Customer ID Missing
    if record["customer_id"].strip() == "":
        return False, "Customer ID Missing"

    # Invalid Amount
    try:
        if float(record["amount"]) <= 0:
            return False, "Invalid Amount"
    except ValueError:
        return False, "Invalid Amount"

    # Invalid Transaction Type
    if record["transaction_type"] not in ["CREDIT", "DEBIT"]:
        return False, "Invalid Transaction Type"

    # Invalid Status
    if record["status"] not in ["SUCCESS", "FAILED"]:
        return False, "Invalid Status"

    return True, ""


def validate_data(records):
    """
    Validates all records.
    Returns:
        valid_records
        invalid_records
        summary
    """

    valid_records = []
    invalid_records = []

    transaction_ids = set()

    for record in records:

        is_valid, error = validate_record(record, transaction_ids)

        if is_valid:
            transaction_ids.add(record["transaction_id"])
            valid_records.append(record)

        else:
            record["error_reason"] = error
            invalid_records.append(record)

    summary = {
        "total_records": len(records),
        "valid_records": len(valid_records),
        "invalid_records": len(invalid_records)
    }

    return valid_records, invalid_records, summary