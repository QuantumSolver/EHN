app_name = "ehn"
app_title = "E-Health Namibia"
app_publisher = "By digitizing workflows and automating routine processes, it reduces waiting times, minimizes errors, and improves turnaround times for diagnosis and treatment. Real-time data sharing between facilities enables better coordination of care, faster referrals, and continuity across departments and locations."
app_description = "A modern e-health platform designed to transform service delivery across the healthcare system. The app centralizes complete patient records, including medical history, diagnostics, referrals, and family health history, giving clinicians instant access to accurate, longitudinal data."
app_email = "marcques@exn1.uk"
app_license = "agpl-3.0"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "ehn",
# 		"logo": "/assets/ehn/logo.png",
# 		"title": "E-Health Namibia",
# 		"route": "/ehn",
# 		"has_permission": "ehn.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/ehn/css/ehn.css"
# app_include_js = "/assets/ehn/js/ehn.js"

# include js, css files in header of web template
web_include_css = "/assets/ehn/css/ehn_login.css"
# web_include_js = "/assets/ehn/js/ehn.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "ehn/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "ehn/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "ehn.utils.jinja_methods",
# 	"filters": "ehn.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "ehn.install.before_install"
# after_install = "ehn.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "ehn.uninstall.before_uninstall"
# after_uninstall = "ehn.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "ehn.utils.before_app_install"
# after_app_install = "ehn.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "ehn.utils.before_app_uninstall"
# after_app_uninstall = "ehn.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "ehn.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"ehn.tasks.all"
# 	],
# 	"daily": [
# 		"ehn.tasks.daily"
# 	],
# 	"hourly": [
# 		"ehn.tasks.hourly"
# 	],
# 	"weekly": [
# 		"ehn.tasks.weekly"
# 	],
# 	"monthly": [
# 		"ehn.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "ehn.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "ehn.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "ehn.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["ehn.utils.before_request"]
# after_request = ["ehn.utils.after_request"]

# Job Events
# ----------
# before_job = ["ehn.utils.before_job"]
# after_job = ["ehn.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"ehn.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

