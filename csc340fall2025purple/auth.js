// =========================
// Firebase Authentication
// =========================
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.14.1/firebase-app.js";
import {
  getAuth,
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  onAuthStateChanged,
} from "https://www.gstatic.com/firebasejs/10.14.1/firebase-auth.js";

// =========================
// Firebase Config
// =========================
const firebaseConfig = {
  apiKey: "AIzaSyBPRX-Y49Cz6Bg4tPP_3bYeWxbS2CvdTOo",
  authDomain: "daten-soe-project.firebaseapp.com",
  projectId: "daten-soe-project",
  storageBucket: "daten-soe-project.firebasestorage.app",
  messagingSenderId: "967388952128",
  appId: "1:967388952128:web:67b7410f83af93586611a5",
  measurementId: "G-8WQVCHBPV6",
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

// Flask local endpoint
const FLASK_URL = "http://127.0.0.1:5001/login_success";

// =========================
// Run when DOM is ready
// =========================
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", setupAuth);
} else {
  setupAuth();
}

function setupAuth() {
  console.log("Auth.js loaded and running");

  const statusEl = document.getElementById("status");
  const loginBtn = document.getElementById("loginBtn");
  const createAccountBtn = document.getElementById("createAccountBtn");

  // =========================
  // LOGIN FUNCTIONALITY
  // =========================
  if (loginBtn) {
    console.log("Login page detected");

    loginBtn.addEventListener("click", async () => {
      const email = document.getElementById("email").value.trim();
      const password = document.getElementById("password").value.trim();

      if (!email || !password) {
        statusEl.textContent = "Please fill in all fields.";
        statusEl.style.color = "red";
        return;
      }

      try {
        const userCredential = await signInWithEmailAndPassword(auth, email, password);
        const user = userCredential.user;
        console.log("Login successful:", user.email);

        statusEl.textContent = "Login successful! Returning to app...";
        statusEl.style.color = "green";

        // Notify Flask (so Tkinter knows to close)
        try {
          await fetch(FLASK_URL);
          console.log("Notified Flask of login success.");
        } catch (notifyErr) {
          console.warn("Could not reach Flask server:", notifyErr);
        }

        // Local fallback
        localStorage.setItem("firebaseLogin", JSON.stringify({
          success: true,
          email: user.email,
          timestamp: Date.now(),
        }));

        setTimeout(() => window.close(), 1500);
      } catch (error) {
        console.error("Login error:", error);
        statusEl.textContent = "Error: " + error.message;
        statusEl.style.color = "red";
      }
    });
  }

  // =========================
  // SIGNUP FUNCTIONALITY
  // =========================
  if (createAccountBtn) {
    console.log("Signup page detected");

    createAccountBtn.addEventListener("click", async () => {
      const email = document.getElementById("signupEmail").value.trim();
      const password = document.getElementById("signupPassword").value.trim();

      if (!email || !password) {
        statusEl.textContent = "Please fill in all fields.";
        statusEl.style.color = "red";
        return;
      }

      try {
        const userCredential = await createUserWithEmailAndPassword(auth, email, password);
        const user = userCredential.user;
        console.log("Account created:", user.email);

        statusEl.textContent = "Account created! Returning to app...";
        statusEl.style.color = "green";

        // Notify Flask
        try {
          await fetch(FLASK_URL);
          console.log("Notified Flask of signup success.");
        } catch (notifyErr) {
          console.warn("Could not reach Flask server:", notifyErr);
        }

        localStorage.setItem("firebaseLogin", JSON.stringify({
          success: true,
          email: user.email,
          timestamp: Date.now(),
        }));

        setTimeout(() => window.close(), 1500);
      } catch (error) {
        console.error("Signup error:", error);
        statusEl.textContent = "Error: " + error.message;
        statusEl.style.color = "red";
      }
    });

    // Password reveal toggle
    const toggleBtn = document.getElementById("toggleSignupPassword");
    const passInput = document.getElementById("signupPassword");

    if (toggleBtn && passInput) {
      toggleBtn.addEventListener("click", () => {
        const isPassword = passInput.type === "password";
        passInput.type = isPassword ? "text" : "password";
        toggleBtn.textContent = isPassword ? "🙈" : "👁️";
      });
    }
  }

  // =========================
  // AUTO-REDIRECT (Optional)
  // =========================
  onAuthStateChanged(auth, (user) => {
    if (user && (loginBtn || createAccountBtn)) {
      console.log("Already logged in:", user.email);
      // window.location.href = "dashboard.html"; // optional
    }
  });
}
