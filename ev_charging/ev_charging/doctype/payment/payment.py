# Copyright (c) 2026, chenna kesava and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Payment(Document):
    def validate(self):
        if self.amount <= 0:
            frappe.throw("Amount must be greater than zero.")
