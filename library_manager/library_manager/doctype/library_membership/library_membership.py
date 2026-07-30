import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus
from frappe.utils import add_days, cint


class LibraryMembership(Document):

    def validate(self):
        self.set_to_date()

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

    def set_to_date(self):
        if not self.from_date:
            return

        loan_period = cint(frappe.db.get_single_value("Library Settings", "loan_period"))
        if loan_period <= 0:
            frappe.throw("Set a Loan Period greater than zero in Library Settings.")

        self.to_date = add_days(self.from_date, loan_period)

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


@frappe.whitelist()
def get_to_date(from_date):
    """Return the membership end date calculated from Library Settings."""
    if not from_date:
        return None

    loan_period = cint(frappe.db.get_single_value("Library Settings", "loan_period"))
    if loan_period <= 0:
        frappe.throw("Set a Loan Period greater than zero in Library Settings.")

    return add_days(from_date, loan_period)
