import csv
import secrets
import smtplib
import string
from email.message import EmailMessage


class SecurityManager:
    def __init__(self):
        self.username = "admin"
        self.password = ""
        self.master_password = ""
        self.user_email = "mb6363855034@gmail.com"

    def generate_password(self, length):
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        return "".join(secrets.choice(characters) for _ in range(length))

    def setup_credentials(self):
        self.password = self.generate_password(12)
        self.master_password = self.generate_password(16)

        try:
            self.send_credentials()
            return True
        except Exception as error:
            print("Email sending failed:", error)
            print("Login cancelled!")
            return False

    def send_credentials(self):
        sender_email = "mb6363855034@gmail.com"
        app_password = "qihh omgp quqw tiod"

        message = EmailMessage()
        message["Subject"] = "Digital Record Management - Login Credentials"
        message["From"] = sender_email
        message["To"] = self.user_email
        message.set_content(
            f"""
Welcome to Digital Record Management System!

Username: {self.username}
Login Password: {self.password}
Master Password: {self.master_password}

Keep these credentials safe.
"""
        )

        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as server:
            server.login(sender_email, app_password)
            server.send_message(message)

        print("\nCredentials sent successfully!")

    def login(self):
        print("\n===== DIGITAL RECORD MANAGEMENT SYSTEM =====")

        for attempt in range(3):
            username = input("\nEnter username: ")
            password = input("Enter password: ")

            if username == self.username and password == self.password:
                print("\nLogin successful!")
                return True

            print("\nInvalid username or password!")
            print("Attempts remaining:", 2 - attempt)

        print("\nMaximum login attempts reached!")
        return False

    def verify_master_password(self):
        for attempt in range(3):
            password = input("Enter master password: ")

            if password == self.master_password:
                print("\nMaster password verified!")
                return True

            print("Incorrect master password!")
            print("Attempts remaining:", 2 - attempt)

        print("\nMaximum master password attempts reached!")
        return False


