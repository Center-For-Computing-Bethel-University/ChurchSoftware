import { auth, createUserWithEmailAndPassword } from "./firebase.js";

const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const signupBtn = document.getElementById("signupBtn");
const statusMessage = document.getElementById("statusMessage");
const togglePassword = document.getElementById("togglePassword");

togglePassword.addEventListener("click", () => {
  const type = passwordInput.type === "password" ? "text" : "password";
  passwordInput.type = type;

  togglePassword.innerHTML = `<i data-lucide="${type === "password" ? "eye" : "eye-off"}"></i>`;
  lucide.createIcons();
});

signupBtn.addEventListener("click", async () => {
  const email = emailInput.value.trim();
  const password = passwordInput.value.trim();

  if (!email || !password) {
    statusMessage.textContent = "Please fill in both fields.";
    statusMessage.style.color = "red";
    return;
  }

  try {
    statusMessage.textContent = "Creating account...";
    statusMessage.style.color = "gray";

    const userCredential = await createUserWithEmailAndPassword(auth, email, password);
    console.log("User created:", userCredential.user);
    statusMessage.textContent = "Account created successfully!";
    statusMessage.style.color = "green";

    setTimeout(() => {
      window.location.href = "login.html";
    }, 1500);
  } catch (error) {
    console.error("Signup error:", error);
    statusMessage.textContent = "Sign up failed: " + error.message;
    statusMessage.style.color = "red";
  }
});

