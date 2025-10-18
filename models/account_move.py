from odoo import models, api, _

class AccountMove(models.Model):
    _inherit = "account.move"


    @api.onchange('invoice_date', 'highest_name', 'company_id')
    def _onchange_invoice_date(self):
        if self.invoice_date:
            print("Due date auto assignment disabled.")
            # if not self.invoice_payment_term_id and (not self.invoice_date_due or self.invoice_date_due < self.invoice_date):
            #     self.invoice_date_due = self.invoice_date

            # accounting_date = self.invoice_date
            # if not self.is_sale_document(include_receipts=True):
            #     accounting_date = self._get_accounting_date(self.invoice_date, self._affect_tax_report())
            # if accounting_date != self.date:
            #     self.date = accounting_date
            #     self._onchange_currency()
            # else:
            #     self._onchange_recompute_dynamic_lines()