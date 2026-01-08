# ===========================================================
# Project: Donation Tracker Application
# Author (Original Code): Nathan Kropiewnicki
# Documentation & Handoff Preparation: Tyler Moroni
# ===========================================================
# 
# PURPOSE:
# -----------------------------------------------------------
# This application provides a graphical interface for managing
# donations using CustomTkinter for the GUI and Firebase Firestore
# for data storage. The program allows users to:
#   - Enter and validate donation information
#   - Assign donations to one or multiple categories
#   - View submitted donations (reporting view)
#   - Prepare for future expense-tracking integration
#
# The codebase is organized for clarity and modularity so that
# future developers can easily extend functionality (e.g., adding
# expense tracking, exporting reports, etc.).
#
# -----------------------------------------------------------
# DEPENDENCIES:
# - customtkinter (UI framework built on top of Tkinter)
# - tkinter (standard Python GUI library)
# - firebase_admin (Google Firebase Admin SDK for Python)
# - re (regular expressions for validation)
# - os (file system access)
#
# -----------------------------------------------------------
# FIREBASE REQUIREMENTS:
# - Requires a Firebase project and a service account key.
# - Place `serviceAccountKey.json` or `ServiceAccountKey.json`
#   in the same directory as this script.
#
# -----------------------------------------------------------
# FILE OVERVIEW:
# 1. Firebase Initialization
# 2. GUI Setup (DonationApp class)
# 3. Page Definitions (Donation Form, Reporting, Expenses)
# 4. Input Validation & Firestore Submission
# 5. Program Entry Point
# ===========================================================


# ------------------ IMPORTS ------------------
# =========================================================
# donation_app.py — Donation Tracker + Firebase Auth Embedded
# =========================================================
import os
import re
import time
import threading
import requests
import firebase_admin
from firebase_admin import credentials, firestore
import customtkinter as ctk
from tkinter import messagebox
import tkinter as tk
import base64
from io import BytesIO

# =========================================================
# FIREBASE INITIALIZATION
# =========================================================
db = None

def initialize_firebase():
    """Initialize Firebase connection using local service account key."""
    global db
    try:
        cred_path = "serviceAccountKey.json"
        if not os.path.exists(cred_path):
            cred_path = "ServiceAccountKey.json"

        if not os.path.exists(cred_path):
            raise FileNotFoundError(
                "Firebase service account file not found. "
                "Please add 'serviceAccountKey.json' or 'ServiceAccountKey.json'."
            )

        if not firebase_admin._apps:
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)

        db = firestore.client()
        return True
    except Exception as e:
        print(f"Firebase initialization failed: {e}")
        return False

firebase_available = initialize_firebase()

# =========================================================
# CUSTOMTKINTER GLOBAL SETTINGS
# =========================================================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# =========================================================
# Inline Base64 Trash Icon (placeholder)
# Replace this string with a proper PNG base64 string for a nicer icon.
# The code will attempt to load it; if it fails it will fall back to emoji.
# =========================================================
BASE64_TRASH = (
    # Placeholder 1x1 PNG. Replace with a real trash icon base64 if you'd like.
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4nGNgYAAAAAMAASsJTYQAAAAASUVORK5CYII="
)

