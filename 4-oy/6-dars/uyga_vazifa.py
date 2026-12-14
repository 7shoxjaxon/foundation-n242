import sys
import json

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QRadioButton, QHBoxLayout, QPushButton, QFormLayout, QComboBox, QSpinBox, QMessageBox



class Valuta(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Valuta")
        self.setStyleSheet("font-size:15")
        self.namber = QLineEdit(self)

        self.ogir = QPushButton('Ogir', self)
        self.ogir.clicked.connect(self.javob)

        self.kurslar = QComboBox(self)
        with open("rates.json", "r", encoding="utf-8") as file:
            valyutalar = json.load(file)["valyutalar"]

        self.kurslar.addItems([
            f'{valyuta["kod"]} - {valyuta["nomi"]}'
            for valyuta in valyutalar
        ])
        layout = QFormLayout()
        layout.addRow("Som miqdorini kiriting:", self.namber)
        layout.addRow("Valutani tanlang:", self.kurslar)
        layout.addRow(self.ogir)
        self.setLayout(layout)

    def javob(self):
        try:
            som = float(self.namber.text())
        except ValueError:
            QMessageBox.warning(
                self,
                "Xatolik",
                "So'm miqdorini raqam bilan kiriting."
            )
            return

        with open("rates.json", "r", encoding="utf-8") as file:
            valyutalar = json.load(file)["valyutalar"]

        kod = self.kurslar.currentText().split(" - ", 1)[0]
        valyuta = next(
            (item for item in valyutalar if item["kod"] == kod),
            None
        )

        if valyuta is None:
            QMessageBox.warning(self, "Xatolik", "Valyuta tanlanmadi.")
            return

        natija = som / valyuta["kurs"]
        QMessageBox.information(
            self,
            "Natija",
            f"{som:.2f} so'm = {natija:.2f} {kod}"
        )





app = QApplication(sys.argv)
oyna = Valuta()
oyna.show()
sys.exit(app.exec_())
