import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
from PyQt5.QtCore import Qt

class JuftSonlarApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Juft sonlarni chiqarish")
        self.resize(350, 180)

        layout = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Sonlarni kiriting (masalan: 2 3 4 6 7 11 100)")
        layout.addWidget(self.input)

        self.btn = QPushButton("Juft sonlarni chiqarish")
        self.btn.clicked.connect(self.juft_sonlarni_chiqar)
        layout.addWidget(self.btn)

        self.label = QLabel("")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.setLayout(layout)

    def juft_sonlarni_chiqar(self):
        qismlar = self.input.text().strip().split()
        juftlar = []

        for qism in qismlar:
            if qism.lstrip("-").isdigit():
                son = int(qism)
                if son % 2 == 0:
                    juftlar.append(str(son))

        self.label.setText(" ".join(juftlar))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    oyna = JuftSonlarApp()
    oyna.show()
    sys.exit(app.exec_())
