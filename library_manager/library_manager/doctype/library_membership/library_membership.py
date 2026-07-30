import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryMembership(Document):

    def validate(self):
        # Library Member
        if not self.library_member:
            frappe.throw("Please select a Library Member.")

        # Full Name
        if not self.full_name:
            frappe.throw("Full Name is required.")

        # From Date
        if not self.from_date:
            frappe.throw("From Date is required.")

        # To Date
        if not self.to_date:
            frappe.throw("To Date is required.")

        # Date validation
        if self.to_date <= self.from_date:
            frappe.throw("To Date must be greater than From Date.")

    def before_submit(self):
        # Payment validation
        if not self.paid:
            frappe.throw("Membership cannot be submitted until payment is completed.")

        # Check active membership
        exists = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "to_date": (">", self.from_date),
                "name": ("!=", self.name),
            },
        )

        if exists:
            frappe.throw("This member already has an active membership.")