class DigitalRecordManagement(SecurityManager):
    def __init__(self):
        super().__init__()
        self.data = {}
        self.filename = "digital_records.csv"

    def open_file(self):
        try:
            with open(self.filename, "r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    category = row["category"]
                    name = row["name"]
                    field = row["field"]
                    value = row["value"]

                    self.data.setdefault(category, {})
                    self.data[category].setdefault(name, {})
                    self.data[category][name][field] = value

            print("\nRecords loaded successfully!")
        except FileNotFoundError:
            print("\nNew CSV record file created!")
            self.save_records()

        return True

    def save_records(self):
        with open(self.filename, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["category", "name", "field", "value"],
            )
            writer.writeheader()

            for category, names in self.data.items():
                for name, fields in names.items():
                    for field, value in fields.items():
                        writer.writerow({
                            "category": category,
                            "name": name,
                            "field": field,
                            "value": value,
                        })

    def add_record(self):
        print("""
            ========== AVAILABLE CATEGORIES ==========
            1. Bank
            2. Website
            3. Personal
            4. Card
            5. Documents
            6. Other
        """)

        category = input("Enter category name: ").capitalize()
        valid_categories = ["Bank", "Website", "Personal", "Card", "Documents", "Other"]

        if category not in valid_categories:
            print("Invalid category!")
            return

        name = input("Enter record name: ")
        self.data.setdefault(category, {})

        if name in self.data[category]:
            print("Record already exists!")
            return

        record = {}

        if category == "Bank":
            record["Account Holder"] = input("Enter account holder name: ")
            record["Bank Name"] = input("Enter bank name: ")
            record["Account Number"] = input("Enter account number: ")
            record["IFSC Code"] = input("Enter IFSC code: ")
        elif category == "Website":
            record["Website Link"] = input("Enter website link: ")
            record["Email"] = input("Enter email: ")
            record["Password"] = input("Enter website password: ")
        elif category == "Personal":
            record["Full Name"] = input("Enter full name: ")
            record["Date of Birth"] = input("Enter date of birth: ")
            record["Phone Number"] = input("Enter phone number: ")
            record["Email"] = input("Enter email: ")
        elif category == "Card":
            record["Card Holder"] = input("Enter card holder name: ")
            record["Card Type"] = input("Enter card type: ")
            record["Card Number"] = input("Enter card number: ")
            record["Expiry Date"] = input("Enter expiry date: ")
        elif category == "Documents":
            record["Document Name"] = input("Enter document name: ")
            record["Document Number"] = input("Enter document number: ")
            record["Issue Date"] = input("Enter issue date: ")
        else:
            record["Description"] = input("Enter description: ")
            record["Details"] = input("Enter details: ")

        self.data[category][name] = record
        self.save_records()
        print("\nRecord added successfully!")

    def show_records(self):
        if not self.data:
            print("\nNo records available!")
            return

        print("\n========== ALL RECORDS ==========")

        for category, names in self.data.items():
            print("\nCategory:", category)

            for name, fields in names.items():
                print("\nRecord Name:", name)

                for field, value in fields.items():
                    if field == "Password":
                        value = "*" * len(value)
                    print(field + ":", value)

    def search_record(self):
        category = input("\nEnter category: ").capitalize()

        if category not in self.data:
            print("Category not found!")
            return

        name = input("Enter record name: ")

        if name not in self.data[category]:
            print("Record not found!")
            return

        for field, value in self.data[category][name].items():
            if field == "Password":
                value = "*" * len(value)
            print(field + ":", value)

    def update_record(self):
        category = input("\nEnter category: ").capitalize()

        if category not in self.data:
            print("Category not found!")
            return

        name = input("Enter record name: ")

        if name not in self.data[category]:
            print("Record not found!")
            return

        for field in self.data[category][name]:
            print("-", field)

        field = input("\nEnter field name to update: ")

        if field not in self.data[category][name]:
            print("Field not found!")
            return

        self.data[category][name][field] = input("Enter new value: ")
        self.save_records()
        print("\nRecord updated successfully!")

    def delete_record(self):
        category = input("\nEnter category: ").capitalize()

        if category not in self.data:
            print("Category not found!")
            return

        name = input("Enter record name: ")

        if name not in self.data[category]:
            print("Record not found!")
            return

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            del self.data[category][name]

            if not self.data[category]:
                del self.data[category]

            self.save_records()
            print("\nRecord deleted successfully!")
        else:
            print("Deletion cancelled!")

    def view_categories(self):
        if not self.data:
            print("\nNo categories available!")
            return

        for category, names in self.data.items():
            print("\n", category)

            for name in names:
                print(" -", name)

    def show_password(self):
        if "Website" not in self.data:
            print("\nNo website records available!")
            return

        name = input("\nEnter website name: ")

        if name not in self.data["Website"]:
            print("Website record not found!")
            return

        if "Password" not in self.data["Website"][name]:
            print("Password not available!")
            return

        if self.verify_master_password():
            print("\nWebsite Password:",
                  self.data["Website"][name]["Password"])

    def menu(self):
        while True:
            print("""
                ========== DIGITAL RECORD MANAGEMENT ==========
                1. Add Record
                2. Show Records
                3. Search Record
                4. Update Record
                5. Delete Record
                6. View Categories
                7. Show Website Password
                8. Exit
            """)

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_record()
            elif choice == "2":
                self.show_records()
            elif choice == "3":
                self.search_record()
            elif choice == "4":
                self.update_record()
            elif choice == "5":
                self.delete_record()
            elif choice == "6":
                self.view_categories()
            elif choice == "7":
                self.show_password()
            elif choice == "8":
                print("\nThank you for using Digital Record Management System!")
                break
            else:
                print("Invalid choice! Please try again.")


obj = DigitalRecordManagement()

if obj.setup_credentials():
    if obj.login():
        if obj.open_file():
            obj.menu()
        else:
            print("Unable to open records!")
    else:
        print("Access denied!")
