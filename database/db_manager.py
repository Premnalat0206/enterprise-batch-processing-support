import mysql.connector
from utils.config_loader import load_config


config = load_config()


def get_connection():
    """
    Creates and returns a MySQL database connection.
    """

    connection = mysql.connector.connect(
        host=config["db_host"],
        port=config["db_port"],
        user=config["db_user"],
        password=config["db_password"],
        database=config["db_name"]
    )

    return connection


def insert_batch_history(
    batch_name,
    execution_date,
    start_time,
    end_time,
    execution_time_seconds,
    total_records,
    valid_records,
    invalid_records,
    status
):
    """
    Inserts one batch execution record into MySQL.
    """

    connection = get_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO batch_execution_history
    (
        batch_name,
        execution_date,
        start_time,
        end_time,
        execution_time_seconds,
        total_records,
        valid_records,
        invalid_records,
        status
    )
    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        batch_name,
        execution_date,
        start_time,
        end_time,
        execution_time_seconds,
        total_records,
        valid_records,
        invalid_records,
        status
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

def save_batch_execution(summary, start_time, end_time, batch_name, status):

    execution_time = int((end_time - start_time).total_seconds())

    insert_batch_history(
        batch_name=batch_name,
        execution_date=start_time.date(),
        start_time=start_time,
        end_time=end_time,
        execution_time_seconds=execution_time,
        total_records=summary["total_records"],
        valid_records=summary["valid_records"],
        invalid_records=summary["invalid_records"],
        status=status
    )