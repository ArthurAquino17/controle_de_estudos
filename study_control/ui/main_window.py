from __future__ import annotations

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from .widgets import (
    AnalyticsPanel,
    BooksPanel,
    DashboardPanel,
    GoalsPanel,
    ProgressPanel,
    SettingsPanel,
    TopicsPanel,
)
from ..i18n import tr


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(tr("app.title"))
        self.setMinimumSize(1100, 700)

        container = QWidget()
        main_layout = QHBoxLayout(container)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(18)

        sidebar = self._build_sidebar()
        self.stack = QStackedWidget()
        self.stack.addWidget(DashboardPanel())
        self.stack.addWidget(ProgressPanel())
        self.stack.addWidget(GoalsPanel())
        self.stack.addWidget(TopicsPanel())
        self.stack.addWidget(BooksPanel())
        self.stack.addWidget(AnalyticsPanel())
        self.stack.addWidget(SettingsPanel())

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stack, 1)

        self.setCentralWidget(container)

    def _build_sidebar(self) -> QFrame:
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(220)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        title = QLabel(tr("app.title"))
        title.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(title)

        nav_group = QButtonGroup(self)
        nav_group.setExclusive(True)

        def add_nav(text: str, index: int) -> QPushButton:
            button = QPushButton(text)
            button.setCheckable(True)
            button.clicked.connect(lambda: self.stack.setCurrentIndex(index))
            nav_group.addButton(button)
            layout.addWidget(button)
            return button

        self.dashboard_button = add_nav(tr("nav.dashboard"), 0)
        add_nav(tr("nav.sessions"), 1)
        add_nav(tr("nav.goals"), 2)
        add_nav(tr("nav.topics"), 3)
        add_nav(tr("nav.books"), 4)
        add_nav(tr("nav.analytics"), 5)
        add_nav(tr("nav.settings"), 6)

        layout.addStretch()

        self.dashboard_button.setChecked(True)
        return sidebar
