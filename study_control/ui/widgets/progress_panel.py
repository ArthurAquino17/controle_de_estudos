from __future__ import annotations

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...repositories import SessionRepository
from ...i18n import tr


class ProgressPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.session_repo = SessionRepository()

        layout = QVBoxLayout(self)
        layout.setSpacing(14)

        header = QFrame()
        header_layout = QHBoxLayout(header)
        title = QLabel(tr("progress.title"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        self.refresh_button = QPushButton(tr("progress.refresh"))
        self.refresh_button.clicked.connect(self.refresh_sessions)
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.refresh_button)

        self.chart_card = QFrame()
        self.chart_card.setObjectName("Card")
        chart_layout = QVBoxLayout(self.chart_card)
        chart_title = QLabel(tr("progress.chart.title"))
        chart_title.setStyleSheet("font-size: 16px; font-weight: 600;")
        chart_layout.addWidget(chart_title)
        figure = Figure(figsize=(5, 2.5), dpi=100)
        figure.patch.set_facecolor("white")
        self.chart_canvas = FigureCanvas(figure)
        self.chart_axes = figure.add_subplot(111)
        chart_layout.addWidget(self.chart_canvas)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(
            [tr("progress.col.date"), tr("progress.col.topic"), tr("progress.col.minutes")]
        )
        self.table.setColumnWidth(0, 120)
        self.table.setColumnWidth(1, 240)
        self.table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(header)
        layout.addWidget(self.chart_card)
        layout.addWidget(self.table)

        self.refresh_sessions()

    def refresh_sessions(self) -> None:
        sessions = self.session_repo.list_all()
        self.table.setRowCount(len(sessions))
        for row, session in enumerate(sessions):
            self.table.setItem(row, 0, QTableWidgetItem(session.session_date))
            self.table.setItem(row, 1, QTableWidgetItem(session.topic))
            self.table.setItem(row, 2, QTableWidgetItem(str(session.minutes)))
        self._refresh_chart()

    def _refresh_chart(self) -> None:
        data = self.session_repo.minutes_by_day(14)
        days = [item[0] for item in data]
        values = [item[1] for item in data]

        self.chart_axes.clear()
        if days:
            self.chart_axes.plot(days, values, marker="o", color="#2d6cdf")
            self.chart_axes.set_ylabel(tr("common.minutes"))
            self.chart_axes.set_xlabel("Dia")
            self.chart_axes.tick_params(axis="x", labelrotation=30)
        else:
            self.chart_axes.text(0.5, 0.5, tr("analytics.empty"), ha="center", va="center")
            self.chart_axes.set_xticks([])
            self.chart_axes.set_yticks([])
        self.chart_canvas.draw_idle()
