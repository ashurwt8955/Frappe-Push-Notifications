"""
Script to check Firebase Web Settings status and provide setup instructions.
Run this from the frappe-bench directory with:
bench --site [your-site-name] execute frappe_push_notifications.check_firebase_settings.check_and_setup
"""

import frappe

def check_and_setup():
    print("\n" + "="*60)
    print("Firebase Web Settings Configuration Check")
    print("="*60 + "\n")
    
    # Check if doctype exists
    if not frappe.db.exists("DocType", "Firebase Web Settings"):
        print("❌ ERROR: Firebase Web Settings DocType does not exist!")
        print("   Run: bench migrate")
        return
    
    print("✅ Firebase Web Settings DocType exists\n")
    
    # Get the settings
    try:
        settings = frappe.get_single("Firebase Web Settings")
        
        print("Current Configuration:")
        print(f"  - Enabled: {settings.enabled}")
        print(f"  - API Key: {'✅ Set' if settings.api_key else '❌ Missing'}")
        print(f"  - Auth Domain: {'✅ Set' if settings.auth_domain else '❌ Missing'}")
        print(f"  - Project ID: {'✅ Set' if settings.project_id else '❌ Missing'}")
        print(f"  - Storage Bucket: {'✅ Set' if settings.storage_bucket else '❌ Missing'}")
        print(f"  - Messaging Sender ID: {'✅ Set' if settings.messaging_sender_id else '❌ Missing'}")
        print(f"  - App ID: {'✅ Set' if settings.app_id else '❌ Missing'}")
        
        # Check for vapid_key field
        if hasattr(settings, 'vapid_key'):
            print(f"  - VAPID Key: {'✅ Set' if settings.vapid_key else '❌ Missing'}")
        else:
            print(f"  - VAPID Key: ❌ Field does not exist (run bench migrate)")
        
        print("\n" + "-"*60)
        
        if not settings.enabled:
            print("\n⚠️  Firebase Web Settings is DISABLED")
            print("   Go to: Firebase Web Settings in Desk and enable it")
        
        missing_fields = []
        if not settings.api_key:
            missing_fields.append("API Key")
        if not settings.auth_domain:
            missing_fields.append("Auth Domain")
        if not settings.project_id:
            missing_fields.append("Project ID")
        if not settings.messaging_sender_id:
            missing_fields.append("Messaging Sender ID")
        if not settings.app_id:
            missing_fields.append("App ID")
        if hasattr(settings, 'vapid_key') and not settings.vapid_key:
            missing_fields.append("VAPID Key")
        
        if missing_fields:
            print(f"\n⚠️  Missing configuration fields: {', '.join(missing_fields)}")
            print("   Configure these in: Firebase Web Settings in Desk")
        
        if settings.enabled and not missing_fields:
            print("\n✅ All configuration looks good!")
            print("   Clear browser cache and reload to test")
        
    except Exception as e:
        print(f"❌ Error reading settings: {str(e)}")
    
    print("\n" + "="*60 + "\n")
