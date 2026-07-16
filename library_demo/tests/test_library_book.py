from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase


class TestLibraryBook(TransactionCase):

    def test_discounted_price(self):
        book = self.env['library.book'].create({
            'name': 'Kobzar', 'price': 200.0, 'discount_percent': 25.0})
        self.assertEqual(book.price_discounted, 150.0)

    def test_discount_recompute(self):
        book = self.env['library.book'].create({
            'name': 'Test Book', 'price': 100.0})
        self.assertEqual(book.price_discounted, 100.0)
        book.discount_percent = 10.0
        self.assertEqual(book.price_discounted, 90.0)

    def test_pages_constraint(self):
        with self.assertRaises(ValidationError):
            self.env['library.book'].create({'name': 'Bad Book', 'pages': 0})

    def test_discount_bounds(self):
        with self.assertRaises(ValidationError):
            self.env['library.book'].create({
                'name': 'Too Cheap', 'discount_percent': 150.0})
