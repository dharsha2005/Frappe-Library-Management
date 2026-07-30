import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryTransaction(Document):
    def validate(self):
        """Validate a transaction before it is saved or submitted."""
        if not self.article:
            frappe.throw("Article is required")

        if not self.library_member:
            frappe.throw("Library Member is required")

        if not self.date:
            frappe.throw("Transaction Date is required")

        if self.type == "Issue":
            self.validate_issue()
        elif self.type == "Return":
            self.validate_return()

        else:
            frappe.throw("Transaction Type must be either Issue or Return")

    def on_submit(self):
        """Update the article only after a valid transaction is submitted."""
        article = frappe.get_doc("Article", self.article)

        if self.type == "Issue":
            article.status = "Issued"
        else:
            # "Assigned" is the available status defined on the Article doctype.
            article.status = "Assigned"

        article.save()

    def validate_issue(self):
        self.validate_membership()
        article = frappe.get_doc("Article", self.article)
        # article cannot be issued if it is already issued
        if article.status == "Issued":
            frappe.throw("Article is already issued by another member")

    def validate_return(self):
        article = frappe.get_doc("Article", self.article)
        # article cannot be returned if it is not issued first
        if article.status != "Issued":
            frappe.throw("Article cannot be returned without being issued first")

    def validate_membership(self):
        # check if a valid membership exists for this library member
        valid_membership = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "from_date": ("<=", self.date),
                "to_date": (">=", self.date),
            },
        )
        if not valid_membership:
            frappe.throw("The member does not have a valid membership")
