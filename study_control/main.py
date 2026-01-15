import sys

from PyQt6.QtWidgets import QApplication

from .ui import MainWindow, apply_app_style
from .ui.user_dialog import select_user
from .settings import get_active_user


def main() -> int:
    app = QApplication(sys.argv)
    apply_app_style(app)
    if not get_active_user():
        if not select_user():
            return 0
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
