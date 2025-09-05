import re
from datetime import datetime

users = []
projects = []

def egyptian_phone_valid(phone):
    # Egyptian numbers: start with 010, 011, 012, or 015 and are 11 digits
    return re.fullmatch(r"01[0125][0-9]{8}", phone) is not None

def email_exists(email):
    return any(u['email'] == email for u in users)

def register():
    print("\n--- Registration ---")
    first = input("First Name: ")
    last = input("Last Name: ")
    email = input("Email: ")
    if email_exists(email):
        print("Email already registered.")
        return
    phone = input("Mobile Phone (Egyptian only): ")
    if not egyptian_phone_valid(phone):
        print("Invalid Egyptian phone number.")
        return
    password = input("Password: ")
    confirm = input("Confirm Password: ")
    if password != confirm:
        print("Passwords do not match.")
        return
    users.append({"first": first, "last": last, "email": email, "phone": phone, "password": password, "activated": True})
    print("Registration successful! Please login.")

def login():
    print("\n--- Login ---")
    email = input("Email: ")
    password = input("Password: ")
    user = next((u for u in users if u['email'] == email and u['password'] == password), None)
    if user and user['activated']:
        print(f"Welcome, {user['first']}!")
        return user
    print("Invalid credentials or user not activated.")
    return None

def create_project(user):
    print("\n--- Create Project ---")
    title = input("Title: ")
    details = input("Details: ")
    try:
        target = float(input("Total Target (EGP): "))
    except ValueError:
        print("Invalid target amount.")
        return
    start = input("Start Date (YYYY-MM-DD): ")
    end = input("End Date (YYYY-MM-DD): ")
    try:
        start_date = datetime.strptime(start, "%Y-%m-%d")
        end_date = datetime.strptime(end, "%Y-%m-%d")
        if end_date <= start_date:
            print("End date must be after start date.")
            return
    except ValueError:
        print("Invalid date format.")
        return
    projects.append({"owner": user['email'], "title": title, "details": details, "target": target, "start": start, "end": end})
    print("Project created successfully.")

def view_projects():
    print("\n--- All Projects ---")
    for idx, p in enumerate(projects, 1):
        print(f"{idx}. {p['title']} | {p['details']} | Target: {p['target']} EGP | {p['start']} to {p['end']} | Owner: {p['owner']}")

def edit_project(user):
    view_projects()
    idx = int(input("Project number to edit: ")) - 1
    if idx < 0 or idx >= len(projects) or projects[idx]['owner'] != user['email']:
        print("Invalid project or not your project.")
        return
    print("Leave input blank to keep current value.")
    title = input(f"Title [{projects[idx]['title']}]: ") or projects[idx]['title']
    details = input(f"Details [{projects[idx]['details']}]: ") or projects[idx]['details']
    target = input(f"Target [{projects[idx]['target']}]: ") or projects[idx]['target']
    start = input(f"Start Date [{projects[idx]['start']}]: ") or projects[idx]['start']
    end = input(f"End Date [{projects[idx]['end']}]: ") or projects[idx]['end']
    # (Add date/amount validation if changed)
    projects[idx].update(title=title, details=details, target=float(target), start=start, end=end)
    print("Project updated.")

def delete_project(user):
    view_projects()
    idx = int(input("Project number to delete: ")) - 1
    if idx < 0 or idx >= len(projects) or projects[idx]['owner'] != user['email']:
        print("Invalid project or not your project.")
        return
    projects.pop(idx)
    print("Project deleted.")

def search_by_date():
    date = input("Enter date (YYYY-MM-DD): ")
    print(f"\n--- Projects on {date} ---")
    found = False
    for p in projects:
        if p['start'] <= date <= p['end']:
            print(f"{p['title']} | {p['details']} | Owner: {p['owner']}")
            found = True
    if not found:
        print("No projects found for this date.")

def main():
    current_user = None
    while True:
        if not current_user:
            print("\n1. Register\n2. Login\n3. Exit")
            choice = input("Choose: ")
            if choice == "1":
                register()
            elif choice == "2":
                current_user = login()
            elif choice == "3":
                break
        else:
            print(f"\nLogged in as {current_user['first']}")
            print("1. Create Project\n2. View Projects\n3. Edit Project\n4. Delete Project\n5. Search by Date\n6. Logout")
            choice = input("Choose: ")
            if choice == "1":
                create_project(current_user)
            elif choice == "2":
                view_projects()
            elif choice == "3":
                edit_project(current_user)
            elif choice == "4":
                delete_project(current_user)
            elif choice == "5":
                search_by_date()
            elif choice == "6":
                current_user = None

if __name__ == "__main__":
    main()