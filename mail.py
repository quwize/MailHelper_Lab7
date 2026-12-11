# Проверка корректности почтового адреса
def check_email(email):
    if not email:
        raise ValueError("Пустой почтовый адрес")
    return "@" in email and "." in email.split("@")[-1]

# Имитация отправки электронного письма
def send_mail(to, text):
    if not check_email(to):
        raise ValueError("Некорректный адрес получателя")
    if not text or not text.strip():
        raise ValueError("Текст письма не может быть пустым")
    print(f"Письмо для {to}: {text}")

send_mail("mosina-t1@mail.ru", "Мы очень старались! Выполнили: Галеев Артемий, Кудрявцев Дмитрий")