from datetime import datetime

class TransactionLogger:
    LOG_FILE = "Logs.txt"

    @staticmethod
    def log(action, amount, balance):
        timestamp = datetime.now().strftime("%m/%d/%Y %I:%M:%S %p")
        with open(TransactionLogger.LOG_FILE, "a") as file:
            file.write(
                f"{timestamp} {action}: ${amount:.2f} ${balance:.2f}\n"
            )