# =========================================================
# MAIN APPLICATION CLASS
# =========================================================
class DonationApp(ctk.CTk):
    """Main GUI for the Donation Tracker."""

    def __init__(self):
        super().__init__()

        self.title("Donation Tracker")
        self.geometry("900x560")

        # Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=170, corner_radius=0)
        self.sidebar_frame.pack(side="left", fill="y")

        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="Menu",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.pack(pady=20)

        self.btn_donation = ctk.CTkButton(
            self.sidebar_frame, text="Donations", command=self.show_donation_form
        )
        self.btn_donation.pack(pady=10, fill="x")

        self.btn_reporting = ctk.CTkButton(
            self.sidebar_frame, text="Reporting", command=self.show_reporting
        )
        self.btn_reporting.pack(pady=10, fill="x")

        self.btn_expenses = ctk.CTkButton(
            self.sidebar_frame, text="Expenses", command=self.show_expenses
        )
        self.btn_expenses.pack(pady=10, fill="x")

        # Main content frame
        self.content_frame = ctk.CTkFrame(self, corner_radius=10)
        self.content_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        # Keep a reference to any created tk.PhotoImage to avoid GC
        self._image_refs = {}

        # Track which row currently shows action buttons (so only one shows at a time)
        self._active_row = None
        self._active_row_buttons = None
        # -----------------------------------------------------------

        self.show_donation_form()


    # =========================================================
    # PAGE MANAGEMENT
    # =========================================================
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =========================================================
    # DONATION FORM
    # =========================================================
    def show_donation_form(self):
        self.clear_content()
 
        ctk.CTkLabel(
            self.content_frame,
            text="Donation Form",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=10)
 
        self.entry_name = ctk.CTkEntry(self.content_frame, placeholder_text="Name", width=300)
        self.entry_name.pack(pady=5)
 
        # --- CATEGORY + AMOUNT SECTION ---
        self.category_frame = ctk.CTkFrame(self.content_frame)
        self.category_frame.pack(pady=10)
 
        # Lists to store dropdowns and corresponding amount entries
        self.category_dropdowns = []
        self.category_amounts = []
 
        # Create the + button
        self.add_btn = ctk.CTkButton(
            self.category_frame,
            text="+ Add Category",
            width=150,
            command=self.add_category_dropdown
        )
        # Pack the add_btn now so it's visible even before the first row
        self.add_btn.pack(pady=5)
 
        # Add the first category + donation field
        self.add_category_dropdown()
        # --------------------------------
 
        # Special Instructions
        self.text_instructions = ctk.CTkEntry(
            self.content_frame,
            placeholder_text="Special Instructions (15 words max)",
            width=300
        )
        self.text_instructions.pack(pady=5)
 
        # Submit button
        submit_btn = ctk.CTkButton(self.content_frame, text="Submit Donation", command=self.submit_form)
        submit_btn.pack(pady=10)
 
        self.lbl_response = ctk.CTkLabel(self.content_frame, text="", text_color="blue")
        self.lbl_response.pack(pady=5)
 
    def add_category_dropdown(self):
        """Adds a new category dropdown and amount entry side by side"""
        row_frame = ctk.CTkFrame(self.category_frame)
        row_frame.pack(pady=3, fill="x")
 
        # Category dropdown
        dropdown_var = ctk.StringVar(value="General")
        dropdown = ctk.CTkOptionMenu(
            row_frame,
            values=["General", "Coffee", "Charity", "Food", "Supplies", "Other"],
            variable=dropdown_var,
            width=150
        )
        dropdown.pack(side="left", padx=5)
 
        # Donation amount entry (next to category)
        amount_entry = ctk.CTkEntry(row_frame, placeholder_text="Amount (0.00)", width=120)
        amount_entry.pack(side="left", padx=5)
 
        # Store references
        self.category_dropdowns.append(dropdown_var)
        self.category_amounts.append(amount_entry)
 
        # Move the + button under the newest row
        self.add_btn.pack_forget()
        self.add_btn.pack(pady=5)

    # =========================================================
    # REPORTING
    # =========================================================
    def show_reporting(self):
        """Display reporting table: one visible row per item stored in each donation doc."""
        self.clear_content()
    
        title = ctk.CTkLabel(
            self.content_frame,
            text="Reporting Dashboard",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=10)
    
        if not firebase_available or db is None:
            ctk.CTkLabel(
                self.content_frame,
                text="Firebase not configured. Add serviceAccountKey.json to directory.",
                text_color="red"
            ).pack(pady=20)
            return
    
        # Scrollable container (store as an attribute if you want to reuse elsewhere)
        table_frame = ctk.CTkScrollableFrame(self.content_frame, width=900, height=420)
        table_frame.pack(padx=20, pady=10, fill="both", expand=True)
    
        # Header row
        headers = ["Name", "Amount ($)", "Category", "Instructions", "Edit", "Delete"]
        for i, header in enumerate(headers):
            lbl = ctk.CTkLabel(
                table_frame,
                text=header,
                font=ctk.CTkFont(size=14, weight="bold")
            )
            lbl.grid(row=0, column=i, padx=4, pady=4, sticky="w")
    
        # --- Load donations ---
        try:
            donations = list(db.collection("donations").stream())
    
            if not donations:
                ctk.CTkLabel(
                    self.content_frame,
                    text="No donations found.",
                    text_color="gray"
                ).pack(pady=20)
                return
    
            total_amount = 0.0
            row_index = 1  # start after header
    
            # Iterate each donation document and produce one row per item
            for doc in donations:
                data = doc.to_dict()
                name = data.get("name", "")
                notes = data.get("instructions", "")
                items = data.get("items", [])
    
                # If no items array exists, fall back to old fields
                if not items:
                    # try to show single-line donation doc
                    amount = float(data.get("donate", 0.0))
                    category = data.get("where_to", "")
                    total_amount += amount
    
                    row_frame = ctk.CTkFrame(table_frame, fg_color="transparent")
                    row_frame.grid(row=row_index, column=0, columnspan=6, sticky="w")
    
                    ctk.CTkLabel(row_frame, text=name).grid(row=0, column=0, padx=4, pady=2, sticky="w")
                    ctk.CTkLabel(row_frame, text=f"${amount:.2f}").grid(row=0, column=1, padx=4, pady=2, sticky="w")
                    ctk.CTkLabel(row_frame, text=category).grid(row=0, column=2, padx=4, pady=2, sticky="w")
                    ctk.CTkLabel(row_frame, text=notes).grid(row=0, column=3, padx=4, pady=2, sticky="w")
    
                    # Buttons
                    edit_btn = ctk.CTkButton(row_frame, text="Edit", width=70, height=28,
                                             corner_radius=20, fg_color="#3498DB", hover_color="#2980B9",
                                             text_color="white", command=lambda d_id=doc.id: self.open_edit_popup(d_id))
                    delete_btn = ctk.CTkButton(row_frame, text="🗑️", width=32, height=28,
                                               corner_radius=20, fg_color="#E74C3C", hover_color="#C0392B",
                                               text_color="white", command=lambda d_id=doc.id: self.confirm_delete(d_id, None))
                    edit_btn.grid(row=0, column=4, padx=6, pady=2)
                    delete_btn.grid(row=0, column=5, padx=6, pady=2)
                    edit_btn.grid_remove()
                    delete_btn.grid_remove()
    
                    def on_enter_single(e, row=row_frame, eb=edit_btn, dbtn=delete_btn):
                        eb.grid(); dbtn.grid()
                        self._active_row = row
                        self._active_row_buttons = (eb, dbtn)
    
                    def on_leave_single(e, row=row_frame, eb=edit_btn, dbtn=delete_btn):
                        x, y = self.winfo_pointerx(), self.winfo_pointery()
                        widget = self.winfo_containing(x, y)
                        if not widget or not str(widget).startswith(str(row)):
                            eb.grid_remove(); dbtn.grid_remove()
    
                    row_frame.bind("<Enter>", on_enter_single)
                    row_frame.bind("<Leave>", on_leave_single)
    
                    row_index += 1
                    continue
    
                # If items exist, display one row per item
                for item in items:
                    category = item.get("category", "")
                    amount = float(item.get("amount", 0.0))
                    total_amount += amount
    
                    # Row container
                    row_frame = ctk.CTkFrame(table_frame, fg_color="transparent")
                    row_frame.grid(row=row_index, column=0, columnspan=6, sticky="w")
    
                    # Columns inside the row frame
                    ctk.CTkLabel(row_frame, text=name).grid(row=0, column=0, padx=4, pady=2, sticky="w")
                    ctk.CTkLabel(row_frame, text=f"${amount:.2f}").grid(row=0, column=1, padx=4, pady=2, sticky="w")
                    ctk.CTkLabel(row_frame, text=category).grid(row=0, column=2, padx=4, pady=2, sticky="w")
                    ctk.CTkLabel(row_frame, text=notes).grid(row=0, column=3, padx=4, pady=2, sticky="w")
    
                    # --- Modern rounded buttons ---
                    edit_btn = ctk.CTkButton(
                        row_frame,
                        text="Edit",
                        width=70,
                        height=28,
                        corner_radius=20,
                        fg_color="#3498DB",
                        hover_color="#2980B9",
                        text_color="white",
                        command=lambda d_id=doc.id: self.open_edit_popup(d_id)
                    )
                    edit_btn.grid(row=0, column=4, padx=6, pady=2)
    
                    delete_btn = ctk.CTkButton(
                        row_frame,
                        text="🗑️",
                        width=32,
                        height=28,
                        corner_radius=20,
                        fg_color="#E74C3C",
                        hover_color="#C0392B",
                        text_color="white",
                        command=lambda d_id=doc.id: self.confirm_delete(d_id, None)
                    )
                    delete_btn.grid(row=0, column=5, padx=6, pady=2)
    
                    # Hide initially
                    edit_btn.grid_remove()
                    delete_btn.grid_remove()
    
                    # Hover behavior — only show buttons on the row being hovered
                    def on_enter(event, row=row_frame, ebtn=edit_btn, dbtn=delete_btn):
                        # hide previous active row buttons
                        if self._active_row and self._active_row != row:
                            if self._active_row_buttons:
                                self._active_row_buttons[0].grid_remove()
                                self._active_row_buttons[1].grid_remove()
    
                        ebtn.grid()
                        dbtn.grid()
                        self._active_row = row
                        self._active_row_buttons = (ebtn, dbtn)
    
                    def on_leave(event, row=row_frame, ebtn=edit_btn, dbtn=delete_btn):
                        # Only hide if the mouse fully left the row
                        x, y = self.winfo_pointerx(), self.winfo_pointery()
                        widget = self.winfo_containing(x, y)
    
                        if not widget or not str(widget).startswith(str(row)):
                            ebtn.grid_remove()
                            dbtn.grid_remove()
    
                    row_frame.bind("<Enter>", on_enter)
                    row_frame.bind("<Leave>", on_leave)
    
                    row_index += 1
    
            # Total donations row (placed under the table)
            total_label = ctk.CTkLabel(
                self.content_frame,
                text=f"TOTAL DONATIONS: ${total_amount:.2f}",
                font=ctk.CTkFont(size=18, weight="bold"),
                text_color="green"
            )
            total_label.pack(pady=12)
    
        except Exception as e:
            ctk.CTkLabel(
                self.content_frame,
                text=f"Error loading donations: {e}",
                text_color="red"
            ).pack()

    # =========================================================
    # EXPENSES
    # =========================================================
    def show_expenses(self):
        self.clear_content()
        ctk.CTkLabel(self.content_frame, text="Expenses Tracker",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        ctk.CTkLabel(self.content_frame, text="(Expenses functionality coming soon)").pack(pady=10)

    # =========================================================
    # FORM VALIDATION
    # =========================================================
    def submit_form(self):
        """Validate the form, write donation to Firestore (if available), and update UI."""
        name = self.entry_name.get().strip()
        instructions = self.text_instructions.get().strip()
    
        # Collect all category + amount entries
        donations = []
        for dropdown_var, amount_entry in zip(self.category_dropdowns, self.category_amounts):
            category = dropdown_var.get().strip()
            amount_text = amount_entry.get().strip()
    
            if amount_text == "":
                continue
    
            # Normalize category string
            if isinstance(category, str):
                category = category.strip()
            else:
                category = str(category)
    
            # Validate numeric amount (allow 0.00 to 999999.99 for example)
            if not re.match(r"^\d+(\.\d{1,2})?$", amount_text):
                self.lbl_response.configure(text=f"Invalid amount: '{amount_text}'. Use numbers like 10 or 10.50")
                return
    
            try:
                amount_val = float(amount_text)
            except ValueError:
                self.lbl_response.configure(text=f"Invalid amount: '{amount_text}'")
                return
    
            # Only include positive (or non-negative) donations
            if amount_val < 0:
                self.lbl_response.configure(text="Amounts must be zero or positive.")
                return
    
            donations.append({"category": category, "amount": round(amount_val, 2)})
    
        # Basic form validation
        if not name:
            self.lbl_response.configure(text="Please enter a name.")
            return
    
        if not donations:
            self.lbl_response.configure(text="Please enter at least one donation amount.")
            return
    
        # Compute totals and prepare fields for Firestore
        total_amount = sum(item["amount"] for item in donations)
        # Create a comma-separated categories string, or keep as list if you prefer
        categories_str = ", ".join([item["category"] for item in donations])
    
        doc_data = {
            "name": name,
            "donate": float(round(total_amount, 2)),
            "where_to": categories_str,
            "instructions": instructions,
            "items": donations,          # store detailed items array as well
            "created_at": firestore.SERVER_TIMESTAMP if firebase_available and db is not None else time.time()
        }
    
        # Attempt to write to Firestore (if available)
        if firebase_available and db is not None:
            try:
                db.collection("donations").add(doc_data)
                self.lbl_response.configure(text="Donation submitted successfully!")
                print("Donation submitted to Firestore:", doc_data)
            except Exception as e:
                # If Firestore write fails, show an error but keep app responsive
                self.lbl_response.configure(text=f"Failed to submit to Firestore: {e}")
                print("Firestore write failed:", e)
                return
        else:
            # Firebase not available — show status and print the data for debugging
            self.lbl_response.configure(text="Donation prepared (Firebase not configured).")
            print("Firebase not configured. Donation data:", doc_data)
    
        # Clear form fields and reset UI for next donation
        try:
            self.entry_name.delete(0, tk.END)
            self.text_instructions.delete(0, tk.END)
        except Exception:
            pass
    
        # Clear category rows and re-add initial row
        try:
            # destroy existing category rows (they are children of self.category_frame)
            for widget in self.category_frame.winfo_children():
                widget.destroy()
        except Exception:
            pass
    
        # Reset lists and rebuild the + button
        self.category_dropdowns = []
        self.category_amounts = []
        
        # Recreate the + Add Category button
        self.add_btn = ctk.CTkButton(
            self.category_frame,
            text="+ Add Category",
            width=150,
            command=self.add_category_dropdown
        )
        self.add_btn.pack(pady=5)
        
        # Add the first blank row again
        self.add_category_dropdown()



    # =========================================================
    # EDIT POPUP
    # =========================================================
    def open_edit_popup(self, donation_id):
        """Open a popup window to edit a donation."""
        try:
            doc_ref = db.collection("donations").document(donation_id)
            doc = doc_ref.get()
            if not doc.exists:
                messagebox.showerror("Error", "Donation not found.")
                return
            data = doc.to_dict()
        except Exception as e:
            messagebox.showerror("Error", f"Could not fetch donation: {e}")
            return

        popup = ctk.CTkToplevel(self)
        popup.title("Edit Donation")
        popup.geometry("380x420")
        popup.grab_set()

        # Fields
        name_var = ctk.StringVar(value=data.get("name", ""))
        amount_var = ctk.StringVar(value=str(data.get("donate", 0.0)))
        cats_var = ctk.StringVar(value=data.get("where_to", ""))
        notes_var = ctk.StringVar(value=data.get("instructions", ""))

        ctk.CTkLabel(popup, text="Edit Donation", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=10)

        ctk.CTkLabel(popup, text="Name").pack(pady=(6,0))
        name_entry = ctk.CTkEntry(popup, textvariable=name_var, width=300)
        name_entry.pack(pady=5)

        ctk.CTkLabel(popup, text="Amount").pack(pady=(6,0))
        amount_entry = ctk.CTkEntry(popup, textvariable=amount_var, width=300)
        amount_entry.pack(pady=5)

        ctk.CTkLabel(popup, text="Categories (comma separated)").pack(pady=(6,0))
        cats_entry = ctk.CTkEntry(popup, textvariable=cats_var, width=300)
        cats_entry.pack(pady=5)

        ctk.CTkLabel(popup, text="Instructions").pack(pady=(6,0))
        notes_entry = ctk.CTkEntry(popup, textvariable=notes_var, width=300)
        notes_entry.pack(pady=5)

        # Save Changes Button
        def save_changes():
            new_name = name_var.get().strip()
            new_amount = amount_var.get().strip()
            new_cats = cats_var.get().strip()
            new_notes = notes_var.get().strip()

            if not re.match("^[A-Za-z ]+$", new_name):
                messagebox.showwarning("Validation Error", "Name must only contain letters and spaces.")
                return
            if not re.match(r"^[0-9]+(\.[0-9]{1,2})?$", new_amount):
                messagebox.showwarning("Validation Error", "Donation must be a valid number (0.00)")
                return
            if len(new_notes.split()) > 15:
                messagebox.showwarning("Validation Error", "Instructions must be 15 words or less.")
                return

            try:
                updated = {
                    "name": new_name,
                    "donate": float(new_amount),
                    "where_to": new_cats,
                    "instructions": new_notes
                }
                db.collection("donations").document(donation_id).update(updated)
                messagebox.showinfo("Success", "Donation updated successfully!")
                popup.destroy()
                # Refresh the reporting view
                self.show_reporting()
            except Exception as e:
                messagebox.showerror("Error", f"Could not update donation.\n{e}")

        save_btn = ctk.CTkButton(popup, text="Save Changes", command=save_changes)
        save_btn.pack(pady=18)

    # =========================================================
    # DELETE FLOW
    # =========================================================
    def confirm_delete(self, donation_id, row_frame=None):
        """Ask user to confirm, then delete the donation doc from Firestore."""
        ok = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this donation? This action cannot be undone.")
        if not ok:
            return

        try:
            db.collection("donations").document(donation_id).delete()
            messagebox.showinfo("Deleted", "Donation successfully deleted.")
            # Optionally animate or remove the row_frame, then refresh
            # We'll refresh the whole reporting view to keep things simple
            self.show_reporting()
        except Exception as e:
            messagebox.showerror("Error", f"Could not delete donation.\n{e}")


# =========================================================
# MAIN ENTRY POINT
# =========================================================
if __name__ == "__main__":
    app = DonationApp()
    app.mainloop()

