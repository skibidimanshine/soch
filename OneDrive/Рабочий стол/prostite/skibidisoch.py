import json

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLineEdit,
    QPushButton,
    QListWidget,
    QLabel,
    QComboBox,
    QMessageBox,
    QInputDialog
)

tasks = []
FILE_NAME = "tasks.json"


def save_tasks():
    file = open(FILE_NAME, "w", encoding="utf-8")
    json.dump(tasks, file, ensure_ascii=False, indent=4)
    file.close()


def load_tasks():
    global tasks

    try:
        file = open(FILE_NAME, "r", encoding="utf-8")
        tasks = json.load(file)
        file.close()
    except:
        tasks = []


def update_task_list():
    list_widget.clear()

    search_text = search_input.text().lower()
    filter_type = filter_box.currentText()

    count = 0

    for task in tasks:

        title = task["title"]
        done = task["done"]

        if search_text not in title.lower():
            continue

        if filter_type == "Выполненные" and not done:
            continue

        if filter_type == "Невыполненные" and done:
            continue

        status = "✅" if done else "❌"

        list_widget.addItem(f"{title} [{status}]")

        count += 1

    count_label.setText(f"Количество задач: {count}")


def add_task():
    text = task_input.text().strip()

    if text == "":
        QMessageBox.warning(window, "Ошибка", "Введите задачу!")
        return

    task = {
        "title": text,
        "done": False
    }

    tasks.append(task)

    task_input.clear()

    save_tasks()
    update_task_list()


def get_selected_index():
    row = list_widget.currentRow()

    if row == -1:
        return None

    visible_indexes = []

    search_text = search_input.text().lower()
    filter_type = filter_box.currentText()

    for i in range(len(tasks)):

        title = tasks[i]["title"]
        done = tasks[i]["done"]

        if search_text not in title.lower():
            continue

        if filter_type == "Выполненные" and not done:
            continue

        if filter_type == "Невыполненные" and done:
            continue

        visible_indexes.append(i)

    return visible_indexes[row]


def toggle_task():
    index = get_selected_index()

    if index is None:
        QMessageBox.warning(window, "Ошибка", "Выберите задачу!")
        return

    tasks[index]["done"] = not tasks[index]["done"]

    save_tasks()
    update_task_list()


def delete_task():
    index = get_selected_index()

    if index is None:
        QMessageBox.warning(window, "Ошибка", "Выберите задачу!")
        return

    del tasks[index]

    save_tasks()
    update_task_list()


def edit_task():
    index = get_selected_index()

    if index is None:
        QMessageBox.warning(window, "Ошибка", "Выберите задачу!")
        return

    current_text = tasks[index]["title"]

    new_text, ok = QInputDialog.getText(
        window,
        "Редактирование",
        "Введите новый текст:",
        text=current_text
    )

    if ok and new_text.strip() != "":
        tasks[index]["title"] = new_text.strip()

        save_tasks()
        update_task_list()


app = QApplication([])

window = QWidget()
window.setWindowTitle("TaskFlow")
window.resize(700, 500)


task_input = QLineEdit()
task_input.setPlaceholderText("Введите задачу")

add_button = QPushButton("Добавить задачу")

search_input = QLineEdit()
search_input.setPlaceholderText("Поиск")

list_widget = QListWidget()

done_button = QPushButton("Выполнено")
edit_button = QPushButton("Редактировать")
delete_button = QPushButton("Удалить")

filter_box = QComboBox()
filter_box.addItems([
    "Все",
    "Выполненные",
    "Невыполненные"
])

count_label = QLabel("Количество задач: 0")


main_layout = QVBoxLayout()


top_layout = QHBoxLayout()

top_layout.addWidget(task_input)
top_layout.addWidget(add_button)
top_layout.addWidget(search_input)


center_layout = QGridLayout()


right_layout = QVBoxLayout()

right_layout.addWidget(done_button)
right_layout.addWidget(edit_button)
right_layout.addWidget(delete_button)
right_layout.addStretch()


center_layout.addWidget(list_widget, 0, 0)
center_layout.addLayout(right_layout, 0, 1)


bottom_layout = QHBoxLayout()

bottom_layout.addWidget(filter_box)
bottom_layout.addStretch()
bottom_layout.addWidget(count_label)


main_layout.addLayout(top_layout)
main_layout.addLayout(center_layout)
main_layout.addLayout(bottom_layout)

window.setLayout(main_layout)


add_button.clicked.connect(add_task)

done_button.clicked.connect(toggle_task)

edit_button.clicked.connect(edit_task)

delete_button.clicked.connect(delete_task)

search_input.textChanged.connect(update_task_list)

filter_box.currentIndexChanged.connect(update_task_list)


load_tasks()
update_task_list()


window.show()

app.exec_()