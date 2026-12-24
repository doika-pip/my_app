# Загрузка библиотек
import csv
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QLineEdit, QPushButton, QLabel, QMessageBox,
                             QFileDialog)
# стандартные виджеты PyQt5 + QFileDialog для экспорта
from database import session, Record, FERTILIZERS, NORMS, PRICES


# session — общая сессия БД; Record — модель записи; справочники

class InputTab(QWidget):  # вкладка 1 — ввод данных
    def __init__(self):  # конструктор вкладки
        super().__init__()  # инициализация родителя QWidget
        lay = QVBoxLayout(self)  # вертикальная компоновка

        # --- поля ввода ---
        self.type = QComboBox()
        self.type.addItems(FERTILIZERS)
        self.type.currentTextChanged.connect(self._set_norm)  # при смене типа меняем норму
        self.area = QLineEdit();
        self.area.setPlaceholderText('Площадь, га')
        self.norm = QLineEdit();
        self.norm.setPlaceholderText('Норма, кг/га')
        self.increase = QLineEdit();
        self.increase.setPlaceholderText('Прирост, %')
        self.year = QLineEdit();
        self.year.setPlaceholderText('Год')

        self.need_lbl = QLabel('Потребность: —')  # метка результата
        self.cost_lbl = QLabel('Стоимость: —')  # метка результата

        # строки «подпись + поле»
        for lbl, w in [('Тип удобрения:', self.type), ('Площадь:', self.area),
                       ('Норма:', self.norm), ('Прирост (%):', self.increase),
                       ('Год:', self.year)]:
            row = QHBoxLayout()
            row.addWidget(QLabel(lbl))
            row.addWidget(w)  # подпись + поле в строку
            lay.addLayout(row)  # строку — в форму

        # кнопки
        b1 = QPushButton('Общая потребность');
        b1.clicked.connect(self.calc_need)
        b2 = QPushButton('Стоимость удобрений');
        b2.clicked.connect(self.calc_cost)
        b3 = QPushButton('Сохранить в БД');
        b3.clicked.connect(self.save)
        b4 = QPushButton('Экспорт в CSV');
        b4.clicked.connect(self.export)

        for w in (self.need_lbl, self.cost_lbl, b1, b2, b3, b4):
            lay.addWidget(w)  # добавить в форму
        lay.addStretch()  # прижать форму кверху

        self._set_norm(FERTILIZERS[0])  # ставим первую норму по умолчанию

    def _set_norm(self, name):  # подставить норму из справочника
        self.norm.setText(str(NORMS[name]))

    def _need(self):  # потребность = площадь × норма × (1 + прирост/100)
        try:
            return float(self.area.text()) * float(self.norm.text()) * \
                (1 + float(self.increase.text()) / 100)
        except ValueError:  # некорректный ввод
            return None

    def calc_need(self):  # кнопка «Общая потребность»
        n = self._need()
        if n is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните числовые поля')
        else:
            self.need_lbl.setText(f'Потребность: {n:.2f}')

    def calc_cost(self):  # кнопка «Стоимость удобрений»
        n = self._need()
        if n is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните числовые поля')
            return
        price = PRICES[self.type.currentText()]
        self.cost_lbl.setText(f'Стоимость: {n * price:.2f}')

    def save(self):  # кнопка «Сохранить»
        n = self._need()
        if n is None or not self.year.text().isdigit():
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')
            return
        price = PRICES[self.type.currentText()]
        session.add(Record(type=self.type.currentText(), year=int(self.year.text()),
                           area=float(self.area.text()), norm=float(self.norm.text()),
                           increase=float(self.increase.text()), need=n, cost=n * price))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')

        self.need_lbl.setText('Потребность: —')  # сброс метки
        for e in (self.year, self.area, self.increase): e.clear()  # очистить поля

    def export(self):  # доп. элемент: экспорт в CSV
        n = self._need()
        if n is None:
            QMessageBox.warning(self, 'Ошибка', 'Сначала выполните расчёт')
            return
        path, _ = QFileDialog.getSaveFileName(self, 'Экспорт', 'result.csv', '*.csv')
        if not path:
            return
        price = PRICES[self.type.currentText()]
        with open(path, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f, delimiter=';')
            w.writerow(['Тип', 'Год', 'Площадь', 'Норма', 'Прирост', 'Потребность', 'Стоимость'])
            w.writerow([self.type.currentText(), self.year.text(), self.area.text(),
                        self.norm.text(), self.increase.text(), f'{n:.2f}', f'{n * price:.2f}'])
        QMessageBox.information(self, 'Готово', 'Файл сохранён')