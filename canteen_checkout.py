import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QGridLayout, QLabel, QLineEdit,
    QMessageBox, QPushButton, QTextEdit, QWidget,
)

# Dictionary of products and their prices (naira)
PRODUCTS = {
    "Meat Pie": 500,
    "Sausage Roll": 400,
    "Bottled Water": 200,
    "Soft Drink": 350,
    "Jollof Rice": 1200,
    "Chicken & Chips": 2500,
    "Fruit Juice": 600,
}


def naira(amount):
    """Format a number as naira, e.g. ₦1,250.00"""
    return f"₦{amount:,.2f}"


class CanteenApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("School Canteen Checkout")
        self.resize(520, 640)

        # List of order items; each item is a dict: name, price, qty
        self.order = []
        self.order_closed = False  # True after a successful checkout

        self.build_ui()
        self.refresh_summary()

    # ---------- UI ----------
    def build_ui(self):
        layout = QGridLayout(self)

        title = QLabel("School Canteen Checkout")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title, 0, 0, 1, 2)

        layout.addWidget(QLabel("Product:"), 1, 0)
        self.product_box = QComboBox()
        for name, price in PRODUCTS.items():
            self.product_box.addItem(f"{name} - {naira(price)}", name)
        layout.addWidget(self.product_box, 1, 1)

        layout.addWidget(QLabel("Quantity:"), 2, 0)
        self.qty_input = QLineEdit("1")
        self.qty_input.setPlaceholderText("Enter quantity")
        layout.addWidget(self.qty_input, 2, 1)

        self.add_btn = QPushButton("Add to Order")
        self.add_btn.clicked.connect(self.add_to_order)
        layout.addWidget(self.add_btn, 3, 0, 1, 2)

        layout.addWidget(QLabel("Order Summary / Receipt:"), 4, 0, 1, 2)
        self.summary = QTextEdit()
        self.summary.setReadOnly(True)
        self.summary.setFont(QFont("Courier New", 10))
        layout.addWidget(self.summary, 5, 0, 1, 2)

        layout.addWidget(QLabel("Amount Paid (₦):"), 6, 0)
        self.paid_input = QLineEdit()
        self.paid_input.setPlaceholderText("Enter amount paid")
        layout.addWidget(self.paid_input, 6, 1)

        self.checkout_btn = QPushButton("Checkout")
        self.checkout_btn.clicked.connect(self.checkout)
        layout.addWidget(self.checkout_btn, 7, 0, 1, 2)

        self.new_btn = QPushButton("New Order")
        self.new_btn.clicked.connect(self.new_order)
        layout.addWidget(self.new_btn, 8, 0, 1, 2)

    # ---------- Helpers ----------
    def show_error(self, message):
        QMessageBox.warning(self, "Error", message)

    def calculate_subtotal(self):
        """Loop through the order, return the subtotal."""
        subtotal = 0
        for item in self.order:
            subtotal += item["price"] * item["qty"]
        return subtotal

    def get_discount_rate(self, subtotal):
        if subtotal < 2000:
            return 0.0
        elif subtotal < 5000:
            return 0.05
        else:
            return 0.10

    def item_lines(self):
        """Build the receipt lines for each item using a for loop."""
        lines = []
        for item in self.order:
            cost = item["price"] * item["qty"]
            lines.append(
                f"{item['name']}\n"
                f"   {item['qty']} x {naira(item['price'])} = {naira(cost)}"
            )
        return lines

    def refresh_summary(self, footer=""):
        lines = ["=== CANTEEN RECEIPT ===", ""]
        if self.order:
            lines.extend(self.item_lines())
        else:
            lines.append("(no items yet)")
        lines.append("")
        lines.append(f"Subtotal: {naira(self.calculate_subtotal())}")
        if footer:
            lines.append(footer)
        self.summary.setPlainText("\n".join(lines))

    # ---------- Actions ----------
    def add_to_order(self):
        if self.order_closed:
            self.show_error("This order is complete. Click 'New Order' to continue.")
            return

        try:
            qty = int(self.qty_input.text().strip())
        except ValueError:
            self.show_error("Quantity must be a whole number (e.g. 1, 2, 3).")
            return

        if qty <= 0:
            self.show_error("Quantity must be greater than zero.")
            return

        name = self.product_box.currentData()
        price = PRODUCTS[name]

        # If the product is already in the order, increase its quantity
        for item in self.order:
            if item["name"] == name:
                item["qty"] += qty
                break
        else:
            self.order.append({"name": name, "price": price, "qty": qty})

        self.qty_input.setText("1")
        self.refresh_summary()

    def checkout(self):
        if self.order_closed:
            self.show_error("This order is already paid. Click 'New Order'.")
            return

        if not self.order:
            self.show_error("The order is empty. Add at least one item first.")
            return

        try:
            paid = float(self.paid_input.text().strip().replace(",", ""))
        except ValueError:
            self.show_error("Amount paid must be a valid number.")
            return

        if paid < 0:
            self.show_error("Amount paid cannot be negative.")
            return

        subtotal = self.calculate_subtotal()
        rate = self.get_discount_rate(subtotal)
        discount = subtotal * rate
        total = subtotal - discount

        # Build the receipt
        lines = ["=== CANTEEN RECEIPT ===", ""]
        lines.extend(self.item_lines())
        lines.append("")
        lines.append(f"Subtotal:     {naira(subtotal)}")
        lines.append(f"Discount ({rate * 100:.0f}%): -{naira(discount)}")
        lines.append(f"Final Total:  {naira(total)}")
        lines.append(f"Amount Paid:  {naira(paid)}")

        if paid < total:
            # Not enough: show shortfall, keep the order open
            shortfall = total - paid
            lines.append("")
            lines.append(f"INSUFFICIENT PAYMENT. Customer must pay {naira(shortfall)} more.")
            self.summary.setPlainText("\n".join(lines))
            return

        change = paid - total
        lines.append(f"Change Due:   {naira(change)}")
        lines.append("")
        lines.append("Thank you! Click 'New Order' for the next customer.")
        self.summary.setPlainText("\n".join(lines))
        self.order_closed = True

    def new_order(self):
        self.order.clear()
        self.order_closed = False
        self.qty_input.setText("1")
        self.paid_input.clear()
        self.product_box.setCurrentIndex(0)
        self.refresh_summary()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CanteenApp()
    window.show()
    sys.exit(app.exec())
