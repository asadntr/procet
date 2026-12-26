import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
from PyQt5.QtCore import Qt

class MatnTahlilApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Matn tahlili")
        self.resize(350, 180)

        layout = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Matn kiriting")
        layout.addWidget(self.input)

        self.btn = QPushButton("Hisoblash")
        self.btn.clicked.connect(self.hisobla)
        layout.addWidget(self.btn)

        self.label = QLabel("")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.setLayout(layout)

    def hisobla(self):
        matn = self.input.text()
        sozlar = len(matn.split())
        harflar = sum(1 for c in matn if c.isalpha())
        belgilar = len(matn)
        self.label.setText(f"So'zlar: {sozlar} | Harflar: {harflar} | Belgilar: {belgilar}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    oyna = MatnTahlilApp()
    oyna.show()
    sys.exit(app.exec_())
