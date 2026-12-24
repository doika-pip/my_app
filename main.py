# Загрузка библиотек
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel
from PyQt5.QtCore import Qt
from input_tab import InputTab
from chart_tab import ChartTab


class MainWindow(QMainWindow):                   # главное окно
    def __init__(self):                          # конструктор окна
        super().__init__()                       # инициализация родителя QMainWindow
        self.setWindowTitle('Расчёт эффективности удобрений')
        self.resize(800, 600)                    # стартовый размер окна
        tabs = QTabWidget()                      # контейнер-«блокнот» с вкладками
        tabs.addTab(InputTab(), 'Ввод данных')   # вкладка 1
        tabs.addTab(ChartTab(), 'Диаграмма')     # вкладка 2
        self.setCentralWidget(tabs)              # центральный виджет окна
        self.name_label = QLabel("Разработчик: Щеблыкин Д. И.")
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)


if __name__ == '__main__':                       # запуск только при прямом вызове файла
    app = QApplication(sys.argv)                 # объект-приложение Qt
    w = MainWindow()                             # экземпляр главного окна
    w.show()                                     # показать окно
    sys.exit(app.exec_())                        # цикл событий