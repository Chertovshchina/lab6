from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач (0)")
        self.resize(550, 420)
        self.init_ui()
        self.connect_signals()
        self.statusBar().showMessage("Готово к работе")

    def init_ui(self):
        self.title_label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button = QPushButton("Добавить")

        self.task_list = QListWidget()

        self.toggle_done_button = QPushButton("Выполнено")
        self.delete_button = QPushButton("Удалить")
        self.delete_done_button = QPushButton("Удалить выполненные")
        self.clear_button = QPushButton("Очистить всё")

        self.count_label = QLabel("Количество задач: 0 (выполнено: 0)")

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.toggle_done_button)
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.delete_done_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.count_label)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.toggle_done_button.clicked.connect(self.toggle_task_done)
        self.delete_button.clicked.connect(self.delete_task)
        self.delete_done_button.clicked.connect(self.delete_completed_tasks)
        self.clear_button.clicked.connect(self.clear_tasks)

    def add_task(self):
        text = self.task_input.text().strip()
        if not text:
            QMessageBox.warning(self, "Пустой ввод", "Введите название задачи")
            return

        item = QListWidgetItem(text)
        item.setData(Qt.ItemDataRole.UserRole, False)
        self.task_list.addItem(item)

        self.task_input.clear()
        self.update_counter()
        self.statusBar().showMessage(f"Добавлена задача: «{text}»", 3000)

    def toggle_task_done(self):
        current_item = self.task_list.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Отметка задачи", "Выберите задачу из списка")
            return

        is_done = not bool(current_item.data(Qt.ItemDataRole.UserRole))
        current_item.setData(Qt.ItemDataRole.UserRole, is_done)

        font = current_item.font()
        font.setStrikeOut(is_done)
        current_item.setFont(font)

        if is_done:
            current_item.setForeground(QColor("gray"))
            self.statusBar().showMessage("Задача отмечена как выполненная", 3000)
        else:
            current_item.setForeground(QColor("black"))
            self.statusBar().showMessage("Отметка о выполнении снята", 3000)

        self.update_counter()

    def delete_task(self):
        current_row = self.task_list.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Удаление", "Выберите задачу для удаления")
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(current_row)
            self.update_counter()
            self.statusBar().showMessage("Выбранная задача удалена", 3000)

    def delete_completed_tasks(self):
        completed_rows = [
            i for i in range(self.task_list.count())
            if self.task_list.item(i).data(Qt.ItemDataRole.UserRole)
        ]
        if not completed_rows:
            QMessageBox.information(self, "Удаление", "Выполненных задач нет")
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            f"Удалить выполненные задачи ({len(completed_rows)} шт.)?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            for row in reversed(completed_rows):
                self.task_list.takeItem(row)
            self.update_counter()
            self.statusBar().showMessage("Выполненные задачи удалены", 3000)

    def clear_tasks(self):
        if self.task_list.count() == 0:
            return

        reply = QMessageBox.question(
            self,
            "Очистка списка",
            "Вы уверены, что хотите удалить все задачи?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_counter()
            self.statusBar().showMessage("Список задач полностью очищен", 3000)

    def update_counter(self):
        total = self.task_list.count()
        completed = sum(
            1 for i in range(total)
            if self.task_list.item(i).data(Qt.ItemDataRole.UserRole)
        )
        self.count_label.setText(f"Количество задач: {total} (выполнено: {completed})")
        self.setWindowTitle(f"Менеджер задач ({total})")
