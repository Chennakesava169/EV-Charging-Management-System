# Copyright (c) 2026, chenna kesava and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Booking(Document):
    def validate(self):
        if self.start_time and self.end_time:
            if self.start_time >= self.end_time:
                frappe.throw("End Time must be greater than Start Time.")
