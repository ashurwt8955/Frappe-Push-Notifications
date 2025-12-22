"""
Check if the hook is properly registered
"""
import frappe

def check_hooks():
    print("\n" + "="*70)
    print("CHECKING HOOK REGISTRATION")
    print("="*70 + "\n")
    
    # Get hooks
    hooks = frappe.get_hooks()
    
    print("Looking for extend_bootinfo hook...")
    if 'extend_bootinfo' in hooks:
        print(f"\n✅ extend_bootinfo hook FOUND!")
        print(f"   Value: {hooks['extend_bootinfo']}")
    else:
        print("\n❌ extend_bootinfo hook NOT FOUND")
        print("\nAvailable hooks starting with 'extend':")
        for key in sorted(hooks.keys()):
            if 'extend' in key.lower():
                print(f"  - {key}: {hooks[key]}")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    check_hooks()
