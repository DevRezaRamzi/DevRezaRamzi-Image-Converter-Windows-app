from pathlib import Path
from PySide6.QtCore import Qt, Signal, QStandardPaths
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QListWidget,
    QListWidgetItem,
    QFileDialog,
    QMessageBox,
    QComboBox,
)

from app.core.converter import convert_to_jpg
from app.ui.styles import app_stylesheet


SUPPORTED_FORMATS = {".png", ".webp", ".jfif", ".jpg", ".jpeg"}


class DropArea(QFrame):
    files_dropped = Signal(list)

    def __init__(self):
        super().__init__()

        self.setObjectName("dropArea")
        self.setAcceptDrops(True)
        self.setMinimumHeight(155)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon = QLabel("＋")
        icon.setObjectName("dropIcon")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("تصاویر خود را اینجا رها کنید")
        title.setObjectName("dropTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        description = QLabel(
            "یا از دکمه انتخاب تصویر برای افزودن فایل استفاده کنید"
        )
        description.setObjectName("dropDescription")
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(icon)
        layout.addWidget(title)
        layout.addWidget(description)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        paths = []

        for url in event.mimeData().urls():
            if url.isLocalFile():
                paths.append(url.toLocalFile())

        self.files_dropped.emit(paths)
        event.acceptProposedAction()


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("DevRezaRamzi Image Converter")
        self.setMinimumSize(900, 680)
        self.resize(1050, 760)

        pictures_folder = QStandardPaths.writableLocation(
        QStandardPaths.StandardLocation.PicturesLocation
    )

        self.output_folder = (
        Path(pictures_folder) / "DevRezaRamzi Image Converter"
    )

        self.setup_ui()
        self.setStyleSheet(app_stylesheet())

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(35, 25, 35, 20)
        main_layout.setSpacing(18)

        # Header
        header = QHBoxLayout()

        brand = QLabel("DevRezaRamzi")
        brand.setObjectName("brand")

        brand_subtitle = QLabel("IMAGE CONVERTER")
        brand_subtitle.setObjectName("brandSubtitle")

        brand_layout = QVBoxLayout()
        brand_layout.setSpacing(3)
        brand_layout.addWidget(brand)
        brand_layout.addWidget(brand_subtitle)

        header.addLayout(brand_layout)
        header.addStretch()

        version = QLabel("WINDOWS EDITION  |  1.0")
        version.setObjectName("brandSubtitle")
        header.addWidget(version)

        main_layout.addLayout(header)

        # Page title
        title = QLabel("تبدیل تصاویر، ساده و سریع")
        title.setObjectName("pageTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignRight)

        description = QLabel(
            "تصاویر خود را انتخاب کنید و با چند کلیک به JPG تبدیل کنید."
        )
        description.setObjectName("description")
        description.setAlignment(Qt.AlignmentFlag.AlignRight)

        main_layout.addWidget(title)
        main_layout.addWidget(description)

        # Drag and drop area
        self.drop_area = DropArea()
        self.drop_area.files_dropped.connect(self.add_files)
        main_layout.addWidget(self.drop_area)
        choose_button = QPushButton("انتخاب تصاویر از کامپیوتر")
        choose_button.clicked.connect(self.choose_files)
        main_layout.addWidget(choose_button, alignment=Qt.AlignmentFlag.AlignCenter)

        # File list header
        list_header = QHBoxLayout()

        self.count_label = QLabel("تصاویر انتخاب‌شده: ۰")
        self.count_label.setObjectName("description")

        self.clear_button = QPushButton("پاک کردن فهرست")
        self.clear_button.setObjectName("clearButton")
        self.clear_button.clicked.connect(self.clear_files)

        list_header.addWidget(self.count_label)
        list_header.addStretch()
        list_header.addWidget(self.clear_button)

        main_layout.addLayout(list_header)

        # File list
        self.file_list = QListWidget()
        self.file_list.setMinimumHeight(150)
        main_layout.addWidget(self.file_list, 1)

        # Settings
        settings_layout = QHBoxLayout()

        format_label = QLabel("فرمت خروجی:")
        self.format_combo = QComboBox()
        self.format_combo.addItem("JPG", "jpg")

        settings_layout.addWidget(format_label)
        settings_layout.addWidget(self.format_combo)
        settings_layout.addStretch()

        self.remove_button = QPushButton("حذف فایل انتخاب‌شده")
        self.remove_button.clicked.connect(self.remove_selected)
        settings_layout.addWidget(self.remove_button)

        main_layout.addLayout(settings_layout)

        # Bottom action
        bottom_layout = QHBoxLayout()

        self.status_label = QLabel("آماده برای شروع")
        self.status_label.setObjectName("description")

        self.convert_button = QPushButton("تبدیل تصاویر به JPG")
        self.convert_button.setObjectName("primaryButton")
        self.convert_button.setEnabled(False)
        self.convert_button.clicked.connect(self.convert_files)

        bottom_layout.addWidget(self.status_label)
        bottom_layout.addStretch()
        bottom_layout.addWidget(self.convert_button)

        main_layout.addLayout(bottom_layout)

        self.statusBar().showMessage(
            "DevRezaRamzi Image Converter"
        )

    def add_files(self, paths):
        existing_paths = {
            self.file_list.item(index).data(Qt.ItemDataRole.UserRole)
            for index in range(self.file_list.count())
        }

        added_count = 0

        for path in paths:
            file_path = Path(path)

            if not file_path.is_file():
                continue

            if file_path.suffix.lower() not in SUPPORTED_FORMATS:
                continue

            normalized_path = str(file_path.resolve())

            if normalized_path in existing_paths:
                continue

            item = QListWidgetItem(file_path.name)
            item.setData(
                Qt.ItemDataRole.UserRole,
                normalized_path
            )

            self.file_list.addItem(item)
            existing_paths.add(normalized_path)
            added_count += 1

        self.update_file_count()

        if added_count:
            self.status_label.setText(
                f"{added_count} تصویر اضافه شد."
            )
        else:
            self.status_label.setText(
                "تصویر جدید و معتبری اضافه نشد."
            )

    def choose_files(self):
        paths, _ = QFileDialog.getOpenFileNames(
            self,
            "انتخاب تصاویر",
            "",
            "Image Files (*.png *.webp *.jfif *.jpg *.jpeg)"
        )

        if paths:
            self.add_files(paths)

    def clear_files(self):
        self.file_list.clear()
        self.update_file_count()
        self.status_label.setText("فهرست تصاویر پاک شد.")

    def remove_selected(self):
        selected_items = self.file_list.selectedItems()

        for item in selected_items:
            self.file_list.takeItem(
                self.file_list.row(item)
            )

        self.update_file_count()
        self.status_label.setText("فایل‌های انتخاب‌شده حذف شدند.")

    def update_file_count(self):
        count = self.file_list.count()

        self.count_label.setText(
            f"تصاویر انتخاب‌شده: {count}"
        )

        self.convert_button.setEnabled(count > 0)

    def convert_files(self):
        count = self.file_list.count()

        if count == 0:
            return

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        successful = 0
        failed = []

        for index in range(count):
            item = self.file_list.item(index)
            source_path = item.data(Qt.ItemDataRole.UserRole)

            try:
                convert_to_jpg(
                    source_path,
                    self.output_folder
                )
                successful += 1

            except Exception as error:
                failed.append(
                    f"{Path(source_path).name}: {error}"
                )

        self.status_label.setText(
            f"تبدیل موفق: {successful} | ناموفق: {len(failed)}"
        )

        message = (
            f"{successful} تصویر با موفقیت تبدیل شد.\n\n"
            f"محل ذخیره:\n{self.output_folder}"
        )

        if failed:
            message += "\n\nفایل‌های ناموفق:\n" + "\n".join(failed)

        QMessageBox.information(
            self,
            "نتیجه تبدیل",
            message
        )

        self.statusBar().showMessage(
            "عملیات تبدیل به پایان رسید."
        )
