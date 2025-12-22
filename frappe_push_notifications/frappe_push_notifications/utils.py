import frappe
import json
import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request

SCOPES = ['https://www.googleapis.com/auth/firebase.messaging']

def get_service_account_credentials():
	"""
	Retrieves Service Account credentials from Firebase Push Settings.
	"""
	settings = frappe.get_single("Firebase Push Settings")
	
	if not settings.enabled:
		frappe.throw("Firebase Push Notifications are disabled in settings.")

	if not settings.project_id or not settings.private_key or not settings.client_email:
		frappe.throw("Firebase Service Account details are missing. Please configure Firebase Push Settings.")

	# Construct the credential dictionary from stored fields
	private_key = settings.private_key
	if private_key and "\\n" in private_key:
		private_key = private_key.replace("\\n", "\n")

	service_account_info = {
		"type": "service_account",
		"project_id": settings.project_id,
		"private_key_id": "unknown", # Not strictly required for auth if we have the key
		"private_key": private_key,
		"client_email": settings.client_email,
		"client_id": settings.client_id,
		"auth_uri": settings.auth_uri,
		"token_uri": settings.token_uri,
		"auth_provider_x509_cert_url": settings.auth_provider_x509_cert_url,
		"client_x509_cert_url": settings.client_x509_cert_url,
		"universe_domain": settings.universe_domain
	}

	return service_account.Credentials.from_service_account_info(
		service_account_info, scopes=SCOPES
	)

def get_access_token():
	"""
	Generates a valid OAuth2 access token for FCM HTTP v1 API.
	"""
	credentials = get_service_account_credentials()
	credentials.refresh(Request())
	return credentials.token

def get_project_id():
	return frappe.db.get_single_value("Firebase Push Settings", "project_id")
