from __future__ import annotations

from pathlib import Path

from PyQt6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QFileDialog,
    QVBoxLayout,
    QWidget,
)

from ... import __version__
from ...backup import export_to_csv, export_to_json, import_from_json
from ...drive_sync import sync_export
from ...i18n import tr
from ...settings import (
    add_user,
    get_active_user,
    get_drive_client_secrets,
    get_drive_folder_id,
    get_language,
    get_update_url,
    list_users,
    set_active_user,
    set_drive_client_secrets,
    set_drive_folder_id,
    set_language,
    set_update_url,
)
from ...updater import check_update


class SettingsPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setSpacing(16)

        layout.addWidget(self._build_users())
        layout.addWidget(self._build_language())
        layout.addWidget(self._build_export())
        layout.addWidget(self._build_drive())
        layout.addWidget(self._build_update())
        layout.addStretch()

    def _build_users(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title = QLabel(tr("settings.users"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        active_layout = QHBoxLayout()
        active_layout.addWidget(QLabel(f"{tr('settings.active_user')}: {get_active_user()}"))
        layout.addLayout(active_layout)

        row = QHBoxLayout()
        self.user_select = QComboBox()
        self.user_select.addItems(list_users())
        row.addWidget(self.user_select)
        switch_button = QPushButton(tr("settings.switch_user"))
        switch_button.clicked.connect(self._switch_user)
        row.addWidget(switch_button)
        layout.addLayout(row)

        add_row = QHBoxLayout()
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText(tr("settings.add_user"))
        add_row.addWidget(self.user_input)
        add_button = QPushButton(tr("settings.add_user"))
        add_button.clicked.connect(self._add_user)
        add_row.addWidget(add_button)
        layout.addLayout(add_row)

        return card

    def _build_language(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QHBoxLayout(card)

        layout.addWidget(QLabel(tr("settings.language")))
        self.language_select = QComboBox()
        self.language_select.addItems(["pt", "en"])
        self.language_select.setCurrentText(get_language())
        self.language_select.currentTextChanged.connect(self._change_language)
        layout.addWidget(self.language_select)
        return card

    def _build_export(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title = QLabel(tr("settings.export"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        row = QHBoxLayout()
        export_csv = QPushButton(tr("settings.export_csv"))
        export_csv.clicked.connect(self._export_csv)
        export_json = QPushButton(tr("settings.export_json"))
        export_json.clicked.connect(self._export_json)
        import_json = QPushButton(tr("settings.import_json"))
        import_json.clicked.connect(self._import_json)
        row.addWidget(export_csv)
        row.addWidget(export_json)
        row.addWidget(import_json)
        layout.addLayout(row)

        return card

    def _build_drive(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title = QLabel(tr("settings.drive"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        secrets_row = QHBoxLayout()
        self.secrets_input = QLineEdit(get_drive_client_secrets())
        self.secrets_input.setPlaceholderText(tr("settings.drive.secrets"))
        secrets_row.addWidget(self.secrets_input)
        pick_button = QPushButton("...")
        pick_button.clicked.connect(self._pick_secrets)
        secrets_row.addWidget(pick_button)
        layout.addLayout(secrets_row)

        folder_row = QHBoxLayout()
        self.folder_input = QLineEdit(get_drive_folder_id())
        self.folder_input.setPlaceholderText(tr("settings.drive.folder"))
        folder_row.addWidget(self.folder_input)
        layout.addLayout(folder_row)

        sync_button = QPushButton(tr("settings.drive.sync"))
        sync_button.clicked.connect(self._sync_drive)
        layout.addWidget(sync_button)
        return card

    def _build_update(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)

        title = QLabel(tr("settings.update"))
        title.setStyleSheet("font-size: 16px; font-weight: 600;")
        layout.addWidget(title)

        url_row = QHBoxLayout()
        self.update_input = QLineEdit(get_update_url())
        self.update_input.setPlaceholderText(tr("settings.update.url"))
        url_row.addWidget(self.update_input)
        check_button = QPushButton(tr("settings.update.check"))
        check_button.clicked.connect(self._check_updates)
        url_row.addWidget(check_button)
        layout.addLayout(url_row)

        return card

    def _switch_user(self) -> None:
        set_active_user(self.user_select.currentText())
        QMessageBox.information(self, tr("settings.users"), tr("settings.language.restart"))

    def _add_user(self) -> None:
        name = self.user_input.text().strip()
        if not name:
            return
        normalized = add_user(name)
        if self.user_select.findText(normalized) == -1:
            self.user_select.addItem(normalized)
        self.user_select.setCurrentText(normalized)
        self.user_input.clear()
        QMessageBox.information(self, tr("settings.users"), tr("settings.language.restart"))

    def _change_language(self, value: str) -> None:
        set_language(value)
        QMessageBox.information(self, tr("settings.language"), tr("settings.language.restart"))

    def _export_csv(self) -> None:
        directory = QFileDialog.getExistingDirectory(self, tr("settings.export_csv"))
        if directory:
            export_to_csv(directory)

    def _export_json(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, tr("settings.export_json"), "backup.json", "JSON (*.json)")
        if path:
            export_to_json(path)

    def _import_json(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, tr("settings.import_json"), "", "JSON (*.json)")
        if path:
            import_from_json(path)
            QMessageBox.information(self, tr("settings.import_json"), tr("settings.import_done"))

    def _pick_secrets(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, tr("settings.drive.secrets"), "", "JSON (*.json)")
        if path:
            self.secrets_input.setText(path)
            set_drive_client_secrets(path)

    def _sync_drive(self) -> None:
        secrets = self.secrets_input.text().strip()
        folder_id = self.folder_input.text().strip()
        set_drive_client_secrets(secrets)
        set_drive_folder_id(folder_id)

        export_path = Path.home() / "controle_estudos_backup.json"
        export_to_json(str(export_path))
        try:
            file_id = sync_export(str(export_path), folder_id or None, secrets)
            QMessageBox.information(self, tr("settings.drive"), f"OK: {file_id}")
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, tr("settings.drive"), str(exc))

    def _check_updates(self) -> None:
        url = self.update_input.text().strip()
        set_update_url(url)
        if not url:
            QMessageBox.information(self, tr("settings.update"), tr("settings.update.no_url"))
            return
        try:
            has_update, version = check_update(__version__, url)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, tr("settings.update"), str(exc))
            return
        if has_update:
            QMessageBox.information(
                self, tr("settings.update"), tr("settings.update.available", version=version)
            )
        else:
            QMessageBox.information(self, tr("settings.update"), tr("settings.update.ok"))
