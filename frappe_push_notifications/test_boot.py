"""
Test script to check if boot session is working
"""
import frappe
import json

def test_boot():
    print("\n" + "="*70)
    print("TESTING BOOT SESSION")
    print("="*70 + "\n")
    
    # Simulate what happens during boot
    bootinfo = frappe._dict()
    
    # Import and call the extend_boot_session function
    from frappe_push_notifications.frappe_push_notifications.events import extend_boot_session
    
    try:
        extend_boot_session(bootinfo)
        print("✅ extend_boot_session executed successfully\n")
        
        if hasattr(bootinfo, 'firebase_push_settings'):
            print("Firebase Push Settings in bootinfo:")
            print(json.dumps(bootinfo.firebase_push_settings, indent=2))
        else:
            print("❌ firebase_push_settings NOT found in bootinfo")
            
    except Exception as e:
        print(f"❌ Error calling extend_boot_session: {str(e)}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    test_boot()
