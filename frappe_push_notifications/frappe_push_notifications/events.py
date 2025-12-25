import frappe
from frappe_push_notifications.frappe_push_notifications.api import send_push_notification

def get_settings():
	if not frappe.db.exists("DocType", "Firebase Push Settings"):
		return None
	try:
		return frappe.get_single("Firebase Push Settings")
	except ImportError:
		# During migration/install, module import might fail
		return None

def on_comment(doc, method):
	"""
	Triggered when a comment is added.
	"""
	settings = get_settings()
	if not settings or not settings.enabled or not settings.enable_comment_notification:
		return

	if doc.comment_type == "Comment" and doc.reference_owner:
		# Notify the owner of the document
		if doc.reference_owner != doc.owner:
			send_push_notification(
				user=doc.reference_owner,
				title="New Comment",
				body=f"{doc.owner} commented on {doc.reference_doctype} {doc.reference_name}: {doc.content}",
				data={
					"doctype": doc.reference_doctype,
					"name": doc.reference_name,
					"type": "comment"
				}
			)

def on_assign(doc, method):
	"""
	Triggered when a document is assigned (ToDo creation).
	"""
	# Frappe handles assignment via ToDo doc
	# We hook into ToDo on_update or on_insert
	pass

def on_todo_update(doc, method):
	"""
	Triggered when ToDo is updated/created (Assignment).
	"""
	settings = get_settings()
	if not settings or not settings.enabled or not settings.enable_assignment_notification:
		return
	
	if doc.allocated_to and doc.status == "Open" and doc.reference_type and doc.reference_name:
		# Check if it's a new assignment or re-assignment
		if doc.owner != doc.allocated_to:
			send_push_notification(
				user=doc.allocated_to,
				title="New Assignment",
				body=f"You have been assigned {doc.reference_type} {doc.reference_name}",
				data={
					"doctype": doc.reference_type,
					"name": doc.reference_name,
					"type": "assignment"
				}
			)

def on_workflow_change(doc, method):
	"""
	Triggered on document update. Checks for workflow state change.
	"""
	settings = get_settings()
	if not settings or not settings.enabled or not settings.enable_workflow_notification:
		return
	
	if hasattr(doc, "workflow_state") and doc.workflow_state:
		# This is tricky because we need the previous state.
		# frappe.get_doc(doc.doctype, doc.name) fetches current DB state.
		# If hooked on on_update, DB might already be updated.
		# Usually best to check doc.get_doc_before_save()
		
		before_save = doc.get_doc_before_save()
		if before_save and before_save.workflow_state != doc.workflow_state:
			# State changed
			# Who to notify? Maybe the owner?
			if doc.owner:
				send_push_notification(
					user=doc.owner,
					title="Workflow Status Changed",
					body=f"Your {doc.doctype} {doc.name} is now {doc.workflow_state}",
					data={
						"type": "workflow"
					}
				)

def extend_boot_session(bootinfo):
	"""
	Pass Firebase config to frontend.
	"""
	import frappe
	# print("="*70)
	# print("extend_boot_session CALLED!")
	# print("="*70)
	# frappe.logger().info("extend_boot_session called!")
	
	try:
		if not frappe.db.exists("DocType", "Firebase Web Settings"):
			# print("Firebase Web Settings DocType does not exist")
			# frappe.logger().warning("Firebase Web Settings DocType does not exist")
			return

		settings = frappe.get_single("Firebase Web Settings")
		# print(f"Settings loaded. Enabled: {settings.enabled}")
		
		if not settings or not settings.enabled:
			# print(f"Settings disabled or not found")
			# frappe.logger().info(f"Firebase Web Settings disabled or not found. Enabled: {settings.enabled if settings else 'N/A'}")
			bootinfo.firebase_push_settings = {"enabled": False}
			return

		bootinfo.firebase_push_settings = {
			"enabled": True,
			"api_key": settings.api_key,
			"auth_domain": settings.auth_domain,
			"project_id": settings.project_id,
			"storage_bucket": settings.storage_bucket,
			"messaging_sender_id": settings.messaging_sender_id,
			"app_id": settings.app_id,
			"vapid_key": settings.vapid_key if hasattr(settings, 'vapid_key') else None
		}
		# print("Firebase settings added to bootinfo successfully!")
		# print(f"bootinfo.firebase_push_settings = {bootinfo.firebase_push_settings}")
		# frappe.logger().info(f"Firebase settings added to bootinfo successfully")
	except Exception as e:
		# print(f"ERROR in extend_boot_session: {str(e)}")
		# frappe.logger().error(f"Error in extend_boot_session: {str(e)}")
		import traceback
		# traceback.print_exc()
		# frappe.logger().error(traceback.format_exc())
		bootinfo.firebase_push_settings = {"enabled": False}
