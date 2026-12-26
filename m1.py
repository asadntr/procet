import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
from PyQt5.QtCore import Qt

class KvadratApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kvadrat chizish")
        self.resize(250, 280)
        layout = QVBoxLayout()
        self.input = QLineEdit()
        self.input.setPlaceholderText("Son kiriting (masalan: 5)")
        layout.addWidget(self.input)

        self.btn = QPushButton("Chizish")
        self.btn.clicked.connect(self.kvadrat_chizish)
        layout.addWidget(self.btn)

        self.label = QLabel("")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.setLayout(layout)

    def kvadrat_chizish(self):
        matn = self.input.text().strip()

        if not matn.isdigit() or int(matn) <= 0:
            self.label.setText("Iltimos, musbat butun son kiriting!")
            return

        n = int(matn)

        qator = " ".join(["*"] * n)
        kvadrat = "\n".join([qator] * n)

        self.label.setText(kvadrat)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    oyna = KvadratApp()
    oyna.show()
    sys.exit(app.exec_())
