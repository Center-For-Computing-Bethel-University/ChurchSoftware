// firebase.js
import { initializeApp } from "https://www.gstatic.com/firebasejs/11.0.1/firebase-app.js";
import { 
  getAuth, 
  signInWithEmailAndPassword, 
  createUserWithEmailAndPassword,
  sendPasswordResetEmail
} from "https://www.gstatic.com/firebasejs/11.0.1/firebase-auth.js";

const firebaseConfig = {
  apiKey: "AIzaSyBPRX-Y49Cz6Bg4tPP_3bYeWxbS2CvdTOo",
  authDomain: "daten-soe-project.firebaseapp.com",
  databaseURL: "https://daten-soe-project-default-rtdb.firebaseio.com",
  projectId: "daten-soe-project",
  storageBucket: "daten-soe-project.appspot.com",
  messagingSenderId: "967388952128",
  appId: "1:967388952128:web:67b7410f83af93586611a5",
  measurementId: "G-8WQVCHBPV6"
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

export { auth, signInWithEmailAndPassword, createUserWithEmailAndPassword, sendPasswordResetEmail };
