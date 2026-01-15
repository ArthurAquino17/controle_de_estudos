from __future__ import annotations

from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
)

from ..i18n import tr
from ..settings import add_user, list_users, set_active_user


class UserSelectionDialog(QDialog):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(tr("dialog.user.title"))

        layout = QVBoxLayout(self)

        self.user_list = QListWidget()
        self.user_list.addItems(list_users())
        layout.addWidget(self.user_list)

        add_layout = QHBoxLayout()
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(tr("settings.add_user"))
        self.add_button = QPushButton(tr("dialog.user.create"))
        self.add_button.clicked.connect(self._create_user)
        add_layout.addWidget(self.name_input)
        add_layout.addWidget(self.add_button)
        layout.addLayout(add_layout)

        self.select_button = QPushButton(tr("dialog.user.select"))
        self.select_button.clicked.connect(self._select_user)
        layout.addWidget(self.select_button)

    def _create_user(self) -> None:
        name = self.name_input.text().strip()
        if not name:
            return
        normalized = add_user(name)
        self.user_list.addItem(normalized)
        self.user_list.setCurrentRow(self.user_list.count() - 1)
        self.name_input.clear()

    def _select_user(self) -> None:
        current = self.user_list.currentItem()
        if current is None:
            return
        set_active_user(current.text())
        self.accept()


def select_user() -> bool:
    dialog = UserSelectionDialog()
    return dialog.exec() == QDialog.DialogCode.Accepted
