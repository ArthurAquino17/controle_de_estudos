from __future__ import annotations

from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from ...repositories import TopicRepository
from ...i18n import tr


class TopicsPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.topic_repo = TopicRepository()

        layout = QVBoxLayout(self)
        layout.setSpacing(16)

        layout.addWidget(self._build_form())

        self.list_widget = QListWidget()
        self.list_widget.setMinimumHeight(240)
        layout.addWidget(self.list_widget)

        self.refresh_topics()

    def _build_form(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title = QLabel(tr("topics.title"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        row = QHBoxLayout()
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(tr("topics.name"))
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText(tr("topics.notes"))
        self.notes_input.setFixedHeight(60)
        self.add_button = QPushButton(tr("topics.add"))
        self.add_button.clicked.connect(self._add_topic)

        row.addWidget(self.name_input)
        row.addWidget(self.notes_input)
        row.addWidget(self.add_button)
        layout.addLayout(row)
        return card

    def _add_topic(self) -> None:
        name = self.name_input.text().strip()
        if not name:
            self.name_input.setPlaceholderText(tr("topics.need_name"))
            return
        notes = self.notes_input.toPlainText().strip() or None
        self.topic_repo.add(name=name, notes=notes)
        self.name_input.clear()
        self.notes_input.clear()
        self.refresh_topics()

    def refresh_topics(self) -> None:
        self.list_widget.clear()
        for topic in self.topic_repo.list_all():
            description = topic.notes or tr("topics.no_notes")
            self.list_widget.addItem(f"{topic.name} - {description}")
