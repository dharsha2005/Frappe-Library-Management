# Copyright (c) 2026, Dharshan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LibrarySettings(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		loan_period: DF.Int
		maximum_number_of_issued_articles: DF.Int
	# end: auto-generated types

	def validate(self):
		if not self.loan_period or self.loan_period <= 0:
			frappe.throw("Loan Period must be greater than zero.")

		if not self.maximum_number_of_issued_articles or self.maximum_number_of_issued_articles <= 0:
			frappe.throw("Maximum number of issued articles must be greater than zero.")

	_DOCTYPE_NAME = "Library Settings"
