"""
models.py

This module defines the SQLAlchemy ORM models used for managing church donation data.

The schema represents a relational structure with the following entities:
- Church: Represents a church organization.
- DonationCategory: Represents categories of donations (e.g., Tithes, Missions, Building Fund).
- Donor: Represents individual donors who make contributions.
- Donation: Represents a specific donation transaction, linking donors, churches, and categories.

Each class inherits from the SQLAlchemy Declarative Base, enabling ORM-based querying
and relationships between entities.
"""

from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

# ---------------------------------------------------------------------
# Base class for all ORM models
# ---------------------------------------------------------------------
# `declarative_base()` creates a base class that all models will inherit from.
# It provides the foundation for SQLAlchemy to map Python classes to database tables.
Base = declarative_base()

# ---------------------------------------------------------------------
# Church Model
# ---------------------------------------------------------------------
class Church(Base):
    """
    Represents a church organization that receives donations.

    Attributes
    ----------
    church_id : int
        Primary key identifying the church.
    name : str
        The church's name.
    city : str
        The city where the church is located.
    state : str
        The state where the church is located.
    """

    __tablename__ = 'church'  # Table name in the database

    # Define columns
    church_id = Column(Integer, primary_key=True)      # Unique identifier
    name = Column(String(100))                         # Church name
    city = Column(String(100))                         # Church city
    state = Column(String(100))                        # Church state


# ---------------------------------------------------------------------
# DonationCategory Model
# ---------------------------------------------------------------------
class DonationCategory(Base):
    """
    Represents a category or type of donation.

    Attributes
    ----------
    category_id : int
        Primary key identifying the category.
    name : str
        The category name (e.g., 'Tithe', 'Offering', 'Mission Fund').
    """

    __tablename__ = 'donationcategory'

    category_id = Column(Integer, primary_key=True)     # Unique identifier
    name = Column(String(100))                          # Name of the donation category


# ---------------------------------------------------------------------
# Donor Model
# ---------------------------------------------------------------------
class Donor(Base):
    """
    Represents a donor who makes contributions to a church.

    Attributes
    ----------
    donor_id : int
        Primary key identifying the donor.
    name : str
        The donor's full name.
    email : str
        The donor's email address (optional).
    """

    __tablename__ = 'donor'

    donor_id = Column(Integer, primary_key=True)        # Unique identifier
    name = Column(String(100))                          # Donor name
    email = Column(String(100))                         # Donor email address


# ---------------------------------------------------------------------
# Donation Model
# ---------------------------------------------------------------------
class Donation(Base):
    """
    Represents an individual donation transaction.

    This table establishes relationships between donors, churches, and categories.

    Attributes
    ----------
    donation_id : int
        Primary key identifying the donation.
    donor_id : int
        Foreign key referencing the Donor table.
    church_id : int
        Foreign key referencing the Church table.
    category_id : int
        Foreign key referencing the DonationCategory table.
    amount : Decimal
        The donation amount (precision: 10, scale: 2).
    donation_date : datetime.date
        The date of the donation.

    Relationships
    -------------
    donor : Donor
        SQLAlchemy relationship to access donor details.
    church : Church
        SQLAlchemy relationship to access church details.
    category : DonationCategory
        SQLAlchemy relationship to access donation category details.
    """

    __tablename__ = 'donation'

    # Columns
    donation_id = Column(Integer, primary_key=True)          # Unique donation record ID
    donor_id = Column(Integer, ForeignKey('donor.donor_id')) # Donor reference
    church_id = Column(Integer, ForeignKey('church.church_id')) # Church reference
    category_id = Column(Integer, ForeignKey('donationcategory.category_id')) # Category reference
    amount = Column(DECIMAL(10, 2))                          # Donation amount with two decimal places
    donation_date = Column(Date)                             # Date when the donation occurred

    # ORM Relationships (allows accessing linked objects directly)
    donor = relationship('Donor')                            # Access donor via donation.donor
    church = relationship('Church')                          # Access church via donation.church
    category = relationship('DonationCategory')               # Access category via donation.category
