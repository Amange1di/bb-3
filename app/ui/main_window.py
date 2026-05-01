from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QListWidget,
    QVBoxLayout,
)
from app.services.services import NotesService


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.service = NotesService()
        self.setup_window()
        self.create_widgets()
        self.create_layout()
        self.connect_signals()

    def setup_window(self):
        self.setWindowTitle("Notes APP")
        self.resize(400, 400)

    def create_widgets(self):
        self.title = QLabel("Мои заметки")
        self.input_note = QLineEdit()
        self.input_note.setPlaceholderText("Введите заметку")
        self.button_add = QPushButton("Добавить")
        self.notes_list = QListWidget()

    def create_layout(self):
        layout = QVBoxLayout()

        layout.addWidget(self.title)
        layout.addWidget(self.input_note)
        layout.addWidget(self.button_add)
        layout.addWidget(self.notes_list)

        self.setLayout(layout)

    def connect_signals(self):
        self.button_add.clicked.connect(self.add_note)
        self.notes_list.itemDoubleClicked.connect(self.remove_note)

    def add_note(self):
        text = self.input_note.text()

        self.service.add_note(text)
        self.update_notes()
        self.input_note.clear()

    def update_notes(self):
        self.notes_list.clear()

        self.notes_list.addItems(self.service.get_notes())

    def remove_note(self, item):
        row = self.notes_list.row(item)
        self.service.remove_note(row)
        self.update_notes()
