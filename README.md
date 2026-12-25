# 🔐 Digital Record Management System

## 📌 Project Overview

The Digital Record Management System is a Python-based console application developed using Object-Oriented Programming (OOP). It allows users to manage different types of personal and digital records using CSV file storage.

The application includes login authentication, random password generation, email-based credential delivery, and master-password verification for viewing website passwords.

## 🚀 Features

- Random Password Generation using `secrets` and `string` modules.
- Email-Based Authentication to send generated login credentials.
- Login System with three attempts.
- Master Password Verification before displaying website passwords.
- Add Records under different categories.
- View All Records with website passwords masked.
- Search Records by category and name.
- Update Existing Records.
- Delete Records with confirmation.
- View Categories and their records.
- CSV File Storage for permanent record management.

## 📂 Available Categories

1. Bank
2. Website
3. Personal
4. Card
5. Documents
6. Other

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Concepts:** Object-Oriented Programming (OOP)
- **Modules:**
  - `csv` – CSV file handling
  - `secrets` – Secure random password generation
  - `string` – Character sets for passwords
  - `smtplib` – Email communication
  - `email.message` – Email message creation

## 📁 Project Structure

```text
Digital-Record-Management-System/
│
├── digital_record_management.py
├── digital_records.csv
└── README.md
