import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QTextEdit

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Matn taxlil dastur")
oyna.resize(500, 500)

text = QTextEdit(oyna)
text.move(10, 10)
text.resize(480, 250)

btn = QPushButton("Hisobla", oyna)
btn.move(10, 270)
btn.resize(100, 30)

label = QLabel("", oyna)
label.move(10, 310)
label.resize(300, 100)


def click():
    matn = text.toPlainText()

    sozlar = len(matn.split())
    harflar = sum(1 for h in matn if h.isalpha())
    belgilar = len(matn)

    label.setText(
        f"So'zlar soni: {sozlar}\n"
        f"Harflar soni: {harflar}\n"
        f"Belgilar soni: {belgilar}"
    )

btn.clicked.connect(click)

oyna.show()
sys.exit(app.exec_())