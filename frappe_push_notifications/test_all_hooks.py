"""
Test calling all extend_bootinfo hooks manually
"""
import frappe

def test_all_hooks():
    print("\n" + "="*70)
    print("TESTING ALL EXTEND_BOOTINFO HOOKS")
    print("="*70 + "\n")
    
    hooks = frappe.get_hooks('extend_bootinfo')
    print(f"Found {len(hooks)} extend_bootinfo hooks:")
    for hook in hooks:
        print(f"  - {hook}")
    
    print("\n" + "-"*70)
    print("Calling each hook manually...")
    print("-"*70 + "\n")
    
    bootinfo = frappe._dict()
    
    for hook_path in hooks:
        print(f"\nCalling: {hook_path}")
        try:
            hook_func = frappe.get_attr(hook_path)
            hook_func(bootinfo)
            print(f"  ✅ Success")
        except Exception as e:
            print(f"  ❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "-"*70)
    print("Final bootinfo keys:")
    print("-"*70)
    for key in sorted(bootinfo.keys()):
        print(f"  - {key}")
    
    if 'firebase_push_settings' in bootinfo:
        print(f"\n✅ firebase_push_settings FOUND!")
        print(f"   Value: {bootinfo.firebase_push_settings}")
    else:
        print(f"\n❌ firebase_push_settings NOT FOUND")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    test_all_hooks()
