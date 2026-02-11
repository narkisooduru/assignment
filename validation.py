import re
def validate_email(email):
    formatted_email = re.findall(r'[\w\.-]+@[\w\.-]+', email)
    if formatted_email:
        return True
    else:
        return False

def validate_phone(phone):
    pattern = r'^\d{10,13}$'   # allows 10–13 digits
    return re.match(pattern, phone)