/**
 * Author: Addison Ambabo
 * Date: 3/24/24
 * Description: check if form is resnobly filled 
 */

"use strict";

// Import Firestore helpers when the script is loaded as a module from PageTwo.html
import { db } from "./firebase-init.js";
import { collection, addDoc, serverTimestamp } from "https://www.gstatic.com/firebasejs/10.13.0/firebase-firestore.js";

document.addEventListener("DOMContentLoaded", function() {
    const form = document.querySelector("#myForm");

    form.addEventListener("submit", async function(event) {
        event.preventDefault();

        if (!form.checkValidity()) {
            alert("Please fill out all required fields.");
            return;
        }

        const name = document.getElementById("name").value;
        const donate = Number(document.getElementById("donate").value);
        const where_to = document.getElementById("where_to").value;
        const instructions = document.getElementById("instructions").value;

        try {
            // Write donation directly to Firestore in a 'donations' collection
            await addDoc(collection(db, "donations"), {
                name: name,
                amount: donate,
                placement: where_to,
                instructions: instructions,
                createdAt: serverTimestamp()
            });

            document.getElementById("response").textContent = "Donation saved";
            form.reset();
        } catch (err) {
            console.error("Firestore write failed:", err);
            alert("Failed to save donation");
        }
    });
});