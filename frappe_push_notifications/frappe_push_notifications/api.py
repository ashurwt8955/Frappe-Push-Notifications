import frappe
import requests
import json
from frappe_push_notifications.frappe_push_notifications.utils import get_access_token, get_project_id

@frappe.whitelist()
def register_device_token(device_token, device_type):
	"""
	Registers a device token for the current user.
	"""
	if not frappe.session.user or frappe.session.user == "Guest":
		frappe.throw("You must be logged in to register a device token.")

	if not device_token:
		frappe.throw("Device Token is required.")

	if not device_type:
		frappe.throw("Device Type is required.")

	# Check if token exists
	existing = frappe.db.exists("User Device Token", {"device_token": device_token})
	if existing:
		doc = frappe.get_doc("User Device Token", existing)
		if doc.user != frappe.session.user:
			# Token belongs to another user, update ownership? Or just update current one?
			# Usually a device token is unique to a device+app instance. 
			# If a new user logs in on same device, we claim it.
			doc.user = frappe.session.user
			doc.save(ignore_permissions=True)
		else:
			# Update last active or just touch
			doc.save(ignore_permissions=True)
	else:
		doc = frappe.get_doc({
			"doctype": "User Device Token",
			"user": frappe.session.user,
			"device_token": device_token,
			"device_type": device_type
		})
		doc.insert(ignore_permissions=True)
	
	return {"status": "success", "message": "Device registered"}

def send_push_notification(user=None, device_token=None, title="", body="", data=None):
	"""
	Public API to send push notifications.
	"""
	if not data:
		data = {}
	
	tokens = []

	if device_token:
		tokens.append(device_token)
	
	if user:
		# Fetch active tokens for user
		user_tokens = frappe.get_all("User Device Token", 
			filters={"user": user, "disabled": 0},
			pluck="device_token"
		)
		tokens.extend(user_tokens)
	
	if not tokens:
		return {"status": "skipped", "message": "No tokens found"}
	
	# Deduplicate
	tokens = list(set(tokens))
	
	results = []
	try:
		access_token = get_access_token()
		project_id = get_project_id()
	except Exception as e:
		# frappe.log_error(f"FCM Auth Error: {str(e)}")
		return {"status": "error", "message": str(e)}

	url = f"https://fcm.googleapis.com/v1/projects/{project_id}/messages:send"
	headers = {
		"Authorization": f"Bearer {access_token}",
		"Content-Type": "application/json"
	}

	for token in tokens:
		payload = {
			"message": {
				"token": token,
				"notification": {
					"title": title,
					"body": body
				},
				"data": data
			}
		}

		status = "Failed"
		error_message = None
		response_text = ""
		
		try:
			response = requests.post(url, headers=headers, json=payload)
			response_text = response.text
			
			if response.status_code == 200:
				status = "Success"
			else:
				status = "Failed"
				error_message = f"HTTP {response.status_code}: {response_text}"
		
		except Exception as e:
			status = "Failed"
			error_message = str(e)
			response_text = str(e)

		# Log the attempt
		log = frappe.get_doc({
			"doctype": "Push Notification Log",
			"user": user,
			"device_token": token,
			"title": title,
			"body": body,
			"data_payload": json.dumps(data),
			"status": status,
			"error_message": error_message,
			"sent_at": frappe.utils.now_datetime()
		})
		log.insert(ignore_permissions=True)
		
		results.append({
			"token": token,
			"status": status,
			"error": error_message
		})

	return results
