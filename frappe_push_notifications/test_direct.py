"""
Direct test of extend_boot_session with actual bootinfo
"""
import frappe
from frappe.boot import get_bootinfo

def test():
    print("\n" + "="*70)
    print("DIRECT TEST OF EXTEND_BOOT_SESSION")
    print("="*70 + "\n")
    
    # Get actual bootinfo
    bootinfo = get_bootinfo()
    
    print(f"Before calling extend_boot_session:")
    print(f"  firebase_push_settings in bootinfo: {'firebase_push_settings' in bootinfo}")
    
    if 'firebase_push_settings' in bootinfo:
        print(f"  Value: {bootinfo['firebase_push_settings']}")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    test()
