// Copyright (c) 2026, Dharshan and contributors
// For license information, please see license.txt

frappe.ui.form.on("Library Membership", {
	from_date(frm) {
		if (!frm.doc.from_date) {
			return;
		}

		frappe.call({
			method:
				"library_manager.library_manager.doctype.library_membership.library_membership.get_to_date",
			args: { from_date: frm.doc.from_date },
			callback: (response) => {
				if (response.message) {
					frm.set_value("to_date", response.message);
				}
			},
		});
	},
});
