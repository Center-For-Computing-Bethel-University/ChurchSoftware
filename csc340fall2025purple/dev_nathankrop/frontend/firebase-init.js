// Replace with your Firebase web app config from Firebase Console
// These values are safe to expose on the client; they are not secrets.
const firebaseConfig = {
    apiKey: "AIzaSyBPRX-Y49Cz6Bg4tPP_3bYeWxbS2CvdTOo",
    authDomain: "daten-soe-project.firebaseapp.com",
    projectId: "daten-soe-project"
};

// Use Firebase v10 modular SDK from CDN. Module scripts allow direct imports in the browser.
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.13.0/firebase-app.js";
import { getFirestore } from "https://www.gstatic.com/firebasejs/10.13.0/firebase-firestore.js";

// Initialize the Firebase app instance and Firestore database reference
export const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);


