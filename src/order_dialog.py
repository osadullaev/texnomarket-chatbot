# Паттерн «Состояние»: диалог «Узнать статус заказа» в чат-боте TexnoMarket
ORDERS = {"10452": ("+998901234567", "передан курьеру, доставка сегодня до 18:00")}


class State:
    def handle(self, dialog, text):
        raise NotImplementedError


class MenuState(State):
    def handle(self, dialog, text):
        if text == "Заказ":
            dialog.state = WaitOrderNumber()
            return "Введите номер заказа (5–7 цифр)"
        return "Выберите пункт меню"


class WaitOrderNumber(State):
    def handle(self, dialog, text):
        if text == "Отмена":
            dialog.state = MenuState()
            return "Главное меню"
        if not (text.isdigit() and 5 <= len(text) <= 7):
            return "Номер должен состоять из 5–7 цифр"
        dialog.order_no = text
        dialog.state = WaitPhone()
        return "Введите телефон, указанный в заказе"


class WaitPhone(State):
    def handle(self, dialog, text):
        phone = text.replace(" ", "")
        order = ORDERS.get(dialog.order_no)
        dialog.state = MenuState()
        if order and order[0] == phone:
            return f"Заказ {dialog.order_no}: {order[1]}"
        return f"Заказ {dialog.order_no} с этим телефоном не найден"


class Dialog:
    def __init__(self):
        self.state = MenuState()
        self.order_no = None

    def receive(self, text):
        before = type(self.state).__name__
        answer = self.state.handle(self, text)
        print(f"[{before:16}] клиент: {text:20} бот: {answer}")


if __name__ == "__main__":
    d = Dialog()
    for msg in ["Заказ", "12", "10452", "+998 90 123 45 67",
                "Заказ", "10425", "+998 90 123 45 67", "Заказ", "Отмена"]:
        d.receive(msg)
