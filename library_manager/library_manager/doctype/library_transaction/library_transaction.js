frappe.ui.form.on("Library Transaction", {
	before_save(frm) {
		const required_fields = ["article", "library_member", "type", "date"];
		const missing_fields = required_fields.filter((fieldname) => !frm.doc[fieldname]);

		if (missing_fields.length) {
			frappe.validated = false;
			frappe.msgprint(__("Please complete all transaction fields before saving."));
		}
	},
});
