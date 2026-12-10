# Тексты бота на двух языках: ru – русский, uz – узбекский (латиница)
TEXTS = {
    "ru": {
        "welcome": "Здравствуйте! Я бот поддержки TexnoMarket.",
        "unknown": "Не понял запрос. Выберите пункт меню.",
        "choose_lang": "Выберите язык / Tilni tanlang",
        "lang_saved": "Язык сохранён: русский.",
    },
    "uz": {
        "welcome": "Assalomu alaykum! Men TexnoMarket yordamchi botiman.",
        "unknown": "So'rov tushunarsiz. Menyudan tanlang.",
        "choose_lang": "Tilni tanlang / Выберите язык",
        "lang_saved": "Til saqlandi: o'zbekcha.",
    },
}
DEFAULT_LANG = "ru"


def t(lang, key):
    """Текст по ключу; если языка нет, берётся русский."""
    return TEXTS.get(lang, TEXTS[DEFAULT_LANG])[key]
