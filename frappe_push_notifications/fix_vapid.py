"""
Fix VAPID key by removing trailing whitespace
"""
import frappe

def fix_vapid_key():
    print("\n" + "="*70)
    print("FIXING VAPID KEY")
    print("="*70 + "\n")
    
    settings = frappe.get_single("Firebase Web Settings")
    
    print(f"Current VAPID Key: '{settings.vapid_key}'")
    print(f"Length: {len(settings.vapid_key) if settings.vapid_key else 0}")
    
    if settings.vapid_key:
        # Remove trailing/leading whitespace
        cleaned_key = settings.vapid_key.strip()
        
        if cleaned_key != settings.vapid_key:
            print(f"\n⚠️  Found whitespace in VAPID key!")
            print(f"Cleaned VAPID Key: '{cleaned_key}'")
            print(f"New Length: {len(cleaned_key)}")
            
            settings.vapid_key = cleaned_key
            settings.save(ignore_permissions=True)
            
            print(f"\n✅ VAPID key cleaned and saved!")
            print(f"\nPlease reload the browser page to test.")
        else:
            print(f"\n✅ VAPID key is already clean (no whitespace)")
    else:
        print(f"\n❌ VAPID key is empty!")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    fix_vapid_key()
