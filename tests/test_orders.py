import unittest
from orders import validate_order_number, normalize_phone, check_return, OrderStatusService


class OrdersApiStub:
    """Заглушка API заказов TexnoMarket."""
    def __init__(self):
        self.calls = 0
        self.data = {"10452": {"phone": "+998901234567", "status": "передан курьеру"}}

    def find(self, order_no):
        self.calls += 1
        return self.data.get(order_no)


class TestOrderNumber(unittest.TestCase):          # чёрный ящик
    def test_bb01_valid_5(self):   self.assertTrue(validate_order_number("10452"))
    def test_bb02_valid_7(self):   self.assertTrue(validate_order_number("1045200"))
    def test_bb03_short_4(self):   self.assertFalse(validate_order_number("1045"))
    def test_bb04_long_8(self):    self.assertFalse(validate_order_number("10452000"))
    def test_bb05_letters(self):   self.assertFalse(validate_order_number("10a52"))
    def test_bb06_empty(self):     self.assertFalse(validate_order_number(""))


class TestPhone(unittest.TestCase):
    def test_bb07_full(self):      self.assertEqual(normalize_phone("+998 90 123 45 67"), "+998901234567")
    def test_bb08_9digits(self):   self.assertEqual(normalize_phone("90-123-45-67"), "+998901234567")
    def test_bb09_8digits(self):   self.assertIsNone(normalize_phone("90 123 45 6"))
    def test_bb10_foreign(self):   self.assertIsNone(normalize_phone("+7 901 234 56 78"))


class TestCheckReturn(unittest.TestCase):          # белый ящик, базисные пути
    def test_p1_not_delivered(self):
        self.assertEqual(check_return("in_transit", 1, "телевизор", False), "отказ: заказ не доставлен")
    def test_p2_non_returnable(self):
        self.assertEqual(check_return("delivered", 3, "наушники", False), "отказ: товар не подлежит возврату")
    def test_p3_non_returnable_defect(self):
        self.assertEqual(check_return("delivered", 3, "наушники", True), "заявка принята")
    def test_p4_defect_expired(self):
        self.assertEqual(check_return("delivered", 16, "телевизор", True), "отказ: срок возврата истёк")
    def test_p5_normal_expired(self):
        self.assertEqual(check_return("delivered", 11, "телевизор", False), "отказ: срок возврата истёк")
    def test_p6_normal_ok(self):
        self.assertEqual(check_return("delivered", 5, "телевизор", False), "заявка принята")
    def test_bb11_boundary_10(self):
        self.assertEqual(check_return("delivered", 10, "телевизор", False), "заявка принята")
    def test_bb12_boundary_15_defect(self):
        self.assertEqual(check_return("delivered", 15, "телевизор", True), "заявка принята")


class TestOrderStatusService(unittest.TestCase):   # компонент с заглушкой
    def setUp(self):
        self.api = OrdersApiStub()
        self.service = OrderStatusService(self.api)

    def test_it01_found(self):
        self.assertEqual(self.service.get_status("10452", "90 123 45 67"), "передан курьеру")
    def test_it02_wrong_phone(self):
        self.assertEqual(self.service.get_status("10452", "+998 93 000 00 00"), "заказ не найден")
    def test_it03_bad_number_no_api_call(self):
        self.assertEqual(self.service.get_status("12", "+998 90 123 45 67"), "неверный номер")
        self.assertEqual(self.api.calls, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
