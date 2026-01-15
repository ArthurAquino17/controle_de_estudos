from __future__ import annotations

from datetime import date

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ...repositories import SessionRepository
from ...services.analytics import total_minutes_last_days, total_minutes_today
from ...services.streaks import current_streak_days
from ...i18n import tr


class DashboardPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.session_repo = SessionRepository()

        layout = QVBoxLayout(self)
        layout.setSpacing(18)

        stats_layout = QGridLayout()
        stats_layout.setSpacing(14)

        self.today_card = self._build_stat_card(tr("dashboard.today"), f"0 {tr('common.min')}")
        self.week_card = self._build_stat_card(tr("dashboard.week"), f"0 {tr('common.min')}")
        self.streak_card = self._build_stat_card(tr("dashboard.streak"), f"0 {tr('common.days')}")

        stats_layout.addWidget(self.today_card, 0, 0)
        stats_layout.addWidget(self.week_card, 0, 1)
        stats_layout.addWidget(self.streak_card, 0, 2)

        layout.addLayout(stats_layout)
        layout.addWidget(self._build_quick_add())
        layout.addStretch()

        self.refresh_stats()

    def _build_stat_card(self, title: str, value: str) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        card_layout = QVBoxLayout(card)
        label = QLabel(title)
        label.setStyleSheet("font-size: 12px; color: #6b7280;")
        value_label = QLabel(value)
        value_label.setObjectName("ValueLabel")
        value_label.setStyleSheet("font-size: 26px; font-weight: 700;")
        card_layout.addWidget(label)
        card_layout.addWidget(value_label)
        card_layout.addStretch()
        card.value_label = value_label
        return card

    def _build_quick_add(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title = QLabel(tr("dashboard.quick_add"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        form_layout = QHBoxLayout()
        self.topic_input = QLineEdit()
        self.topic_input.setPlaceholderText(tr("dashboard.topic"))
        self.minutes_input = QSpinBox()
        self.minutes_input.setRange(5, 600)
        self.minutes_input.setSingleStep(5)
        self.minutes_input.setSuffix(f" {tr('common.min')}")
        self.minutes_input.setValue(30)
        self.add_button = QPushButton(tr("dashboard.save"))
        self.add_button.clicked.connect(self._save_session)

        form_layout.addWidget(self.topic_input)
        form_layout.addWidget(self.minutes_input)
        form_layout.addWidget(self.add_button)

        layout.addLayout(form_layout)
        return card

    def _save_session(self) -> None:
        topic = self.topic_input.text().strip()
        if not topic:
            self.topic_input.setPlaceholderText(tr("dashboard.need_topic"))
            return
        minutes = int(self.minutes_input.value())
        self.session_repo.add(topic=topic, minutes=minutes, session_date=date.today().isoformat())
        self.topic_input.clear()
        self.refresh_stats()

    def refresh_stats(self) -> None:
        self.today_card.value_label.setText(f"{total_minutes_today()} {tr('common.min')}")
        self.week_card.value_label.setText(f"{total_minutes_last_days(7)} {tr('common.min')}")
        self.streak_card.value_label.setText(f"{current_streak_days()} {tr('common.days')}")
