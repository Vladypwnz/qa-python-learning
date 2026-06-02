import pytest               #Импортируем пайтест
def check_access(age):      #Основная функция
    if 0 < age < 18:
        return "Доступ запрещен"
    elif 18 <= age <= 65:
        return "Доступ разрешен"
    elif age > 65:
        return "Уже поздно для этого"
    else:
        return "Ошибка: некорректный возраст"
    #Запускаем параметризацию
@pytest.mark.parametrize("age, expected_result", [
    (17, "Доступ запрещен"),
    (25, "Доступ разрешен"),
    (70, "Уже поздно для этого"),
    (-5, "Ошибка: некорректный возраст")
])
#Функция для автотеста
def test_access_evaluation(age, expected_result):
    assert check_access(age) == expected_result