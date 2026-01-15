from __future__ import annotations

from PyQt6.QtGui import QFont


def apply_app_style(app) -> None:
    app.setStyle("Fusion")
    app.setFont(QFont("Poppins", 10))

    app.setStyleSheet(
        """
        QWidget {
            color: #1d1d1f;
        }
        QMainWindow {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #f4f1ea, stop:1 #e6eef4);
        }
        #Sidebar {
            background: #121823;
            border-radius: 18px;
        }
        #Sidebar QLabel {
            color: #e7eaf0;
            font-size: 18px;
            font-weight: 600;
        }
        #Sidebar QPushButton {
            background: transparent;
            color: #cbd2dc;
            text-align: left;
            padding: 10px 14px;
            border-radius: 12px;
            font-size: 14px;
        }
        #Sidebar QPushButton:hover {
            background: #1e2533;
        }
        #Sidebar QPushButton:checked {
            background: #2f3748;
            color: #ffffff;
        }
        #Card {
            background: #ffffff;
            border-radius: 16px;
        }
        #Card QLabel {
            color: #1d1d1f;
        }
        QLineEdit, QTextEdit, QSpinBox, QDateEdit, QComboBox {
            background: #ffffff;
            border: 1px solid #d7dce5;
            border-radius: 10px;
            padding: 6px 10px;
        }
        QPushButton {
            background: #2d6cdf;
            color: #ffffff;
            border: none;
            border-radius: 10px;
            padding: 8px 14px;
            font-weight: 600;
        }
        QPushButton:hover {
            background: #2459b8;
        }
        QTableWidget {
            background: #ffffff;
            border: 1px solid #d7dce5;
            border-radius: 10px;
            gridline-color: #e7eaf0;
        }
        QHeaderView::section {
            background: #f0f3f8;
            padding: 8px;
            border: none;
            font-weight: 600;
        }
        """
    )
