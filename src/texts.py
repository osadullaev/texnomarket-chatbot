# Тексты бота на двух языках: ru – русский, uz – узбекский (латиница)
TEXTS = {
    "ru": {
        "welcome": "Здравствуйте! Я бот поддержки TexnoMarket.",
        "unknown": "Не понял запрос. Выберите пункт меню.",
        "choose_lang": "Выберите язык / Tilni tanlang",
        "lang_saved": "Язык сохранён: русский.",
        "btn_order": "Заказ",
        "btn_stock": "Наличие",
        "btn_return": "Возврат",
        "btn_operator": "Оператор",
        "btn_lang": "Язык",
    },
    "uz": {
        "welcome": "Assalomu alaykum! Men TexnoMarket yordamchi botiman.",
        "unknown": "So'rov tushunarsiz. Menyudan tanlang.",
        "choose_lang": "Tilni tanlang / Выберите язык",
        "lang_saved": "Til saqlandi: o'zbekcha.",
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
