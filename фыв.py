from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel

class ConverterService:
    def to_binary(self, number):
        return bin(number)[2:]


class BinaryConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.converter = ConverterService()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Конвертер в двоичную систему")
        layout = QVBoxLayout()

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите целое число")
        layout.addWidget(self.input_field)

        self.convert_button = QPushButton("Преобразовать в двоичную")
        self.convert_button.clicked.connect(self.convert)
        layout.addWidget(self.convert_button)

        self.result_label = QLabel("Введите число")
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def convert(self):
        input_text = self.input_field.text()

        if not input_text:
            self.result_label.setText("Введите число")
            return

        try:
            number = int(input_text)
        except ValueError:
            self.result_label.setText("ОШИБКА")
            return

        binary_result = self.converter.to_binary(number)
        self.result_label.setText(f"Двоичное: {binary_result}")


if __name__ == "__main__":
    app = QApplication([])
    window = BinaryConverterApp()
    window.show()
    app.exec()