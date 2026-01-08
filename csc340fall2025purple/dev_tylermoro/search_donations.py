"""
Donation Search and Filtering System

This module provides functionality to query Firestore for donation data,
filtered by month, year, or category. It is designed to integrate with
the main donation tracker system.

Requires:
    - Firebase Firestore client instance (`db`)
"""

from firebase_admin import firestore
from datetime import datetime

# Reuse the Firestore instance from main app (or initialize if needed)
db = firestore.client()


def get_all_donations():
    """
    Retrieve all donations from Firestore.

    Returns:
        list: A list of dictionaries representing each donation document.
    """
    docs = db.collection("donations").stream()
    return [{**doc.to_dict(), "id": doc.id} for doc in docs]


def filter_donations(category=None, month=None, year=None):
    """
    Retrieve donations filtered by category, month, and/or year.

    Args:
        category (str, optional): Donation category (e.g. "General", "Charity").
        month (int, optional): Month number (1-12).
        year (int, optional): Four-digit year (e.g. 2025).

    Returns:
        list: A list of matching donation documents.
    """
    collection_ref = db.collection("donations")
    query = collection_ref

    # Dynamically apply filters based on provided arguments
    if category:
        query = query.where("where_to", "==", category)
    if month:
        query = query.where("month", "==", month)
    if year:
        query = query.where("year", "==", year)

    results = query.stream()
    return [{**doc.to_dict(), "id": doc.id} for doc in results]


def sort_donations(donations, sort_by="date"):
    """
    Sort a list of donation records.

    Args:
        donations (list): List of donation dictionaries.
        sort_by (str): Field to sort by ('date', 'amount', 'name').

    Returns:
        list: Sorted list of donations.
    """
    if sort_by == "amount":
        return sorted(donations, key=lambda x: float(x.get("donate", 0)), reverse=True)
    elif sort_by == "name":
        return sorted(donations, key=lambda x: x.get("name", "").lower())
    else:
        # Default: sort by timestamp or date fields
        return sorted(donations, key=lambda x: (x.get("year", 0), x.get("month", 0)))

"""
# --- Example usage for testing ---
if __name__ == "__main__":
    print("All donations:")
    all_data = get_all_donations()
    for d in all_data:
        print(d)

    print("\nFiltered by category 'Charity':")
    charity = filter_donations(category="Charity")
    for d in charity:
        print(d)
"""