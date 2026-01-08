"""
Donation Editing Module

This module provides functionality for modifying existing donation entries
in Firestore. Designed for integration with the Donation Tracker system.

Requires:
    - Firebase Firestore client instance (`db`)
"""

from firebase_admin import firestore

db = firestore.client()


def update_donation(donation_id, updated_data):
    """
    Updates a donation record in Firestore.

    Args:
        donation_id (str): The unique document ID of the donation.
        updated_data (dict): Dictionary of fields to update. Example:
            {
                "name": "John Doe",
                "donate": 200.00,
                "where_to": "Charity",
                "instructions": "Urgent relief",
                "month": 10,
                "year": 2025
            }

    Returns:
        bool: True if update succeeded, False otherwise.
    """
    try:
        donation_ref = db.collection("donations").document(donation_id)
        donation_ref.update(updated_data)
        print(f"Donation {donation_id} updated successfully.")
        return True
    except Exception as e:
        print(f"Error updating donation {donation_id}: {e}")
        return False


def get_donation_by_id(donation_id):
    """
    Retrieve a single donation document by ID.

    Args:
        donation_id (str): Firestore document ID.

    Returns:
        dict | None: Donation data, or None if not found.
    """
    try:
        doc = db.collection("donations").document(donation_id).get()
        if doc.exists:
            return doc.to_dict()
        else:
            print("Donation not found.")
            return None
    except Exception as e:
        print(f"Error fetching donation: {e}")
        return None

"""
# --- Example usage for testing ---
if __name__ == "__main__":
    # Replace with a real document ID
    test_id = "YOUR_DOCUMENT_ID_HERE"

    updated = {
        "donate": 120.50,
        "where_to": "General Fund",
        "instructions": "Revised entry after verification."
    }

    if update_donation(test_id, updated):
        print("Updated record:", get_donation_by_id(test_id))
"""