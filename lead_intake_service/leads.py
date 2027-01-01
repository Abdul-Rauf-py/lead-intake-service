import csv

MIN_PHONE_DIGITS = 10 
MAX_PHONE_DIGITS = 13

def read_leads(filename):
    try:
        with open (filename , "r") as l:
            reader = csv.DictReader(l)
            return list(reader)
    except FileNotFoundError:
        print("No file was found.")
        return []

def clean_name(name):
    return name.strip().title()

def clean_email(email):
    return email.strip().lower()

def is_valid_email(email):
    email_to_check = clean_email(email)

    if email_to_check.count("@") == 1:
        split_email = email_to_check.split("@")
        the_part_to_check = split_email[1]
        if "." in the_part_to_check:
            return True
        else:
            return False
    else:
        return False

def clean_phone(phone):
    digits = ""
    for num in phone:
        if num.isdigit():
            digits += num
    return digits

def is_valid_phone(phone):
    phone_to_check = clean_phone(phone)
    if len(phone_to_check) < MIN_PHONE_DIGITS or len(phone_to_check) > MAX_PHONE_DIGITS:
        return False
    else:
        return True
    
def validate_lead(lead):
    problems = []

    if clean_name(lead["name"]) == "":
        problems.append("missing name")

    if not is_valid_email(lead["email"]):
        problems.append("invalid email")

    if not is_valid_phone(lead["phone"]):
        problems.append("invalid phone")

    return problems

def process_leads(leadz):
    clean = []
    rejected = []
    seen_emails = set()
    for lead in leadz:
        problems = validate_lead(lead)
        email = clean_email(lead["email"])

        if email in seen_emails:
            problems.append("duplicate")

        if not problems:
            seen_emails.add(email)
            clean.append({"name" : clean_name(lead["name"]) , "email" : email , "phone" : clean_phone(lead["phone"]) , "city" : lead["city"] , "message" : lead["message"]})
        else:
            rejected.append({"name" : clean_name(lead["name"]) , "email" : email , "phone" : clean_phone(lead["phone"]) , "city" : lead["city"] , "message" : lead["message"] , "reason" : ";".join(problems)})
    return clean, rejected


def save_leads(filename , rows):
    if not rows:
        print("There are no leads yet.")
        return None
    else:
        fieldnames = rows[0].keys()
        with open (filename , "w" , newline = "") as file:
            writer = csv.DictWriter(file , fieldnames = fieldnames)
            writer.writeheader()
            writer.writerows(rows)

if __name__ == "__main__":


    leads = read_leads("leads.csv")

    clean, rejected = process_leads(leads)
    save_leads("clean.csv" , clean)
    save_leads("rejected.csv" , rejected)
    print(len(clean), "clean,", len(rejected), "rejected")
    for lead in rejected:
        print(lead["name"], "->", lead["reason"])