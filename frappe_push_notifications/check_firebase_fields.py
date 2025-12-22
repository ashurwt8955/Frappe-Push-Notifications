"""
Check Firebase Push Settings fields
"""
import frappe

def check():
    settings = frappe.get_single("Firebase Push Settings")
    
    print("\n" + "="*70)
    print("FIREBASE PUSH SETTINGS")
    print("="*70 + "\n")
    
    print(f"Enabled: {settings.enabled}")
    print(f"Project ID: {'✅ Set' if settings.project_id else '❌ Missing'}")
    print(f"Private Key: {'✅ Set' if settings.private_key else '❌ Missing'}")
    print(f"Client Email: {'✅ Set' if settings.client_email else '❌ Missing'}")
    
    print(f"\nNotification Toggles:")
    print(f"  - Comments: {settings.enable_comment_notification}")
    print(f"  - Assignments: {settings.enable_assignment_notification}")
    print(f"  - Workflow: {settings.enable_workflow_notification}")
    
    if not settings.project_id or not settings.private_key or not settings.client_email:
        print(f"\n⚠️  MISSING REQUIRED FIELDS!")
        print(f"\nYou need to fill in the Service Account details from Firebase:")
        print(f"1. Go to Firebase Console → Project Settings → Service Accounts")
        print(f"2. Generate New Private Key (download JSON)")
        print(f"3. Copy values from JSON to Firebase Push Settings:")
        print(f"   - project_id")
        print(f"   - private_key")
        print(f"   - client_email")
        print(f"   - etc.")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    check()
