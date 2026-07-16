from odoo import api, fields, models
from odoo.exceptions import ValidationError


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'

    name = fields.Char(string='Title', required=True)
    author = fields.Char()
    pages = fields.Integer(default=100)
    price = fields.Float(default=0.0)
    discount_percent = fields.Float(string='Discount (%)', default=0.0)
    price_discounted = fields.Float(
        string='Discounted Price',
        compute='_compute_price_discounted', store=True)

    @api.depends('price', 'discount_percent')
    def _compute_price_discounted(self):
        for book in self:
            book.price_discounted = book.price * (
                1 - book.discount_percent / 100.0)

    @api.constrains('pages')
    def _check_pages(self):
        for book in self:
            if book.pages <= 0:
                raise ValidationError('A book must have at least one page.')

    @api.constrains('discount_percent')
    def _check_discount(self):
        for book in self:
            if not 0.0 <= book.discount_percent <= 100.0:
                raise ValidationError('Discount must be between 0 and 100.')
