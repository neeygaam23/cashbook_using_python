import sys
from tkinter import dialog
from database import Database
from add_transaction_dialog import AddTransactionDialog
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_main_window import Ui_MainWindow
from PySide6.QtWidgets import QTableWidgetItem

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.db = Database()
        self.refresh_table()
        self.ui.add_transaction_button.clicked.connect(self.add_transaction)
        self.ui.tableWidget.setColumnCount(6)
        self.ui.tableWidget.setHorizontalHeaderLabels(["ID", "Date", "Description", "Receipt", "Payment", "Balance"])

    def add_transaction(self):
        dialog = AddTransactionDialog()
        if dialog.exec():
            data = dialog.get_data()
            self.db.add_transaction(data["date"], data["description"], data["amount"], data["type"])
            self.refresh_table()

    def refresh_table(self):
        # Clear existing rows
        self.ui.tableWidget.setRowCount(0)
        
        # Get all transactions
        transactions = self.db.get_all()
        
        # Populate table
        balance = 0
        for row_num, trans in enumerate(transactions):
            self.ui.tableWidget.insertRow(row_num)
            # trans = (id, date, description, amount, type)
            self.ui.tableWidget.setItem(row_num, 0, QTableWidgetItem(str(trans[0])))   # id
            self.ui.tableWidget.setItem(row_num, 1, QTableWidgetItem(trans[1]))        # date
            self.ui.tableWidget.setItem(row_num, 2, QTableWidgetItem(trans[2]))        # description
            
            amount = trans[3]
            if trans[4] == "Receipt":
                balance += amount
                self.ui.tableWidget.setItem(row_num, 3, QTableWidgetItem(f"${amount:.2f}"))
                self.ui.tableWidget.setItem(row_num, 4, QTableWidgetItem(""))
            else:
                balance -= amount
                self.ui.tableWidget.setItem(row_num, 3, QTableWidgetItem(""))
                self.ui.tableWidget.setItem(row_num, 4, QTableWidgetItem(f"${amount:.2f}"))
            
            self.ui.tableWidget.setItem(row_num, 5, QTableWidgetItem(f"${balance:.2f}"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())