// Give the service worker access to Firebase Messaging.
// Note: These must match the version used in the client script
importScripts('https://www.gstatic.com/firebasejs/8.10.1/firebase-app.js');
importScripts('https://www.gstatic.com/firebasejs/8.10.1/firebase-messaging.js');

// Initialize the Firebase app in the service worker by passing in
// your app's Firebase config object.
// https://firebase.google.com/docs/web/setup#config-object
firebase.initializeApp({
    apiKey: "{{ api_key }}",
    authDomain: "{{ auth_domain }}",
    projectId: "{{ project_id }}",
    storageBucket: "{{ storage_bucket }}",
    messagingSenderId: "{{ messaging_sender_id }}",
    appId: "{{ app_id }}"
});

// Retrieve an instance of Firebase Messaging so that it can handle background
// messages.
const messaging = firebase.messaging();

messaging.onBackgroundMessage((payload) => {
    // console.log('[firebase-messaging-sw.js] Received background message ', payload);
    // Customize notification here
    const notificationTitle = payload.notification.title;
    const notificationOptions = {
        body: payload.notification.body,
        icon: '/assets/frappe/images/frappe-framework-logo.png' // Optional
    };

    self.registration.showNotification(notificationTitle,
        notificationOptions);
});
