from input_tab import InputTab


def test_calc_need_shows_result_in_label():
    tab = InputTab()
    tab.area.setText('100')
    tab.norm.setText('120')
    tab.increase.setText('10')

    tab.calc_need()

    assert '13200.00' in tab.need_lbl.text()


def test_calc_cost_shows_result_in_label():
    tab = InputTab()
    tab.type.setCurrentText('азотные')
    tab.area.setText('100')
    tab.norm.setText('120')
    tab.increase.setText('10')

    tab.calc_cost()

    assert '594000.00' in tab.cost_lbl.text()
