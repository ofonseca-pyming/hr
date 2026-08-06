# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import new_test_user

from odoo.addons.base.tests.common import BaseCommon


class TestHrEmployeePhoneExtension(BaseCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.employee = cls.env["hr.employee"].create(
            {
                "name": "Test Employee",
                "internal_number": "1234",
                "short_number": "12",
            }
        )

    def test_phone_extensions_available_on_public_employee(self):
        public_employee = self.env["hr.employee.public"].browse(self.employee.id)
        self.assertEqual(public_employee.internal_number, "1234")
        self.assertEqual(public_employee.short_number, "12")
        self.assertTrue(public_employee._fields["internal_number"].readonly)
        self.assertTrue(public_employee._fields["short_number"].readonly)

    def test_phone_extensions_available_to_internal_user(self):
        user = new_test_user(self.env, login="employee-phone-extension-user")
        public_employee = (
            self.env["hr.employee.public"].with_user(user).browse(self.employee.id)
        )
        self.assertEqual(public_employee.internal_number, "1234")
        self.assertEqual(public_employee.short_number, "12")
