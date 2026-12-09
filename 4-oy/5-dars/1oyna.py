import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("About me")
oyna.resize(500,400)

label = QLabel("Men 18 yoshdaman", oyna)
label.move(200,200)

oyna.show()
sys.exit(app.exec_())