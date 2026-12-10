# Главное меню бота (US-12)
from texts import t

MENU_KEYS = ["btn_order", "btn_stock", "btn_return", "btn_operator", "btn_lang"]


def main_menu(lang):
    """Кнопки главного меню на языке пользователя, по две в ряд."""
    names = [t(lang, k) for k in MENU_KEYS]
    return [names[i:i + 2] for i in range(0, len(names), 2)]


def on_start(lang):
    """Ответ на команду /start: приветствие и меню."""
    return {"text": t(lang, "welcome"), "keyboard": main_menu(lang)}
