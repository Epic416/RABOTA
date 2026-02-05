import sys
import random
import string
from PyQt6.QtWidgets import QApplication, QDialog, QMessageBox
from PyQt6.QtGui import QClipboard
from PyQt6 import uic

class PasswordGeneratorDialog(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("untitled.ui", self)
        self.Gen.clicked.connect(self.generate_password)
        self.Copy.clicked.connect(self.copy_to_clipboard)
        self.SmallLetters.stateChanged.connect(self.update_warning_visibility)
        self.BigLetters.stateChanged.connect(self.update_warning_visibility)
        self.Numbers.stateChanged.connect(self.update_warning_visibility)
        self.Symbols.stateChanged.connect(self.update_warning_visibility)
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.PasswordLengthInput.setPlainText("12")
        self.update_warning_visibility()
    def update_warning_visibility(self):
        any_checked = (self.SmallLetters.isChecked() or
                       self.BigLetters.isChecked() or
                       self.Numbers.isChecked() or
                       self.Symbols.isChecked())
        self.ChooseLeastOne.setVisible(not any_checked)
    def validate_input(self):
        try:
            length_text = self.PasswordLengthInput.toPlainText().strip()
            if not length_text:
                return False, "Введите длину пароля"
            length = int(length_text)
            if length <= 0:
                return False, "Длина пароля должна быть положительным числом"
            if length > 100:
                return False, "Длина пароля не должна превышать 100 символов"
            if (not self.SmallLetters.isChecked() and
                    not self.BigLetters.isChecked() and
                    not self.Numbers.isChecked() and
                    not self.Symbols.isChecked()):
                return False, "Выберите хотя бы один тип символов"
            return True, length
        except ValueError:
            return False, "Длина пароля должна быть числом"
    def generate_password(self):
        is_valid, result = self.validate_input()
        if not is_valid:
            self.PasswordResult.setPlainText("Ошибка")
            return
        length = result
        available_chars = ""
        if self.SmallLetters.isChecked():
            available_chars += self.lowercase
        if self.BigLetters.isChecked():
            available_chars += self.uppercase
        if self.Numbers.isChecked():
            available_chars += self.digits
        if self.Symbols.isChecked():
            available_chars += self.symbols
        password = ''.join(random.choice(available_chars) for _ in range(length))
        self.PasswordResult.setPlainText(password)
    def copy_to_clipboard(self):
        password = self.PasswordResult.toPlainText().strip()
        if not password or password == "Ошибка":
            self.PasswordResult.setPlainText("Ошибка")
            return
        clipboard = QApplication.clipboard()
        clipboard.setText(password)
def main():
    app = QApplication(sys.argv)
    window = PasswordGeneratorDialog()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()