# Frappe Push Notifications

A backend-only Frappe app for sending Push Notifications using Firebase Cloud Messaging (FCM) HTTP v1 API.

## Features
- **Secure Service Account Storage**: Stores Firebase JSON securely in `Firebase Push Settings`.
- **Token Management**: `User Device Token` DocType for managing user tokens.
- **Push Notification Log**: Logs all push attempts and responses.
- **Built-in Hooks**: Optional notifications for Comments, Assignments, and Workflow changes.
- **Public API**: Python API `send_push_notification` for integration with other apps.

## Installation

1. Install the app:
   ```bash
   bench get-app frappe_push_notifications
   bench install-app frappe_push_notifications
   ```

2. Open **Firebase Push Settings** in your site.

## Configuration

### 1. Firebase Setup
1. Go to [Firebase Console](https://console.firebase.google.com/).
2. Create a new project or select an existing one.
3. Go to **Project Settings** > **Service accounts**.
4. Click **Generate new private key**.
5. Save the JSON file.

### 2. App Settings
1. In Frappe, open **Firebase Push Settings**.
2. Open the JSON file you downloaded.
3. Copy values from the JSON to the corresponding fields in the settings:
   - **Project ID**
   - **Client Email**
   - **Private Key** (Copy the full key including `-----BEGIN PRIVATE KEY-----`)
   - Other fields as present in the JSON.
4. Check **Enabled**.
5. (Optional) Enable **Integration Hooks** for Comments, Assignments, etc.
6. Click **Save**.

## Usage

### Registering Device Tokens
Clients (Frontend/Mobile Apps) should call the whitelist method:
`frappe_push_notifications.frappe_push_notifications.api.register_device_token`

**Arguments**:
- `device_token` (String)
- `device_type` (String: "Android", "iOS", "Web")

### Sending Notifications (Python)

From any other Frappe app:

```python
from frappe_push_notifications.frappe_push_notifications.api import send_push_notification

send_push_notification(
    user="user@example.com",
    title="Hello",
    body="World",
    data={"key": "value"}
)
```

**Arguments**:
- `user`: User email to send to all their active devices.
- `device_token`: Specific token to send to.
- `title`: Notification title.
- `body`: Notification body.
- `data`: Custom JSON payload.

### Testing
Open `bench console`:

```python
from frappe_push_notifications.frappe_push_notifications.api import send_push_notification
send_push_notification(user="Administrator", title="Test", body="It works!")
```

## Logging
Check **Push Notification Log** list to see the status of sent notifications.
