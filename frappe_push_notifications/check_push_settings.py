"""
Check Firebase Push Settings configuration
"""
import frappe

def check():
    print("\n" + "="*70)
    print("CHECKING FIREBASE PUSH SETTINGS")
    print("="*70 + "\n")
    
    if not frappe.db.exists("DocType", "Firebase Push Settings"):
        print("❌ Firebase Push Settings DocType does not exist")
        return
    
    settings = frappe.get_single("Firebase Push Settings")
    
    print(f"Enabled: {settings.enabled}")
    print(f"Service Account JSON: {'✅ Configured' if settings.service_account_json else '❌ Missing'}")
    
    if not settings.enabled:
        print("\n⚠️  Firebase Push Settings is DISABLED")
        print("   Enable it in Desk")
    
    if not settings.service_account_json:
        print("\n⚠️  Service Account JSON is MISSING")
        print("   1. Go to Firebase Console")
        print("   2. Project Settings → Service Accounts")
        print("   3. Generate New Private Key")
        print("   4. Paste JSON in Firebase Push Settings")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    check()
