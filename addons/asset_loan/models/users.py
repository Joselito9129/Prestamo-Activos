from odoo import models, fields

class ResUsers(models.Model):
    _inherit = "res.users"

    active_loan_count = fields.Integer(
        string="Prestamos activos",
        compute="_compute_active_loan_count"
    )

    def _compute_active_loan_count(self):
        Loan = self.env["asset.loan"]
        for user in self:
            user.active_loan_count = Loan.search_count([
                ("employee_id", "=", user.id),
                ("state", "=", "loaned"),
            ])