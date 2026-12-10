# Тексты бота на двух языках: ru – русский, uz – узбекский (латиница)
TEXTS = {
    "ru": {
        "welcome": "Здравствуйте! Я бот поддержки TexnoMarket.",
        "unknown": "Не понял запрос. Выберите пункт меню.",
        "btn_order": "Заказ",
        "btn_stock": "Наличие",
        "btn_return": "Возврат",
        "btn_operator": "Оператор",
        "btn_lang": "Язык",
    },
    "uz": {
        "welcome": "Assalomu alaykum! Men TexnoMarket yordamchi botiman.",
        "unknown": "So'rov tushunarsiz. Menyudan tanlang.",
        "btn_order": "Buyurtma",
        "btn_stock": "Mavjudlik",
        "btn_return": "Qaytarish",
        "btn_operator": "Operator",
        "btn_lang": "Til",
    },
}
DEFAULT_LANG = "ru"


def t(lang, key):
    """Текст по ключу; если языка нет, берётся русский."""
    return TEXTS.get(lang, TEXTS[DEFAULT_LANG])[key]
