import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox


app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Register")
oyna.resize(750, 600)
oyna.setStyleSheet("background-color: #131313;")

fon = QLabel(oyna)
fon.setGeometry(135, 50, 480, 500)
fon.setStyleSheet("background-color: #1c2c32;")

label = QLabel("Create a Free Account", oyna)
label.setGeometry(150, 70, 450, 55)
label.setStyleSheet("""
    color: white;
    font-size: 32px;
    font-weight: bold;
    background: transparent;
""")


text1 = QLineEdit(oyna)
text1.setGeometry(208, 150, 346, 45)
text1.setPlaceholderText("Enter Your Username ...")

text2 = QLineEdit(oyna)
text2.setGeometry(208, 214, 346, 45)
text2.setPlaceholderText("Enter Your Password ...")
text2.setEchoMode(QLineEdit.Password)

text3 = QLineEdit(oyna)
text3.setGeometry(208, 278, 346, 45)
text3.setPlaceholderText("Enter Your Email ...")

text4 = QLineEdit(oyna)
text4.setGeometry(208, 342, 346, 45)
text4.setPlaceholderText("Enter Your Phone Number ...")

stil = """
    background-color: #f5f5f5;
    color: black;
    border: 1px solid #a0b8c5;
    border-radius: 6px;
    padding-left: 10px;
    font-size: 15px;
"""

text1.setStyleSheet(stil)
text2.setStyleSheet(stil)
text3.setStyleSheet(stil)
text4.setStyleSheet(stil)

def register():
    ism = text1.text()
    parol = text2.text()
    email = text3.text()
    nomer = text4.text()

    if ism == "" or parol == "" or email == "" or nomer == "":
        QMessageBox.warning(oyna, "Xatolik", "Hamma joyni toldiring")
    else:
        QMessageBox.information(oyna, "Tayyor", "Royxatdan otildi")


button = QPushButton("Register", oyna)
button.setGeometry(208, 408, 346, 52)

button.setStyleSheet("""
    QPushButton {
        background-color: #35a853;
        color: white;
        border: none;
        border-radius: 6px;
        font-size: 18px;
        font-weight: bold;
    }

    QPushButton:hover {
        background-color: #2d9146;
        color: white;
    }

    QPushButton:pressed {
        background-color: #247638;
        color: white;
    }
""")

button.clicked.connect(register)

oyna.show()
sys.exit(app.exec_())
