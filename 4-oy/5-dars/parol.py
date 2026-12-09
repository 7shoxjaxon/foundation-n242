import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Sign in")
oyna.resize(350,300)

label = QLabel("", oyna)
label.move(100,100)
label.resize(200,30)

text = QLineEdit(oyna)
text.move(100,10)
text.resize(150,25)
text.setPlaceholderText("Login")

text1 = QLineEdit(oyna)
text1.move(100,40)
text1.resize(150,25)
text1.setPlaceholderText("Parol")

btn = QPushButton(oyna)
btn.move(100,70)
btn.resize(90,25)
btn.setText("Sign in")

def click():
    login = text.text()
    parol = text1.text()
    if login == 'Shoxjaxon' and parol == 'demo123':
        label.setText("Xush kelibsiz")
    else:
        label.setText("Parol yoki Login xato!")
        

btn.clicked.connect(click)


oyna.show()
sys.exit(app.exec_())
