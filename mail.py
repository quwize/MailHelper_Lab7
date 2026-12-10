# Проверка корректности почтового адреса
def check_email(email):
    if not email:
        raise ValueError("Пустой почтовый адрес")
    return "@" in email and "." in email.split("@")[-1]

def send_mail(to, text):
    print(f"Письмо для {to}: {text}")
