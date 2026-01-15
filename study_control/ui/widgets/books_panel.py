from __future__ import annotations

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtWidgets import (
    QComboBox,
    QFrame,
    QGridLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QSizePolicy,
    QScrollArea,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ...repositories import BookRepository
from ...i18n import tr

_STATUS_OPTIONS = ["reading", "planned", "done"]


class BooksPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.book_repo = BookRepository()

        layout = QVBoxLayout(self)
        layout.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setSpacing(16)

        content_layout.addWidget(self._build_form())
        content_layout.addWidget(self._build_topic_chart())
        content_layout.addWidget(self._build_progress_chart())
        content_layout.addWidget(self._build_status_chart())
        self.list_widget = QListWidget()
        self.list_widget.setMinimumHeight(240)
        content_layout.addWidget(self.list_widget)
        content_layout.addStretch()

        scroll.setWidget(content)
        layout.addWidget(scroll)

        self.refresh_books()

    def _build_form(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QGridLayout(card)
        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 1)
        layout.setHorizontalSpacing(18)
        layout.setVerticalSpacing(14)
        card.setMinimumHeight(360)

        title = QLabel(tr("books.title"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title, 0, 0, 1, 2)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText(tr("books.field.title"))
        self.title_input.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.title_input.setMinimumHeight(36)
        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText(tr("books.field.author"))
        self.author_input.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.author_input.setMinimumHeight(36)
        self.topic_input = QLineEdit()
        self.topic_input.setPlaceholderText(tr("books.field.topic"))
        self.topic_input.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.topic_input.setMinimumHeight(36)

        self.status_input = QComboBox()
        self.status_input.addItems([tr(f"status.{code}") for code in _STATUS_OPTIONS])
        self.status_input.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.status_input.setMinimumHeight(36)

        self.pages_total_input = QSpinBox()
        self.pages_total_input.setRange(0, 10000)
        self.pages_total_input.setMinimumHeight(36)
        self.pages_read_input = QSpinBox()
        self.pages_read_input.setRange(0, 10000)
        self.pages_read_input.setMinimumHeight(36)

        self.add_button = QPushButton(tr("books.add"))
        self.add_button.clicked.connect(self._add_book)

        layout.addWidget(self._field_group(tr("books.field.title"), self.title_input), 1, 0)
        layout.addWidget(self._field_group(tr("books.field.author"), self.author_input), 1, 1)
        layout.addWidget(self._field_group(tr("books.field.topic"), self.topic_input), 2, 0)
        layout.addWidget(self._field_group(tr("books.field.status"), self.status_input), 2, 1)
        layout.addWidget(self._field_group(tr("books.field.pages_total"), self.pages_total_input), 3, 0)
        layout.addWidget(self._field_group(tr("books.field.pages_read"), self.pages_read_input), 3, 1)
        layout.addWidget(self.add_button, 4, 0, 1, 2)
        return card

    def _field_group(self, label_text: str, field: QWidget) -> QWidget:
        wrapper = QWidget()
        layout = QVBoxLayout(wrapper)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        label = QLabel(label_text)
        label.setStyleSheet("font-size: 12px; color: #6b7280;")
        layout.addWidget(label)
        layout.addWidget(field)
        return wrapper

    def _build_topic_chart(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        header = QLabel(tr("books.chart.topic"))
        header.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(header)

        self.total_label = QLabel(f"{tr('books.total_read')}: 0 {tr('common.pages')}")
        self.total_label.setStyleSheet("color: #4b5563;")
        layout.addWidget(self.total_label)

        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.topic_canvas = FigureCanvas(figure)
        self.topic_axes = figure.add_subplot(111)
        layout.addWidget(self.topic_canvas)
        return card

    def _build_progress_chart(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        header = QLabel(tr("books.chart.progress"))
        header.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(header)

        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.progress_canvas = FigureCanvas(figure)
        self.progress_axes = figure.add_subplot(111)
        layout.addWidget(self.progress_canvas)
        return card

    def _build_status_chart(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        header = QLabel(tr("books.chart.status"))
        header.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(header)

        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.status_canvas = FigureCanvas(figure)
        self.status_axes = figure.add_subplot(111)
        layout.addWidget(self.status_canvas)
        return card

    def _add_book(self) -> None:
        title = self.title_input.text().strip()
        if not title:
            self.title_input.setPlaceholderText(tr("books.need_title"))
            return
        author = self.author_input.text().strip() or None
        topic = self.topic_input.text().strip() or None
        status = _STATUS_OPTIONS[self.status_input.currentIndex()]
        pages_total = int(self.pages_total_input.value()) or None
        pages_read = int(self.pages_read_input.value()) or None

        self.book_repo.add(
            title=title,
            author=author,
            status=status,
            pages_total=pages_total,
            pages_read=pages_read,
            topic=topic,
        )
        self.title_input.clear()
        self.author_input.clear()
        self.topic_input.clear()
        self.pages_total_input.setValue(0)
        self.pages_read_input.setValue(0)
        self.refresh_books()

    def refresh_books(self) -> None:
        self.list_widget.clear()
        total_read = 0
        for book in self.book_repo.list_all():
            total = book.pages_total or 0
            read = book.pages_read or 0
            total_read += read
            topic = book.topic or tr("books.no_topic")
            status_label = tr(f"status.{book.status}")
            self.list_widget.addItem(
                tr(
                    "books.list.item",
                    title=book.title,
                    status=status_label,
                    read=str(read),
                    total=str(total),
                    topic=topic,
                )
            )
        self.total_label.setText(f"{tr('books.total_read')}: {total_read} {tr('common.pages')}")
        self._refresh_topic_chart()
        self._refresh_progress_chart()
        self._refresh_status_chart()

    def _refresh_topic_chart(self) -> None:
        data = self.book_repo.pages_read_by_topic()
        topics = [item[0] for item in data]
        values = [item[1] for item in data]

        self.topic_axes.clear()
        if topics:
            self.topic_axes.bar(topics, values, color="#2d6cdf")
            self.topic_axes.set_ylabel(tr("common.pages"))
            self.topic_axes.set_xlabel(tr("books.field.topic"))
            self.topic_axes.tick_params(axis="x", labelrotation=20)
        else:
            self.topic_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
            self.topic_axes.set_xticks([])
            self.topic_axes.set_yticks([])
        self.topic_canvas.draw_idle()

    def _refresh_progress_chart(self) -> None:
        data = self.book_repo.progress_by_book()
        titles = [item[0] for item in data]
        reads = [item[1] for item in data]
        totals = [item[2] for item in data]

        self.progress_axes.clear()
        if titles:
            x = range(len(titles))
            self.progress_axes.bar(x, totals, color="#cbd5e1", label=tr("books.field.pages_total"))
            self.progress_axes.bar(x, reads, color="#2d6cdf", label=tr("books.field.pages_read"))
            self.progress_axes.set_xticks(x)
            self.progress_axes.set_xticklabels(titles, rotation=20, ha="right")
            self.progress_axes.set_ylabel(tr("common.pages"))
            self.progress_axes.legend(loc="upper right")
        else:
            self.progress_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
            self.progress_axes.set_xticks([])
            self.progress_axes.set_yticks([])
        self.progress_canvas.draw_idle()

    def _refresh_status_chart(self) -> None:
        data = self.book_repo.status_counts()
        labels = [tr(f"status.{item[0]}") for item in data]
        values = [item[1] for item in data]

        self.status_axes.clear()
        if labels:
            self.status_axes.pie(values, labels=labels, autopct="%1.0f%%")
        else:
            self.status_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
        self.status_canvas.draw_idle()
