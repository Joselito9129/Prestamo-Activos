from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import ValidationError

class AssetLoan(models.Model):
    _name = "asset.loan"
    _description = "Asset Loan"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(
        string="Codigo Prestamo",
        required=True,
        copy=False,
        readonly=True,
        default="New"
    )

    employee_id = fields.Many2one(
        "res.users",
        string="Empleado",
        required=True,
        tracking=True
    )

    asset_name = fields.Char(
        string="Activo",
        required=True,
        tracking=True
    )

    loan_date = fields.Date(
        string="Fecha Prestamo",
        default=fields.Date.today,
        required=True,
        tracking=True
    )

    signature = fields.Binary(
        string="Firma",
        required=True
    )

    state = fields.Selection(
        [
            ("draft", "Borrador"),
            ("loaned", "Prestado"),
            ("returned", "Retornado")
        ],
        default="draft",
        string="Estado",
        tracking=True
    )

    def action_loan(self):
        for record in self:
            if not record.signature:
                raise ValidationError("La firma del empleado es obligatoria para realizar el prestao.")
            if not record.employee_id:
                raise ValidationError("Debe seleccionar un empleado.")
            record.state = "loaned"
            record.activity_schedule(
                "mail.mail_activity_data_todo",
                date_deadline=fields.Date.today() + timedelta(days=7),
                summary="Devolución de activo",
                note=f"Recordatorio: devolver activo '{record.asset_name}' (Préstamo {record.name}).",
                user_id=record.employee_id.id,
            )

    def action_return(self):
        for record in self:
            record.state = "returned"
            record.activity_unlink(["mail.mail_activity_data_todo"])

    def write(self, vals):
        protected = {"employee_id", "asset_name", "loan_date", "signature"}
        if protected.intersection(vals.keys()):
            for rec in self:
                if rec.state != "draft":
                    raise ValidationError("Solo puede editar los prestamos en estado borrador.")
        return super().write(vals)

    @api.model
    def create(self, vals):
        if vals.get("name", "New") == "New":
            vals["name"] = self.env["ir.sequence"].next_by_code("asset.loan") or "New"
        return super().create(vals)