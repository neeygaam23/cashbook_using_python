from PySide6.QtWidgets import QDialog, QFormLayout, QLineEdit, QDoubleSpinBox, QComboBox, QDateEdit, QDialogButtonBox
from PySide6.QtCore import QDate

class AddTransactionDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add Transaction")
        layout = QFormLayout(self)
        
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        layout.addRow("Date:", self.date_edit)
        
        self.desc_edit = QLineEdit()
        layout.addRow("Description:", self.desc_edit)
        
        self.amount_spin = QDoubleSpinBox()
        self.amount_spin.setRange(0, 999999)
        layout.addRow("Amount:", self.amount_spin)
        
        self.type_combo = QComboBox()
        self.type_combo.addItems(["Receipt", "Payment"])
        layout.addRow("Type:", self.type_combo)
        
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)
    
    def get_data(self):
        return {
            "date": self.date_edit.date().toString("yyyy-MM-dd"),
            "description": self.desc_edit.text(),
            "amount": self.amount_spin.value(),
            "type": self.type_combo.currentText()
        }