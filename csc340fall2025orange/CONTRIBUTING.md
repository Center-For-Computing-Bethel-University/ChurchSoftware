Team Orange – Church Donation & Finance System

Thank you for your interest in contributing to this project!

This document explains the guidelines for contributing code, documentation, or suggestions to the Church Donation & Finance System.

1. Code Style Guidelines

All contributors must follow these Java coding standards:

Use clear and consistent naming

Classes → PascalCase

Methods & variables → camelCase

Constants → UPPER_SNAKE_CASE

Indentation: 4 spaces

Keep lines under 120 characters

Write comments when logic is not obvious

Document public methods using Javadoc

2. Project Structure Rules

To maintain clarity and modularity:

GUI code must remain inside GUI-related classes
(GUI.java, FormField.java, RoundedButton.java, etc.)

Validation logic must stay in Validation.java

Database operations belong ONLY in
DatabaseConnection.java and ConnectDatabase.java

No SQL queries inside GUI or validation classes

Keep the /docs folder for all diagrams and documentation

3. Adding New Features

Before adding a new feature:

Open an Issue or Proposal to describe the feature

Wait for approval from at least one team member

Follow existing architecture (GUI → Validation → Data Access → SQLite)

Update documentation if your feature affects the user workflow

4. Submitting Code (Pull Requests)

When submitting changes:

Ensure the code compiles with zero errors

Test all donation entry paths (valid + invalid data)

Include clear commit messages

Reference the issue number if applicable

Do not commit .class files, build files, or IDE files

Pull Request format:

Title: Short and clear title
Description:
- What you changed
- Why the change was needed
- How it was tested

5. Database Guidelines

Do not alter table names without group approval

When adding fields, update:

church_donations.sql

DatabaseConnection.java (INSERT statements)

GUI and validation rules

Maintain foreign key relations

Do not bypass validation to insert data

6. Documentation Requirements

If you contribute:

New features → update /docs/FinalDocumentation

New diagrams → place images in /docs folder

README → update only if behavior or usage changes

7. Communication

Use the following workflow:

Report bugs via Issues

Ask questions in team group chat

Approve changes by at least one other team member before merging

8. License Agreement

By contributing to this project, you agree that your contribution is provided under the MIT License included in this repository.
