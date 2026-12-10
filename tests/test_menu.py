import unittest
from menu import main_menu, on_start


class TestMenu(unittest.TestCase):
    def test_ru_buttons(self):
        flat = sum(main_menu("ru"), [])
        self.assertEqual(flat, ["Заказ", "Наличие", "Возврат", "Оператор", "Язык"])

    def test_uz_buttons(self):
        self.assertEqual(main_menu("uz")[0], ["Buyurtma", "Mavjudlik"])

    def test_two_in_row(self):
        self.assertEqual([len(r) for r in main_menu("ru")], [2, 2, 1])

    def test_start(self):
        ans = on_start("ru")
        self.assertIn("TexnoMarket", ans["text"])
        self.assertEqual(len(ans["keyboard"]), 3)
