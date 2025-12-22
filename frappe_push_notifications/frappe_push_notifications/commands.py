import click
import frappe
from frappe.commands import pass_context
from frappe_push_notifications.frappe_push_notifications.api import register_device_token

def get_commands():
	return [
		register_token,
	]

@click.command("register-device-token")
@click.option("--user", default="Administrator", help="User to register token for")
@click.option("--token", default="TEST_TOKEN_123", help="Device Token string")
@click.option("--type", default="Android", type=click.Choice(["Android", "iOS", "Web"]), help="Device Type")
@pass_context
def register_token(context, user, token, type):
	"""Register a device token for Push Notifications."""
	site = context.sites[0]
	frappe.init(site=site)
	frappe.connect()
	
	try:
		# Impersonate user if needed or just use DB access
		# check if user exists
		if not frappe.db.exists("User", user):
			print(f"User {user} does not exist.")
			return

		# Create token manually since api.register_device_token uses frappe.session.user
		existing = frappe.db.exists("User Device Token", {"device_token": token})
		if existing:
			doc = frappe.get_doc("User Device Token", existing)
			doc.user = user
			doc.save(ignore_permissions=True)
			print(f"Updated existing token for user {user}.")
		else:
			doc = frappe.get_doc({
				"doctype": "User Device Token",
				"user": user,
				"device_token": token,
				"device_type": type
			})
			doc.insert(ignore_permissions=True)
			print(f"Registered new token for user {user}.")
			
		frappe.db.commit()
	finally:
		frappe.destroy()
