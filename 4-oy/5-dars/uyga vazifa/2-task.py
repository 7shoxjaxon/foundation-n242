import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("juft sonlar")
oyna.resize(320, 300)

text = QLineEdit(oyna)
text.move(10, 10)
text.resize(300, 25)

btn = QPushButton(oyna)
btn.move(10, 40)
btn.resize(300, 25)
btn.setText("Juft sonlarni chiqarish")

label = QLabel("", oyna)
label.move(130, 40)
label.resize(300, 250)

def click():
    sonlar = text.text().split()
    juftlar = []
    for s in sonlar:
        if s.isdigit() and int(s) % 2 == 0:  
            juftlar.append(s)
    label.setText(" ".join(juftlar))

btn.clicked.connect(click)

oyna.show()
sys.exit(app.exec_())

    
    