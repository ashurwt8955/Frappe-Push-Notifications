app_name = "frappe_push_notifications"
app_title = "Frappe Push Notifications"
app_publisher = "Antigravity"
app_description = "Backend-only Firebase Push Notifications"
app_email = "bot@example.com"
app_license = "mit"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/frappe_push_notifications/css/frappe_push_notifications.css"
app_include_js = "/assets/frappe_push_notifications/js/frappe_push_notifications.js"

# include js, css files in header of web template
# web_include_css = "/assets/frappe_push_notifications/css/frappe_push_notifications.css"
web_include_js = "/assets/frappe_push_notifications/js/frappe_push_notifications.js"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
#	"methods": "frappe_push_notifications.utils.jinja_methods",
#	"filters": "frappe_push_notifications.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "frappe_push_notifications.install.before_install"
# after_install = "frappe_push_notifications.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "frappe_push_notifications.uninstall.before_uninstall"
# after_uninstall = "frappe_push_notifications.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "frappe_push_notifications.utils.before_app_install"
# after_app_install = "frappe_push_notifications.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "frappe_push_notifications.utils.before_app_uninstall"
# after_app_uninstall = "frappe_push_notifications.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

extend_bootinfo = "frappe_push_notifications.frappe_push_notifications.events.extend_boot_session"

commands = get_commands = "frappe_push_notifications.frappe_push_notifications.commands.get_commands"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"*": {
		"on_update": "frappe_push_notifications.frappe_push_notifications.events.on_workflow_change"
	},
	"Comment": {
		"after_insert": "frappe_push_notifications.frappe_push_notifications.events.on_comment"
	},
	"ToDo": {
		"after_insert": "frappe_push_notifications.frappe_push_notifications.events.on_todo_update",
		"on_update": "frappe_push_notifications.frappe_push_notifications.events.on_todo_update"
	},
	"Notification Log": {
		"after_insert": "frappe_push_notifications.frappe_push_notifications.notification_hooks.on_notification_log_insert"
	}
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
#	"all": [
#		"frappe_push_notifications.tasks.all"
#	],
#	"daily": [
#		"frappe_push_notifications.tasks.daily"
#	],
#	"hourly": [
#		"frappe_push_notifications.tasks.hourly"
#	],
#	"weekly": [
#		"frappe_push_notifications.tasks.weekly"
#	],
#	"monthly": [
#		"frappe_push_notifications.tasks.monthly"
#	],
# }

# Testing
# -------

# before_tests = "frappe_push_notifications.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "frappe_push_notifications.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "frappe_push_notifications.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["frappe_push_notifications.utils.before_request"]
# after_request = ["frappe_push_notifications.utils.after_request"]

# Job Events
# ----------
# before_job = ["frappe_push_notifications.utils.before_job"]
# after_job = ["frappe_push_notifications.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
#	{
#		"doctype": "{doctype_1}",
#		"filter_by": "{filter_by}",
#		"redact_fields": ["{field_1}", "{field_2}"],
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_2}",
#		"filter_by": "{filter_by}",
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_3}",
#		"strict": False,
#	},
#	{
#		"doctype": "{doctype_4}"
#	}
# ]

# Authentication and Authorization
# --------------------------------

# auth_hooks = [
#	"frappe_push_notifications.auth.validate"
# ]
