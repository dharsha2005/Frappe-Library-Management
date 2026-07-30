import frappe
from frappe.model.document import Document


class LibraryMember(Document):

    def validate(self):
        if not self.first_name:
            frappe.throw("First Name is required.")

        if not self.last_name:
            frappe.throw("Last Name is required.")

        if not self.email_address:
            frappe.throw("Email Address is required.")

        mobile = self.phone.strip() if self.phone else ""

        if len(mobile) != 10 or not mobile.isdigit():
            frappe.throw("Phone number must contain exactly 10 digits.")
		

    def before_save(self):
        self.full_name = " ".join(
            name.strip() for name in (self.first_name, self.last_name) if name and name.strip()
        )

    _DOCTYPE_NAME = "Library Member"
