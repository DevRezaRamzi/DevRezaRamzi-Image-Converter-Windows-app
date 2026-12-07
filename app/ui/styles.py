
def app_stylesheet():
    return """
    QWidget {
        font-family: "Segoe UI";
        color: #E8ECEF;
        font-size: 13px;
    }

    QMainWindow, QWidget#centralWidget {
        background-color: #11171B;
    }

    QLabel#brand {
        color: #49D6B0;
        font-size: 18px;
        font-weight: bold;
    }

    QLabel#brandSubtitle {
        color: #84939B;
        font-size: 10px;
        letter-spacing: 2px;
    }

    QLabel#pageTitle {
        color: #F2F5F6;
        font-size: 25px;
        font-weight: bold;
    }

    QLabel#description {
        color: #91A0A8;
        font-size: 13px;
    }

    QFrame#dropArea {
        background-color: #182126;
        border: 2px dashed #3C5557;
        border-radius: 16px;
    }

    QLabel#dropIcon {
        color: #49D6B0;
        font-size: 42px;
        font-weight: bold;
    }

    QLabel#dropTitle {
        color: #F2F5F6;
        font-size: 17px;
        font-weight: bold;
    }

    QLabel#dropDescription {
        color: #91A0A8;
        font-size: 12px;
    }

    QPushButton {
        background-color: #26343A;
        color: #E8ECEF;
        border: 1px solid #35464D;
        border-radius: 8px;
        padding: 10px 18px;
        font-weight: bold;
    }

    QPushButton:hover {
        background-color: #34474E;
    }

    QPushButton#primaryButton {
        background-color: #49D6B0;
        color: #10201D;
        border: none;
        font-size: 14px;
        padding: 13px 24px;
    }

    QPushButton#primaryButton:hover {
        background-color: #65E5C2;
    }

    QPushButton#primaryButton:disabled {
        background-color: #34443F;
        color: #83928C;
    }

    QPushButton#clearButton {
        background-color: transparent;
        color: #E58B8B;
        border: 1px solid #654343;
    }

    QListWidget {
        background-color: #182126;
        border: 1px solid #29383E;
        border-radius: 10px;
        padding: 8px;
        outline: none;
    }

    QListWidget::item {
        padding: 10px;
        border-bottom: 1px solid #29383E;
    }

    QListWidget::item:selected {
        background-color: #29443F;
        color: #FFFFFF;
        border-radius: 5px;
    }

    QComboBox {
        background-color: #182126;
        border: 1px solid #35464D;
        border-radius: 7px;
        padding: 8px 12px;
        min-width: 90px;
    }

    QComboBox QAbstractItemView {
        background-color: #182126;
        selection-background-color: #29443F;
    }

    QStatusBar {
        background-color: #0D1215;
        color: #91A0A8;
    }
    """
