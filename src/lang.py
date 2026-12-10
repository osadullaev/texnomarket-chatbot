# Выбор и смена языка (US-01)
from texts import t

SUPPORTED = ("ru", "uz")


class LangStore:
    """Хранит язык каждого пользователя (в боте – таблица users в PostgreSQL)."""

    def __init__(self):
        self._data = {}

    def get(self, user_id):
        return self._data.get(user_id)

    def set(self, user_id, lang):
        if lang not in SUPPORTED:
            raise ValueError("язык не поддерживается: " + lang)
        self._data[user_id] = lang
        return t(lang, "lang_saved")


def need_choose(store, user_id):
    """При первом входе язык ещё не выбран – бот показывает кнопки языка."""
    return store.get(user_id) is None


def on_lang_command():
    """Команда /lang: две кнопки для смены языка."""
    return {"text": t("ru", "choose_lang"), "keyboard": [["Русский", "O'zbekcha"]]}
