
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

from PyQt6.QtGui import QDoubleValidator
from PyQt6.QtCore import Qt

class WeightConverter(QWidget):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowTitle("Weight Converter")
        self.setFixedSize(400, 300)

        # Initialize the user interface
        self.init_ui()

    def init_ui(self):

        # Main layout
        layout = QVBoxLayout()

        # Application title
        title = QLabel("KG to LB Converter")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #145A32;
            padding: 10px;
        """)

        layout.addWidget(title)

        # Input label
        input_label = QLabel("Enter weight in kilograms (KG):")
        layout.addWidget(input_label)

        # Input field
        self.weight_input = QLineEdit()
        self.weight_input.setPlaceholderText("Enter weight...")
        self.weight_input.setValidator(
            QDoubleValidator(0.0, 1000000.0, 2, self)
        )

        layout.addWidget(self.weight_input)

        # Result label
        self.result_label = QLabel("Result will appear here")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #21618C;
            padding: 15px;
        """)

        layout.addWidget(self.result_label)

        # Convert button
        self.convert_button = QPushButton("Convert Weight")
        self.convert_button.setStyleSheet("""
            QPushButton {
                background-color: #145A32;
                color: white;
                padding: 12px;
                font-size: 15px;
                border-radius: 6px;
            }

            QPushButton:hover {
                background-color: #196F3D;
            }
        """)

        self.convert_button.clicked.connect(
            self.convert_weight
        )

        layout.addWidget(self.convert_button)

        # Clear button
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_fields)

        layout.addWidget(self.clear_button)

        # Set window layout
        self.setLayout(layout)

    def convert_weight(self):

        # Get input value
        weight_text = self.weight_input.text().strip()

        if not weight_text:
            QMessageBox.warning(
                self,
                "Input Error",
                "Please enter a weight in kilograms."
            )
            return

        try:
            weight_kg = float(weight_text)

            # Conversion calculation
            weight_lb = weight_kg * 2.20462

            # Display result
            self.result_label.setText(
                f"{weight_kg:.2f} KG = {weight_lb:.2f} LB"
            )

        except ValueError:
            QMessageBox.warning(
                self,
                "Invalid Input",
                "Please enter a valid number."
            )

    def clear_fields(self):

        self.weight_input.clear()
        self.result_label.setText("Result will appear here")
        self.weight_input.setFocus()

# Application entry point
def main():

    app = QApplication(sys.argv)

    window = WeightConverter()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()