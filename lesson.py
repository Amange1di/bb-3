import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
)

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("My App")
window.resize(400, 200)

input_field = QLineEdit()
input_field.setPlaceholderText("Введите текст")

button = QPushButton("Показать")

result_label = QLabel("...")

layout = QVBoxLayout()
layout.addWidget(input_field)
layout.addWidget(button)
layout.addWidget(result_label)

window.setLayout(layout)


def show_text():
    text = input_field.text().strip()
    if text:
        result_label.setText(text)
    else:
        result_label.setText("Введите текст!")


button.clicked.connect(show_text)

window.show()
sys.exit(app.exec())
