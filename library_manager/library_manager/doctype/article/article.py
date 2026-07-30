# Copyright (c) 2026, Dharshan and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Article(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		author: DF.Data | None
		description: DF.TextEditor | None
		image: DF.AttachImage | None
		isbn: DF.Data | None
		name1: DF.Data
		publisher: DF.Data | None
		status: DF.Literal["Issued", "Assigned"]
	# end: auto-generated types

	_DOCTYPE_NAME = "Article"
