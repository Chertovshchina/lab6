from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        # Создание элементов интерфейса
        self.title_label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")

        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.count_label = QLabel("Всего задач: 0")

        # Временное размещение элементов в окне для отображения
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.title_label)
        layout.addWidget(self.task_input)
        layout.addWidget(self.add_button)
        layout.addWidget(self.task_list)
        layout.addWidget(self.delete_button)
        layout.addWidget(self.clear_button)
        layout.addWidget(self.count_label)

        self.setCentralWidget(central_widget)
