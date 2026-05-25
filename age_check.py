banned_users = ["Admin", "User123", "Hackerman"]
name = input("Введите ваше имя: ")
if name in banned_users:
    print("Ваш аккаунт заблокирован!")

age = int(input("Введите ваш возраст: "))
if 0 < age < 18:
    print("Доступ запрещен")
elif 18 <= age <= 65:
    print("Доступ разрешен")
elif age > 65:
    print("Уже поздно для этого")
else:
    print("Ошибка: некорректный возраст")

ages_to_test = [15, 18, 25, 65, 70, 0, -5]
for ages_to_test in age:
    print(f"Возраст {age}: Доступ разрешен")