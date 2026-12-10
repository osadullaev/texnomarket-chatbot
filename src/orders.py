# Компоненты подсистемы «Заказы и возвраты» чат-бота TexnoMarket
NON_RETURNABLE = {"бытовая химия", "наушники", "уценённый товар"}


def validate_order_number(text):
    """Номер заказа: только цифры, длина от 5 до 7."""
    text = text.strip()
    return text.isdigit() and 5 <= len(text) <= 7


def normalize_phone(text):
    """Приводит телефон к виду +998XXXXXXXXX, иначе возвращает None."""
    digits = "".join(ch for ch in text if ch.isdigit())
    if len(digits) == 9:
        digits = "998" + digits
    if len(digits) == 12 and digits.startswith("998"):
        return "+" + digits
    return None


def check_return(status, days, category, is_defect):
    """Можно ли принять заявку на возврат."""
    if status != "delivered":
        return "отказ: заказ не доставлен"
    if category in NON_RETURNABLE and not is_defect:
        return "отказ: товар не подлежит возврату"
    limit = 15 if is_defect else 10
    if days > limit:
        return "отказ: срок возврата истёк"
    return "заявка принята"


class OrderStatusService:
    """Выдаёт статус заказа, обращаясь к API заказов магазина."""

    def __init__(self, api):
        self.api = api

    def get_status(self, order_no, phone):
        if not validate_order_number(order_no):
            return "неверный номер"
        phone = normalize_phone(phone)
        if phone is None:
            return "неверный телефон"
        order = self.api.find(order_no)
        if order is None or order["phone"] != phone:
            return "заказ не найден"
        return order["status"]
