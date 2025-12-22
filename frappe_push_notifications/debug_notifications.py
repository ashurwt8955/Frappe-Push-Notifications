"""
Comprehensive debug script to check why notifications aren't working
"""
import frappe
import json

def debug_notifications():
    print("\n" + "="*70)
    print("NOTIFICATION DEBUG REPORT")
    print("="*70 + "\n")
    
    # 1. Check Firebase Push Settings
    print("1. FIREBASE PUSH SETTINGS (Backend)")
    print("-" * 70)
    try:
        push_settings = frappe.get_single("Firebase Push Settings")
        print(f"   Enabled: {push_settings.enabled}")
        
        # Check if individual fields are set (since we use them instead of raw JSON)
        is_configured = push_settings.project_id and push_settings.private_key and push_settings.client_email
        print(f"   Service Account Details: {'✅ Configured' if is_configured else '❌ MISSING'}")
        
        if not push_settings.enabled:
            print("   ⚠️  WARNING: Firebase Push Settings is DISABLED!")
        if not is_configured:
            print("   ⚠️  WARNING: Service Account Details are MISSING!")
            print("      You need to configure Project ID, Private Key, and Client Email in Desk")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # 2. Check Firebase Web Settings
    print("\n2. FIREBASE WEB SETTINGS (Frontend)")
    print("-" * 70)
    try:
        web_settings = frappe.get_single("Firebase Web Settings")
        print(f"   Enabled: {web_settings.enabled}")
        print(f"   VAPID Key: {'✅ Configured' if web_settings.vapid_key else '❌ Missing'}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # 3. Check User Device Tokens
    print("\n3. USER DEVICE TOKENS")
    print("-" * 70)
    tokens = frappe.get_all("User Device Token", 
        filters={"disabled": 0},
        fields=["user", "device_type", "creation"]
    )
    if tokens:
        print(f"   ✅ Found {len(tokens)} active device token(s):")
        for t in tokens:
            print(f"      - {t.user} ({t.device_type}) - {t.creation}")
    else:
        print("   ❌ No device tokens found!")
        print("      Users need to log in and grant notification permission")
    
    # 4. Check Notification Logs (recent)
    print("\n4. RECENT NOTIFICATION LOGS (Last 5)")
    print("-" * 70)
    logs = frappe.get_all("Notification Log",
        fields=["name", "for_user", "subject", "creation", "read"],
        order_by="creation desc",
        limit=5
    )
    if logs:
        for log in logs:
            status = "📖 Read" if log.read else "📬 Unread"
            print(f"   {status} - {log.for_user}: {log.subject}")
            print(f"      Created: {log.creation}")
    else:
        print("   ℹ️  No notification logs found")
    
    # 5. Check Push Notification Logs
    print("\n5. PUSH NOTIFICATION LOGS (Last 5)")
    print("-" * 70)
    push_logs = frappe.get_all("Push Notification Log",
        fields=["name", "user", "title", "status", "error_message", "sent_at"],
        order_by="sent_at desc",
        limit=5
    )
    if push_logs:
        for log in push_logs:
            status_icon = "✅" if log.status == "Success" else "❌"
            print(f"   {status_icon} {log.user}: {log.title}")
            print(f"      Status: {log.status}")
            if log.error_message:
                print(f"      Error: {log.error_message[:100]}...")
            print(f"      Sent: {log.sent_at}")
    else:
        print("   ℹ️  No push notification logs found")
        print("      This means no push notifications have been attempted yet")
    
    # 6. Check your notification configuration
    print("\n6. YOUR NOTIFICATION CONFIGURATION")
    print("-" * 70)
    notifications = frappe.get_all("Notification",
        filters={"enabled": 1},
        fields=["name", "channel", "document_type", "event"]
    )
    if notifications:
        print(f"   Found {len(notifications)} enabled notification(s):")
        for n in notifications:
            print(f"   - {n.name}: {n.channel} on {n.document_type} {n.event}")
    else:
        print("   ⚠️  No enabled notifications found!")
    
    print("\n" + "="*70)
    print("RECOMMENDATIONS")
    print("="*70)
    
    # Provide recommendations
    recommendations = []
    
    try:
        push_settings = frappe.get_single("Firebase Push Settings")
        if not push_settings.enabled or not push_settings.service_account_json:
            recommendations.append("❗ Configure Firebase Push Settings with Service Account JSON")
    except:
        pass
    
    if not tokens:
        recommendations.append("❗ Log in to browser and grant notification permission")
    
    if not notifications:
        recommendations.append("❗ Create and enable a Notification with channel 'System Notification'")
    
    if recommendations:
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec}")
    else:
        print("✅ Everything looks configured!")
        print("   Try creating/saving a document to trigger the notification")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    debug_notifications()
