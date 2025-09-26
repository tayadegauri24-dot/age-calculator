from datetime import datetime

def calculate_age(birth_date):
    today = datetime.today()
    age_years = today.year - birth_date.year
    # Adjust if birthday hasn't occurred yet this year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age_years -= 1
    return age_years

def main():
    while True:
        dob_input = input("Enter your Date of Birth (DD-MM-YYYY): ")
        try:
            birth_date = datetime.strptime(dob_input, "%d-%m-%Y")
            if birth_date > datetime.today():
                print("Future dates are not allowed. Try again.")
                continue

            age = calculate_age(birth_date)
            print(f"\n🎉 You are {age} years old.")

            # Optional: months and days
            today = datetime.today()
            months = (today.year - birth_date.year) * 12 + today.month - birth_date.month
            days = (today - birth_date).days
            print(f"(That's about {months} months or {days} days old!)")

            # Optional birthday wish
            if today.day == birth_date.day and today.month == birth_date.month:
                print("🎂 Happy Birthday! 🎉")

            # Next birthday countdown
            next_birthday = birth_date.replace(year=today.year)
            if next_birthday < today:
                next_birthday = next_birthday.replace(year=today.year + 1)
            days_left = (next_birthday - today).days
            print(f"⏳ Days left until your next birthday: {days_left}\n")

        except ValueError:
            print("Invalid format! Please use DD-MM-YYYY.")
            continue

        again = input("Do you want to calculate another age? (yes/no): ").strip().lower()
        if again != 'yes':
            break

if __name__ == "__main__":
    main()
