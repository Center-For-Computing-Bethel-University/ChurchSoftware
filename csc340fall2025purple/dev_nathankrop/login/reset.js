import { auth, sendPasswordResetEmail } from "./firebase.js";

const emailInput = document.getElementById("email");
const resetBtn = document.getElementById("resetBtn");
const statusMessage = document.getElementById("statusMessage");

resetBtn.addEventListener("click", async () => {
  const email = emailInput.value.trim();

  if (!email) {
    statusMessage.textContent = "Please enter your email.";
    statusMessage.style.color = "red";
    return;
  }

  try {
    await sendPasswordResetEmail(auth, email);
    statusMessage.textContent = "Password reset email sent! Check your inbox.";
    statusMessage.style.color = "green";
  } catch (error) {
    console.error(error);
    statusMessage.textContent = "Error: " + error.message;
    statusMessage.style.color = "red";
  }
});
