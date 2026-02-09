import frappe
from frappe.www.login import get_context as _frappe_login_context


no_cache = True


def get_context(context):
	"""Delegate to Frappe's standard login context.

	By placing this module at ehn.www.login, Frappe's TemplatePage resolver
	(which iterates installed apps in reverse order) picks up the EHN
	template (ehn/www/login.html) while keeping all core login behaviour.
	"""
	return _frappe_login_context(context)

