import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Kantakt")
oyna.resize(300,250)

label = QLabel("Ism:", oyna)
label.move(35,15)
label.resize(100,10)

label = QLabel("Familya:", oyna)
label.move(15,45)
label.resize(100,10)

label = QLabel("Telefon raqam:", oyna)
label.move(15,70)
label.resize(100,20)

text1 = QLineEdit(oyna)
text1.move(75,5)
text1.resize(150,25)

text2 = QLineEdit(oyna)
text2.move(75,35)
text2.resize(150,25)

text3 = QLineEdit(oyna)
text3.move(115,65)
text3.resize(150,25)

btn = QPushButton(oyna)
btn.move(75,100)
btn.resize(150,30)
btn.setText("Kantakt yaratish")

def click():
    ism = text1.text()
    familya = text2.text()
    nomer = text3.text()

    if ism == '' or familya == '' or nomer =='':
        label1.setText("Kontakt xato!")
    else:
        with open("kontaktlar.txt", "a", encoding="utf-8") as file:
            file.write(f"Ism: {ism} Familiya: {familya} Nomer: {nomer}\n")
            label1.setText("Kontakt yaratildi")


btn.clicked.connect(click)

label1 = QLabel("", oyna)
label1.move(100,150)
label1.resize(200,30)



oyna.show()
sys.exit(app.exec_())
