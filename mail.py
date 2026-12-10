# Проверка корректности почтового адреса
def check_email(email):
    if not email:
        raise ValueError("Пустой почтовый адрес")
    return "@" in email and "." in email.split("@")[-1]

def send_mail(to, text):
    if not check_email(to):
        raise ValueError("Некорректный адрес получателя")
    print(f"Письмо для {to}: {text}")
send_mail("deputygeneral@yandex.ru", "Тестовое письмо")
