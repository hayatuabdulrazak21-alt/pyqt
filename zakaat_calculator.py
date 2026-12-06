import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QLineEdit,
    QPushButton
)

# Create application
app = QApplication(sys.argv)

# Create window
window = QWidget()
window.setWindowTitle("Zakaat Calculator")
window.resize(400, 400)

layout = QVBoxLayout()

# Savings
layout.addWidget(QLabel("Savings Amount:"))
savings_entry = QLineEdit()
layout.addWidget(savings_entry)

# Gold/Silver
layout.addWidget(QLabel("Gold/Silver Value:"))
gold_entry = QLineEdit()
layout.addWidget(gold_entry)

# Investments
layout.addWidget(QLabel("Investment Value:"))
investments_entry = QLineEdit()
layout.addWidget(investments_entry)

# Debts
layout.addWidget(QLabel("Debts/Liabilities:"))
debts_entry = QLineEdit()
layout.addWidget(debts_entry)


def calculate_zakaat():
    try:
        # Retrieve inputs
        savings = float(savings_entry.text() or 0)
        gold = float(gold_entry.text() or 0)
        investments = float(investments_entry.text() or 0)
        debts = float(debts_entry.text() or 0)

        # Calculate net wealth
        total_wealth = savings + gold + investments
        net_wealth = total_wealth - debts

        # Calculate Zakaat
        zakaat_due = max(0, net_wealth) * 0.025

        # Display result
        result_label.setText(
            f"Net Wealth: ${net_wealth:.2f}\n"
            f"Zakaat Due: ${zakaat_due:.2f}"
        )

    except ValueError:
        result_label.setText("Please enter valid numbers.")


# Calculate button
calc_btn = QPushButton("Calculate Zakaat")
calc_btn.clicked.connect(calculate_zakaat)
layout.addWidget(calc_btn)

# Result
result_label = QLabel("Zakaat Due: $0.00")
layout.addWidget(result_label)

# Set layout
window.setLayout(layout)

# Display window
window.show()

sys.exit(app.exec())