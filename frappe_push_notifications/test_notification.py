"""
Test script to send a push notification to the current user
"""
import frappe
from frappe_push_notifications.frappe_push_notifications.api import send_push_notification

def send_test_notification(user=None):
    """
    Send a test push notification to a user
    Usage: bench --site stonex execute frappe_push_notifications.test_notification.send_test_notification --args "['user@example.com']"
    Or without args to send to current user
    """
    if not user:
        user = frappe.session.user
    
    print("\n" + "="*70)
    print("SENDING TEST PUSH NOTIFICATION")
    print("="*70 + "\n")
    
    # Check if user has any device tokens
    tokens = frappe.get_all("User Device Token", 
        filters={"user": user, "disabled": 0},
        fields=["name", "device_type", "device_token"]
    )
    
    if not tokens:
        print(f"❌ No device tokens found for user: {user}")
        print(f"\nMake sure:")
        print(f"  1. User has logged in and granted notification permission")
        print(f"  2. Device token was successfully registered")
        print(f"\nCheck User Device Token list in Desk")
        print("\n" + "="*70 + "\n")
        return
    
    print(f"✅ Found {len(tokens)} device token(s) for user: {user}")
    for token in tokens:
        print(f"  - {token.device_type}: {token.device_token[:50]}...")
    
    print(f"\nSending test notification...")
    
    try:
        result = send_push_notification(
            user=user,
            title="🎉 Test Notification",
            body="This is a test push notification from Frappe Push Notifications!",
            data={
                "type": "test",
                "timestamp": frappe.utils.now()
            }
        )
        
        print(f"\n📤 Notification sent!")
        print(f"\nResults:")
        
        if isinstance(result, list):
            for r in result:
                status_icon = "✅" if r.get("status") == "Success" else "❌"
                print(f"  {status_icon} Token: {r.get('token', '')[:50]}...")
                print(f"     Status: {r.get('status')}")
                if r.get('error'):
                    print(f"     Error: {r.get('error')}")
        else:
            print(f"  {result}")
        
        print(f"\n💡 Check your browser - you should see a notification!")
        print(f"   (Make sure the browser tab is open or in background)")
        
    except Exception as e:
        print(f"\n❌ Error sending notification: {str(e)}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    send_test_notification()
