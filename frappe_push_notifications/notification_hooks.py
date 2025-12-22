"""
Notification hooks for push notifications
"""
import frappe
from frappe_push_notifications.frappe_push_notifications.api import send_push_notification


def on_notification_log_insert(doc, method):
    """Send a push notification when a Notification Log is created."""
    frappe.logger().info(f"[Push] Notification Log inserted: {doc.name} for user {doc.for_user}")
    # Check if push notifications are enabled
    settings = frappe.get_single("Firebase Push Settings")
    if not settings or not settings.enabled:
        return

    # Don't send push for read notifications
    if doc.read:
        return

    # Prepare title and body
    title = doc.subject or "New Notification"
    body = doc.email_content or doc.subject or "You have a new notification"
    from frappe.utils import strip_html
    body = strip_html(body)
    if len(body) > 100:
        body = body[:97] + "..."

    # Send push notification
    try:
        send_push_notification(
            user=doc.for_user,
            title=title,
            body=body,
            data={
                "type": "notification",
                "document_type": doc.document_type,
                "document_name": doc.document_name,
                "notification_log": doc.name,
            },
        )
        frappe.logger().info(f"Push notification sent for Notification Log: {doc.name}")
    except Exception as e:
        frappe.logger().error(f"Failed to send push notification for Notification Log {doc.name}: {e}")
