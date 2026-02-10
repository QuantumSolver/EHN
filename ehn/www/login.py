from frappe.www.login import get_context as _frappe_login_context


no_cache = True


def get_context(context):
	"""Delegate to Frappe's standard login context.

	By placing this module at ehn.www.login, Frappe's TemplatePage resolver
	(which iterates installed apps in reverse order) picks up the EHN
	template (ehn/www/login.html) while keeping all core login behaviour.
	"""
	_frappe_login_context(context)

	# Override metatags so Frappe's MetaTags class generates the correct
	# OG / Twitter tags natively (first occurrence in <head>).
	context.metatags = {
		"title": "E-Health Namibia",
		"description": (
			"Transforming healthcare delivery through digital innovation. "
			"Centralized records, real-time sharing, and streamlined clinical workflows."
		),
		"image": "/files/ehn_og_banner.png",
		"og:type": "website",
	}
	return context

