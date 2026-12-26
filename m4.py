import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QGridLayout, QLineEdit, QPushButton
from PyQt5.QtCore import Qt

class KalkulyatorUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kalkulyator")
        self.resize(280, 360)

        main_layout = QVBoxLayout()

        display = QLineEdit()
        display.setReadOnly(True)
        display.setAlignment(Qt.AlignRight)
        display.setFixedHeight(50)
        main_layout.addWidget(display)

        grid = QGridLayout()
        tugmalar = [
            ("C", 0, 0), ("±", 0, 1), ("%", 0, 2), ("/", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("*", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("+", 3, 3),
            ("0", 4, 0, 1, 2), (".", 4, 2), ("=", 4, 3),
        ]

        for item in tugmalar:
            matn = item[0]
            qator = item[1]
            ustun = item[2]
            row_span = item[3] if len(item) > 3 else 1
            col_span = item[4] if len(item) > 4 else 1

            btn = QPushButton(matn)
            btn.setFixedHeight(50)
            grid.addWidget(btn, qator, ustun, row_span, col_span)

        main_layout.addLayout(grid)
        self.setLayout(main_layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    oyna = KalkulyatorUI()
    oyna.show()
    sys.exit(app.exec_())


