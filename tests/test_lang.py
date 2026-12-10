import unittest
from lang import LangStore, need_choose, on_lang_command


class TestLang(unittest.TestCase):
    def setUp(self):
        self.store = LangStore()

    def test_first_visit(self):
        self.assertTrue(need_choose(self.store, 101))

    def test_save_uz(self):
        self.assertEqual(self.store.set(101, "uz"), "Til saqlandi: o'zbekcha.")
        self.assertFalse(need_choose(self.store, 101))

    def test_change(self):
        self.store.set(101, "uz")
        self.store.set(101, "ru")
        self.assertEqual(self.store.get(101), "ru")

    def test_wrong_lang(self):
        with self.assertRaises(ValueError):
            self.store.set(101, "en")

    def test_lang_command(self):
        self.assertEqual(on_lang_command()["keyboard"], [["Русский", "O'zbekcha"]])
