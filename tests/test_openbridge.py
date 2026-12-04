import unittest
from openbridge import normalize

class NormalizeTests(unittest.TestCase):
    def test_nested_mapping(self):
        self.assertEqual(normalize({'user': {'id': 42}}, {'customer_id': 'user.id'}), {'customer_id': 42})

    def test_missing_field(self):
        with self.assertRaises(ValueError):
            normalize({}, {'id': 'user.id'})

    def test_preserve_null(self):
        self.assertEqual(normalize({'a': None}, {'b': 'a'}), {'b': None})

    def test_invalid_mapping(self):
        with self.assertRaises(ValueError):
            normalize({}, {'id': 1})
