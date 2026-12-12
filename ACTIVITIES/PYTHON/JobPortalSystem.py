
import json
import os

FILE_NAME = "job_portal.json"

def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return {"jobs": []}

    return {"jobs": []}

def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

data = load_data()

def add_job():
    print("\n===== ADD JOB VACANCY =====")

    title = input("Enter job title: ").strip()
    company = input("Enter company name: ").strip()
    location = input("Enter job location: ").strip()
    salary = input("Enter salary: ").strip()

    if not title or not company or not location or not salary:
        print("All fields are required.")
        return

    job = {
        "title": title,
        "company": company,
        "location": location,
        "salary": salary,
        "applicants": []
    }

    data["jobs"].append(job)
    save_data()

    print("Job vacancy added successfully!")

def view_jobs():
    print("\n===== AVAILABLE JOBS =====")

    if not data["jobs"]:
        print("No job vacancies available.")
        return

    for index, job in enumerate(data["jobs"], start=1):
        print(f"\nJob #{index}")
        print(f"Title: {job['title']}")
        print(f"Company: {job['company']}")
        print(f"Location: {job['location']}")
        print(f"Salary: {job['salary']}")
        print(f"Applicants: {len(job['applicants'])}")

def search_job():
    search = input("\nEnter job title: ").strip().lower()

    found = False

    for job in data["jobs"]:
        if search in job["title"].lower():
            print(f"\nTitle: {job['title']}")
            print(f"Company: {job['company']}")
            print(f"Location: {job['location']}")
            print(f"Salary: {job['salary']}")
            found = True

    if not found:
        print("Job not found.")

def apply_job():
    view_jobs()

    if not data["jobs"]:
        return

    try:
        number = int(input("\nEnter job number to apply for: "))

        if not 1 <= number <= len(data["jobs"]):
            print("Invalid job number.")
            return

        applicant = input("Enter your full name: ").strip()
        email = input("Enter your email address: ").strip()

        if not applicant or not email:
            print("All fields are required.")
            return

        job = data["jobs"][number - 1]

        for existing in job["applicants"]:
            if existing["email"].lower() == email.lower():
                print("You have already applied for this job.")
                return

        job["applicants"].append({
            "name": applicant,
            "email": email
        })

        save_data()
        print("Application submitted successfully!")

    except ValueError:
        print("Please enter a valid number.")

def view_applicants():
    view_jobs()

    if not data["jobs"]:
        return

    try:
        number = int(input("\nEnter job number: "))

        if not 1 <= number <= len(data["jobs"]):
            print("Invalid job number.")
            return

        job = data["jobs"][number - 1]

        print(f"\n===== APPLICANTS FOR {job['title']} =====")

        if not job["applicants"]:
            print("No applicants yet.")
            return

        for index, applicant in enumerate(job["applicants"], start=1):
            print(f"\nApplicant #{index}")
            print(f"Name: {applicant['name']}")
            print(f"Email: {applicant['email']}")

    except ValueError:
        print("Please enter a valid number.")

def delete_job():
    view_jobs()

    if not data["jobs"]:
        return

    try:
        number = int(input("\nEnter job number to delete: "))

        if 1 <= number <= len(data["jobs"]):
            deleted = data["jobs"].pop(number - 1)
            save_data()
            print(f"{deleted['title']} deleted successfully!")
        else:
            print("Invalid job number.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n===== JOB PORTAL SYSTEM =====")
        print("1. Add Job")
        print("2. View Jobs")
        print("3. Search Job")
        print("4. Apply for Job")
        print("5. View Applicants")
        print("6. Delete Job")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_job()
        elif choice == "2":
            view_jobs()
        elif choice == "3":
            search_job()
        elif choice == "4":
            apply_job()
        elif choice == "5":
            view_applicants()
        elif choice == "6":
            delete_job()
        elif choice == "7":
            print("Thank you for using Job Portal System!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
