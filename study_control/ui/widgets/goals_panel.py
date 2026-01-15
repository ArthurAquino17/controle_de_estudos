from __future__ import annotations

from datetime import date

from PyQt6.QtCore import QDate
from PyQt6.QtWidgets import (
    QDateEdit,
    QFrame,
    QGridLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ...repositories import GoalRepository
from ...i18n import tr


class GoalsPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.goal_repo = GoalRepository()

        layout = QVBoxLayout(self)
        layout.setSpacing(16)

        layout.addWidget(self._build_form())
        self.list_widget = QListWidget()
        self.list_widget.setMinimumHeight(240)
        layout.addWidget(self.list_widget)

        self.refresh_goals()

    def _build_form(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QGridLayout(card)

        title = QLabel(tr("goals.title"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title, 0, 0, 1, 2)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText(tr("goals.label.title"))
        self.minutes_input = QSpinBox()
        self.minutes_input.setRange(30, 10000)
        self.minutes_input.setSingleStep(30)
        self.minutes_input.setSuffix(f" {tr('common.min')}")

        self.due_input = QDateEdit()
        self.due_input.setCalendarPopup(True)
        self.due_input.setDate(QDate.currentDate().addDays(7))

        self.add_button = QPushButton(tr("goals.add"))
        self.add_button.clicked.connect(self._add_goal)

        layout.addWidget(QLabel(tr("goals.label.title")), 1, 0)
        layout.addWidget(self.title_input, 1, 1)
        layout.addWidget(QLabel(tr("goals.label.minutes")), 2, 0)
        layout.addWidget(self.minutes_input, 2, 1)
        layout.addWidget(QLabel(tr("goals.label.due")), 3, 0)
        layout.addWidget(self.due_input, 3, 1)
        layout.addWidget(self.add_button, 4, 1)
        return card

    def _add_goal(self) -> None:
        title = self.title_input.text().strip()
        if not title:
            self.title_input.setPlaceholderText(tr("goals.need_title"))
            return
        target = int(self.minutes_input.value())
        due_date = self.due_input.date().toString("yyyy-MM-dd")
        self.goal_repo.add(title=title, target_minutes=target, due_date=due_date)
        self.title_input.clear()
        self.refresh_goals()

    def refresh_goals(self) -> None:
        self.list_widget.clear()
        for goal in self.goal_repo.list_all():
            due = goal.due_date or date.today().isoformat()
            self.list_widget.addItem(f"{goal.title} - {goal.target_minutes} min - {due}")
