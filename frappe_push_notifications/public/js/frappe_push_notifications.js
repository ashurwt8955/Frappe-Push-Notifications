frappe.provide("frappe_push_notifications");

// console.log("Frappe Push Notifications Script Loaded");
// console.log("Config from boot:", frappe.boot.firebase_push_settings);

frappe_push_notifications.init = function () {
    if (!frappe.boot.firebase_push_settings || !frappe.boot.firebase_push_settings.enabled) {
        // console.log("Frappe Push Notifications: Disabled or Config Missing");
        return;
    }

    const config = frappe.boot.firebase_push_settings;

    // Load Firebase Scripts dynamically if not present
    if (typeof firebase === 'undefined') {
        frappe.require([
            "https://www.gstatic.com/firebasejs/8.10.1/firebase-app.js",
            "https://www.gstatic.com/firebasejs/8.10.1/firebase-messaging.js"
        ], function () {
            frappe_push_notifications.initialize_firebase(config);
        });
    } else {
        frappe_push_notifications.initialize_firebase(config);
    }
};

frappe_push_notifications.initialize_firebase = function (config) {
    try {
        if (!firebase.apps.length) {
            firebase.initializeApp({
                apiKey: config.api_key,
                authDomain: config.auth_domain,
                projectId: config.project_id,
                storageBucket: config.storage_bucket,
                messagingSenderId: config.messaging_sender_id,
                appId: config.app_id
            });
        }

        const messaging = firebase.messaging();

        // Request Permission
        Notification.requestPermission().then((permission) => {
            if (permission === 'granted') {
                // console.log('Notification permission granted.');
                return messaging.getToken({ vapidKey: config.vapid_key }); // Optional: VAPID key if used
            } else {
                // console.log('Unable to get permission to notify.');
            }
        }).then((currentToken) => {
            if (currentToken) {
                // console.log('FCM Token:', currentToken);
                frappe_push_notifications.register_token(currentToken);
            } else {
                // console.log('No registration token available. Request permission to generate one.');
            }
        }).catch((err) => {
            // console.log('An error occurred while retrieving token. ', err);
        });

        // Handle incoming messages
        messaging.onMessage((payload) => {
            // console.log('Message received. ', payload);

            // Show Frappe Alert
            frappe.show_alert({
                message: payload.notification.title + ": " + payload.notification.body,
                indicator: 'blue'
            }, 5);

            // Also show System Notification if permission is granted
            if (Notification.permission === 'granted') {
                const notificationTitle = payload.notification.title;
                const notificationOptions = {
                    body: payload.notification.body,
                    icon: '/assets/frappe/images/frappe-framework-logo.png'
                };
                new Notification(notificationTitle, notificationOptions);
            }
        });

    } catch (e) {
        // console.error("Firebase Init Error", e);
    }
};

frappe_push_notifications.register_token = function (token) {
    frappe.call({
        method: "frappe_push_notifications.frappe_push_notifications.api.register_device_token",
        args: {
            device_token: token,
            device_type: "Web"
        },
        callback: function (r) {
            if (!r.exc) {
                // console.log("Device Token Registered via Web");
            }
        }
    });
};

$(document).ready(function () {
    frappe_push_notifications.init();
});
