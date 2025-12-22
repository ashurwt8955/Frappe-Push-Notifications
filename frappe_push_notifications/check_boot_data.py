"""
Debug script to check what's actually in frappe.boot
"""
import frappe
import json

def check_boot():
    print("\n" + "="*70)
    print("CHECKING ACTUAL BOOT DATA")
    print("="*70 + "\n")
    
    # Get boot info as it would be sent to the client
    from frappe.boot import get_bootinfo
    
    try:
        # This simulates what happens when a user logs in
        bootinfo = get_bootinfo()
        
        print("Checking for firebase_push_settings in bootinfo...")
        
        if 'firebase_push_settings' in bootinfo:
            print("\n✅ firebase_push_settings FOUND in bootinfo!\n")
            print(json.dumps(bootinfo['firebase_push_settings'], indent=2))
        else:
            print("\n❌ firebase_push_settings NOT FOUND in bootinfo")
            print("\nAvailable keys in bootinfo:")
            for key in sorted(bootinfo.keys()):
                print(f"  - {key}")
                
            print("\n⚠️  This means extend_boot_session hook is not being called!")
            print("   Possible causes:")
            print("   1. Bench server needs restart")
            print("   2. Hook not properly registered")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    check_boot()
