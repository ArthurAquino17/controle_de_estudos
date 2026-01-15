from __future__ import annotations

from datetime import date, timedelta

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget

from ...i18n import tr
from ...repositories import SessionRepository
from ...settings import get_language


class AnalyticsPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.session_repo = SessionRepository()

        layout = QVBoxLayout(self)
        layout.setSpacing(16)

        layout.addWidget(self._build_heatmap())
        layout.addWidget(self._build_monthly())
        layout.addWidget(self._build_topics())
        layout.addStretch()

        self.refresh()

    def _build_heatmap(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)
        title = QLabel(tr("analytics.heatmap"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.heatmap_canvas = FigureCanvas(figure)
        self.heatmap_axes = figure.add_subplot(111)
        layout.addWidget(self.heatmap_canvas)
        return card

    def _build_monthly(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)
        title = QLabel(tr("analytics.monthly"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.monthly_canvas = FigureCanvas(figure)
        self.monthly_axes = figure.add_subplot(111)
        layout.addWidget(self.monthly_canvas)
        return card

    def _build_topics(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)
        title = QLabel(tr("analytics.topic"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.topic_canvas = FigureCanvas(figure)
        self.topic_axes = figure.add_subplot(111)
        layout.addWidget(self.topic_canvas)
        return card

    def refresh(self) -> None:
        self._refresh_heatmap()
        self._refresh_monthly()
        self._refresh_topics()

    def _refresh_heatmap(self) -> None:
        days = 70
        data = self.session_repo.minutes_by_day_range(days)
        values = {day: total for day, total in data}

        end_date = date.today()
        start_date = end_date - timedelta(days=days - 1)
        date_list = [start_date + timedelta(days=i) for i in range(days)]

        weeks = days // 7
        matrix = [[0 for _ in range(weeks)] for _ in range(7)]

        for index, day in enumerate(date_list):
            week_index = index // 7
            day_index = day.weekday()
            matrix[day_index][week_index] = values.get(day.isoformat(), 0)

        self.heatmap_axes.clear()
        if data:
            self.heatmap_axes.imshow(matrix, aspect="auto", cmap="Blues")
            weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
            if get_language() == "pt":
                weekdays = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"]
            self.heatmap_axes.set_yticks(range(7))
            self.heatmap_axes.set_yticklabels(weekdays)
            self.heatmap_axes.set_xticks([])
        else:
            self.heatmap_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
            self.heatmap_axes.set_xticks([])
            self.heatmap_axes.set_yticks([])
        self.heatmap_canvas.draw_idle()

    def _refresh_monthly(self) -> None:
        data = self.session_repo.minutes_by_month(12)
        months = [item[0] for item in data]
        values = [item[1] for item in data]

        self.monthly_axes.clear()
        if months:
            self.monthly_axes.bar(months, values, color="#2d6cdf")
            self.monthly_axes.set_ylabel(tr("common.minutes"))
            self.monthly_axes.tick_params(axis="x", labelrotation=30)
        else:
            self.monthly_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
            self.monthly_axes.set_xticks([])
            self.monthly_axes.set_yticks([])
        self.monthly_canvas.draw_idle()

    def _refresh_topics(self) -> None:
        data = self.session_repo.minutes_by_topic()
        topics = [item[0] for item in data]
        values = [item[1] for item in data]

        self.topic_axes.clear()
        if topics:
            self.topic_axes.bar(topics, values, color="#16a34a")
            self.topic_axes.set_ylabel(tr("common.minutes"))
            self.topic_axes.tick_params(axis="x", labelrotation=20)
        else:
            self.topic_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
            self.topic_axes.set_xticks([])
            self.topic_axes.set_yticks([])
        self.topic_canvas.draw_idle()
