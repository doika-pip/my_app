# Загрузка библиотек
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QPushButton, QLabel)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record, FERTILIZERS


class ChartTab(QWidget):                   # вкладка 2 — фильтры и диаграмма
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        flt = QHBoxLayout()
        self.f_type = QComboBox()
        self.f_type.addItem('Все')
        self.f_type.addItems(FERTILIZERS)
        self.f_year = QComboBox()
        self._reload_years()
        btn = QPushButton('Показать диаграмму')
        btn.clicked.connect(self.draw)
        for w in (QLabel('Тип:'), self.f_type,
                  QLabel('Год:'), self.f_year, btn): flt.addWidget(w)
        lay.addLayout(flt)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)

        # события мыши
        self.canvas.mpl_connect('button_press_event', self.on_click)   # клик по столбцу
        self.canvas.mpl_connect('motion_notify_event', self.on_move)   # курсор-«рука»

    def _reload_years(self):               # обновить список годов из БД
        years = sorted({r.year for r in session.query(Record).all()})
        self.f_year.clear(); self.f_year.addItem('Все')
        for y in years: self.f_year.addItem(str(y))

    def draw(self):                        # построить диаграмму по фильтрам
        self._reload_years()
        q = session.query(Record)
        if self.f_type.currentText() != 'Все':
            q = q.filter(Record.type == self.f_type.currentText())
        if self.f_year.currentText() != 'Все':
            q = q.filter(Record.year == int(self.f_year.currentText()))
        rows = q.order_by(Record.year, Record.type).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            labels = [f'{r.type}\n{r.year}' for r in rows]
            vals   = [r.cost for r in rows]
            bars = ax.bar(range(len(vals)), vals, color='#4a90d9')
            ax.set_xticks(range(len(labels)))
            ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8)
            ax.set_ylabel('Стоимость, руб')
            ax.set_title('Стоимость удобрений')
            ax.grid(axis='y', alpha=0.3)
            self._bars, self._rows = bars, rows  # сохранить для кликов
        self.canvas.draw()

    def on_click(self, event):             # клик по столбцу — данные в заголовок
        if event.inaxes and hasattr(self, '_bars'):
            for bar, row in zip(self._bars, self._rows):
                if bar.contains(event)[0]:
                    self.window().setWindowTitle(
                        f'{row.type} {row.year}: {row.cost:.2f} руб')
                    break

    def on_move(self, event):              # курсор-«рука» над столбцом
        if event.inaxes and hasattr(self, '_bars'):
            over = any(bar.contains(event)[0] for bar in self._bars)
            self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)