import frappe

no_cache = 1

def get_context(context):
	settings = frappe.get_single("Firebase Web Settings")
	
	if not settings.enabled:
		return
		
	context.api_key = settings.api_key
	context.auth_domain = settings.auth_domain
	context.project_id = settings.project_id
	context.storage_bucket = settings.storage_bucket
	context.messaging_sender_id = settings.messaging_sender_id
	context.app_id = settings.app_id
