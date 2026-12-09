import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("kvadrat")
oyna.resize(320, 300)

text = QLineEdit(oyna)
text.move(10, 10)
text.resize(300, 25)

btn = QPushButton(oyna)
btn.move(10, 40)
btn.resize(300, 25)
btn.setText("Chizish")

label = QLabel("", oyna)
label.move(130, 40)
label.resize(300, 250)

def click():
    try:
        n = int(text.text())        
    except ValueError:
        label.setText("Son kiriting!")
        return

    natija = ""
    for i in range(n):
        for j in range(n):
            natija += "* "
        natija += "\n"               

    label.setText(natija)             

btn.clicked.connect(click)

oyna.show()
sys.exit(app.exec_())