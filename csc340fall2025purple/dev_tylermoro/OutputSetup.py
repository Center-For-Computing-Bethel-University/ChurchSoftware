"""
donation_reports.py

This module provides utility functions for generating summarized donation reports
from a relational database using SQLAlchemy ORM. It defines two reporting functions:

1. get_monthly_donations(session)
   - Returns total donation amounts per church per month.

2. get_yearly_donations(session)
   - Returns total donation amounts per church per year.

Both functions assume the existence of two SQLAlchemy models:
- Church (with fields: church_id, name)
- Donation (with fields: church_id, donation_date, amount)
"""

from sqlalchemy import func, extract
from sqlalchemy.orm import Session

# ---------------------------------------------------------------------
# Function: get_monthly_donations
# ---------------------------------------------------------------------
def get_monthly_donations(session: Session):
    """
    Generate a summary of total donations per church for each month.

    Parameters
    ----------
    session : sqlalchemy.orm.Session
        The active SQLAlchemy session connected to the database.

    Returns
    -------
    list[tuple]
        A list of tuples where each tuple contains:
        - church_name (str): The name of the church
        - month (str): The month in "YYYY-MM" format
        - total_donations (float): The total donation amount for that month

    Example Output
    --------------
    [
        ('Grace Church', '2025-01', 1200.00),
        ('Grace Church', '2025-02', 980.00),
        ('Faith Chapel', '2025-01', 550.00)
    ]

    Notes
    -----
    - Uses SQL aggregate functions to compute the sum of donations grouped
      by church and month.
    - Uses `func.extract` to extract year and month parts from the donation date.
    - Uses `func.lpad` to ensure that single-digit months are zero-padded
      (e.g., "2025-01" instead of "2025-1").
    """

    # The query builds a SELECT statement that aggregates donation data
    query = (
        session.query(
            # Label the church name column for clarity in results
            Church.name.label("church_name"),

            # Construct a "YYYY-MM" formatted month string using SQL functions
            func.concat(
                func.extract('year', Donation.donation_date), '-',  # Extract year
                func.lpad(func.extract('month', Donation.donation_date), 2, '0')  # Zero-pad month
            ).label("month"),

            # Calculate total donation amount for each church and month
            func.sum(Donation.amount).label("total_donations")
        )
        # Join Church and Donation tables on matching church_id values
        .join(Church, Church.church_id == Donation.church_id)

        # Group results by church name and month to compute separate totals
        .group_by(Church.name, "month")

        # Sort the results in ascending order of month
        .order_by("month")
    )

    # Execute the query and return all resulting rows
    return query.all()


# ---------------------------------------------------------------------
# Function: get_yearly_donations
# ---------------------------------------------------------------------
def get_yearly_donations(session: Session):
    """
    Generate a summary of total donations per church for each year.

    Parameters
    ----------
    session : sqlalchemy.orm.Session
        The active SQLAlchemy session connected to the database.

    Returns
    -------
    list[tuple]
        A list of tuples where each tuple contains:
        - church_name (str): The name of the church
        - year (int): The year (e.g., 2025)
        - total_donations (float): The total donation amount for that year

    Example Output
    --------------
    [
        ('Grace Church', 2024, 13200.00),
        ('Grace Church', 2025, 9800.00),
        ('Faith Chapel', 2025, 4550.00)
    ]

    Notes
    -----
    - Similar to get_monthly_donations, but aggregates at the yearly level.
    - Uses SQL `extract('year', ...)` to group donations by year.
    """

    query = (
        session.query(
            Church.name.label("church_name"),

            # Extract the year part from the donation date
            extract('year', Donation.donation_date).label("year"),

            # Sum of donations for that church and year
            func.sum(Donation.amount).label("total_donations")
        )
        .join(Church, Church.church_id == Donation.church_id)
        .group_by(Church.name, "year")
        .order_by("year")
    )

    return query.all()
