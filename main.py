import sys
from PyQt6.QtWidgets import QApplication,QWidget,QVBoxLayout, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("My First Python Application Project")
window.resize(400,500)
button = QPushButton("Click Me!", window)
button.clicked.connect(lambda:
button.setText("Hollow World!"))
window.show()
sys.exit(app.exec())