import unittest
from functions import greeting_by_name, get_symbol_position, merge


class TestFunctions(unittest.TestCase):

    def test_greeting_by_name(self):
        self.assertEqual(greeting_by_name("Andrii"), "Hello Andrii!")

    def test_get_symbol_position_incorrect(self):
        self.assertEqual(
            get_symbol_position("hello", "he"),
            "Error! Symbol can be string with only one letter"
        )

    def test_get_symbol_position_success(self):
        self.assertEqual(get_symbol_position("hello", "e"), 2)

    def test_get_symbol_position_not_found(self):
        self.assertEqual(get_symbol_position("hello", "z"), "Not found")

    def test_merge_dict1_immutability(self):
        dict1 = {"a": 1}
        dict2 = {"b": 2}
        merge(dict1, dict2)
        self.assertEqual(dict1, {"a": 1})

    def test_merge_dict2_immutability(self):
        dict1 = {"a": 1}
        dict2 = {"b": 2}
        merge(dict1, dict2)
        self.assertEqual(dict2, {"b": 2})

    def test_merge_result(self):
        dict1 = {"a": 1}
        dict2 = {"b": 2}
        self.assertEqual(merge(dict1, dict2), {"a": 1, "b": 2})


if __name__ == "__main__":
    unittest.main()
