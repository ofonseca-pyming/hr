# copyright 2013 Savoir-faire Linux (<http://www.savoirfairelinux.com>)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class HrEmployee(models.Model):
    """Enhance employees with internal phone numbers."""

    _inherit = "hr.employee"

    internal_number = fields.Char(help="Internal phone number.")
    short_number = fields.Char(help="Short phone number.")
