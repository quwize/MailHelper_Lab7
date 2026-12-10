def check_email(email):
    return "@" in email and "." in email.split("@")[-1]
