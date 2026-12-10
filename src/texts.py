# Тексты бота на двух языках: ru – русский, uz – узбекский (латиница)
TEXTS = {
    "ru": {
        "welcome": "Здравствуйте! Я бот поддержки TexnoMarket.",
        "unknown": "Не понял запрос. Выберите пункт меню.",
    },
    "uz": {
        "welcome": "Assalomu alaykum! Men TexnoMarket yordamchi botiman.",
        "unknown": "So'rov tushunarsiz. Menyudan tanlang.",
    },
}
DEFAULT_LANG = "ru"


def t(lang, key):
    """Текст по ключу; если языка нет, берётся русский."""
    return TEXTS.get(lang, TEXTS[DEFAULT_LANG])[key]
