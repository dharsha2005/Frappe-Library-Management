// Copyright (c) 2026, Dharshan and contributors
// For license information, please see license.txt

frappe.ui.form.on("Library Membership", {
 	before_save(frm) {
        frappe.msgprint("Before Save Triggered");
 	},
 });
