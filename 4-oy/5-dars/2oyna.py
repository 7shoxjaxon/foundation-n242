import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Calculator")
oyna.resize(350,300)

label = QLabel("", oyna)
label.move(100,70)
label.resize(200,30)

text = QLineEdit(oyna)
text.move(100,10)
text.resize(150,25)

btn = QPushButton(oyna)
btn.move(100,40)
btn.resize(90,25)

def click():
    amal = text.text().split()

    son1 = int(amal[0])
    son2 = int(amal[2])

    if amal[1] == '/':
        natija = son1 / son2
    elif amal[1] == '*':
        natija = son1 * son2
    elif amal[1] == '+':
        natija = son1 + son2
    elif amal[1] == '-':
        natija = son1 - son2
    else:
        return

    label.setText(str(natija))

btn.clicked.connect(click)


oyna.show()
sys.exit(app.exec_())
