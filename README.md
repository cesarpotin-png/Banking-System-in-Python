# Banking System — Python

A modular console-based banking system developed in Python, designed to simulate core banking operations while demonstrating Object-Oriented Programming and clean code organization.

## Features

* Create and manage customer accounts
* Deposit and withdraw funds
* Check account balances
* Transfer funds between accounts
* Track transaction history with date and time
* Validate user input and prevent invalid transactions
* Support multiple customer accounts
* Handle insufficient funds and duplicate account numbers

## Project Structure

```text
banking-system/
│
├── main.py
├── modelos.py
├── operaciones.py
├── validaciones.py
├── .gitignore
└── README.md
```

The application is divided into modules according to responsibility:

* **`modelos.py`** — Defines the `Persona` and `Cliente` classes and manages account data and transaction history.
* **`operaciones.py`** — Handles account creation, account searches, transfers, and account management.
* **`validaciones.py`** — Provides reusable functions for validating user input.
* **`main.py`** — Controls the application flow and user interface.

## Technical Concepts

* Object-Oriented Programming (OOP)
* Classes, inheritance, and `super()`
* Custom Python modules
* Lists and dictionaries
* Exception handling
* Input validation
* Date and time management with `datetime`
* Separation of responsibilities

## Future Development

The project is structured to support further improvements, including:

* JSON-based data persistence
* Automatic data loading and saving
* Enhanced transaction management
* Database integration
* Authentication and account security
* Graphical or web-based interfaces

## Purpose

This project demonstrates the progressive development of a Python application, focusing on maintainability, modular design, validation, and practical implementation of programming concepts.
