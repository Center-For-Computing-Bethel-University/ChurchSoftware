# **CSC340 Software Engineering Theory - Bethel University**

## Team Project (Team Orange/C): Church Donation and Finance System

## Team Members:
  - Abraham Guernsey
  - Kane McCrory
  - Aaron Douglass
  - Orlando David
  - Erwin Cano

## Project Status

The complete project and maintance mode for the course submission posts. Future enhancements may be contributed by any team member

## Summary and Purpose

The Church Donation & Fiannce System is a Java + SSQLite application designed to help Churches ensure they track financial donations. The system simplifies data entry, ensures validation of rules and ensures long-term data integrity.

# Requirements
- Java 17+
- SQLite JDBC driver (sqlite-jdbc-3.50.3.0.jar)
- IntelliJ

# Installation
- Download Zip file from GitHub
- Extract code files from Zip
- Insert files into new IntelliJ project
- In IntelliJ, go to File -> Project Structure… -> Modules ->  + -> JARs or Directories -> locate sqlite-jdbc-3.50.3.0.jar and add that -> - Apply
- Open CMD and cd to your project directory -> src -> Database
- Run: sqlite3 church_donations
- Run: .read FileaPathOfDatabase\church_donations.sql
- Run: .tables to validate that the donations db is there
- Project should now be available to run and test with


## Running the application

1. Run the main java
2. Sign the donation form
- name 
- amount
- date
- payment method
3. Submit the entry
4. View confirmation or error messages

## System Components

| Component         | Description                                                     |
|------------------ |-----------------------------------------------------------------|
| GUI Layer         | Swing interface for donation entry and visual feedback          |
| Validation Layer  | Ensures all fields meet required formats, rules,and constraints |
| Data Access Layer | JDBC connection for SQLite operations and SQL query execution   |
| SQLite Database   | Stores donors and donations, applying constraints and PK-FK     |

## Links
Project Repository: 
https://github.com/Center-For-Computing-Bethel-University/csc340fall2025orange

Sqlite3:
https://sqlite.org

JDBC Driver (SQLite):
https://github.com/xerial/sqlite-jdbc

Bethel University CSC340 Course Page:
https://betheluniversity.instructure.com/courses/25876

Intellij IDEA: 
https://www.jetbrains.com/idea/
