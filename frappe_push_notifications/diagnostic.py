"""
Quick diagnostic to check Firebase Web Settings status.
This will help identify what needs to be configured.
"""

import frappe

def run():
    print("\n" + "="*70)
    print("FIREBASE WEB SETTINGS DIAGNOSTIC")
    print("="*70 + "\n")
    
    # Check if doctype exists
    doctype_exists = frappe.db.exists("DocType", "Firebase Web Settings")
    print(f"1. DocType exists: {'✅ YES' if doctype_exists else '❌ NO - Run: bench migrate'}")
    
    if not doctype_exists:
        print("\n⚠️  NEXT STEP: Run 'bench migrate' from frappe-bench directory")
        print("="*70 + "\n")
        return
    
    # Check if settings are configured
    try:
        settings = frappe.get_single("Firebase Web Settings")
        
        print(f"\n2. Settings Status:")
        print(f"   - Enabled: {'✅ YES' if settings.enabled else '❌ NO'}")
        
        # Check all required fields
        fields_status = {
            'api_key': settings.api_key,
            'auth_domain': settings.auth_domain,
            'project_id': settings.project_id,
            'storage_bucket': settings.storage_bucket,
            'messaging_sender_id': settings.messaging_sender_id,
            'app_id': settings.app_id,
        }
        
        # Check vapid_key if field exists
        has_vapid_field = hasattr(settings, 'vapid_key')
        if has_vapid_field:
            fields_status['vapid_key'] = settings.vapid_key
        
        print(f"\n3. Configuration Fields:")
        for field, value in fields_status.items():
            status = '✅ Configured' if value else '❌ Missing'
            print(f"   - {field}: {status}")
        
        if not has_vapid_field:
            print(f"   - vapid_key: ❌ Field doesn't exist - Run: bench migrate")
        
        # Summary
        print(f"\n" + "-"*70)
        
        missing = [k for k, v in fields_status.items() if not v]
        
        if not settings.enabled:
            print("\n⚠️  ACTION REQUIRED:")
            print("   1. Open Frappe Desk")
            print("   2. Search for 'Firebase Web Settings'")
            print("   3. Check 'Enable Web Notifications'")
            print("   4. Fill in all configuration fields")
            print("   5. Save")
        elif missing:
            print(f"\n⚠️  MISSING FIELDS: {', '.join(missing)}")
            print("   Configure these in Firebase Web Settings")
        else:
            print("\n✅ Configuration looks complete!")
            print("   Try clearing browser cache and reloading")
        
        if not has_vapid_field:
            print("\n⚠️  VAPID KEY FIELD MISSING:")
            print("   Run: bench migrate")
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    run()
