import frappe


def execute():
	frappe.reload_doctype("System Settings")
	settings = frappe.get_doc("System Settings")
	settings.db_set("app_name", "FynqERP", commit=True)
	frappe.db.set_single_value("Website Settings", "app_name", "FynqERP")
