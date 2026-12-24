import pytest
from input_tab import InputTab


def test_need_formula():
    tab = InputTab()
    tab.area.setText('100')
    tab.norm.setText('120')
    tab.increase.setText('10')
    assert tab._need() == pytest.approx(13200)      # 100 × 120 × (1 + 10/100)
