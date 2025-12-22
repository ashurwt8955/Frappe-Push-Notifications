import frappe

def check():
    print("Checking Firebase Web Settings...")
    if not frappe.db.exists("DocType", "Firebase Web Settings"):
        print("Error: DocType 'Firebase Web Settings' does not exist.")
        return

    settings = frappe.get_single("Firebase Web Settings")
    print(f"Enabled: {settings.enabled}")
    print(f"API Key: {'Set' if settings.api_key else 'Missing'}")
    print(f"Project ID: {settings.project_id}")
    
    print("\nChecking User Device Tokens...")
    if not frappe.db.exists("DocType", "User Device Token"):
         print("Error: DocType 'User Device Token' does not exist.")
         return

    tokens = frappe.get_all("User Device Token", fields=["name", "user", "device_type", "creation"])
    print(f"Total tokens: {len(tokens)}")
    for t in tokens[:5]:
        print(f"- {t.user} ({t.device_type}) at {t.creation}")
