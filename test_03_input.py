import pytest
from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database


def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)

    tab = InputTab()
    tab.type.setCurrentText('азотные')
    tab.year.setText('2024')
    tab.area.setText('100')
    tab.norm.setText('120')
    tab.increase.setText('10')
    tab.save()

    records = database.session.query(database.Record).all()
    assert len(records) == 1
    assert records[0].type == 'азотные'
    assert records[0].year == 2024
    assert records[0].need == pytest.approx(13200)
    assert records[0].cost == pytest.approx(594000)   # 13200 × 45
