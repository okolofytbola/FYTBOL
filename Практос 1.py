
print("Добро пожаловать в калькулятор!")
print("Доступные операции:")
print("1. Арифметические операторы (+, -, *, /, //, %, **)")
print("2. Операторы сравнения (==, !=, >, <, >=, <=)")
print("3. Логические операторы (and, or, not)")
print("4. Операторы принадлежности (in, not in)")
print("5. Операторы тождественности (is, is not)")
print("6. Выход")

choice = input("Выберите тип операторов (1-6): ")

if choice == "1":
    print("Арифметические операторы:")
    print("+ Сложение")
    print("- Вычитание")
    print("* Умножение")
    print("/ Деление")
    print("// Целочисленное деление")
    print("% Остаток от деления")
    print("** Возведение в степень")
    
    operator = input("Выберите оператор: ")
    num1 = input("Введите первое число: ")
    num2 = input("Введите второе число: ")
    
    if num1.isdigit() and num2.isdigit():
        num1 = int(num1)
        num2 = int(num2)
        
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Ошибка: деление на ноль!"
        elif operator == '//':
            if num2 != 0:
                result = num1 // num2
            else:
                result = "Ошибка: деление на ноль!"
        elif operator == '%':
            if num2 != 0:
                result = num1 % num2
            else:
                result = "Ошибка: деление на ноль!"
        elif operator == '**':
            result = num1 ** num2
        else:
            result = "Неверный оператор"
        
        print("Результат:", num1, operator, num2, "=", result)
    else:
        print("Ошибка: введите целые числа!")

elif choice == "2":
    print("Операторы сравнения:")
    print("== Равно")
    print("!= Не равно")
    print("> Больше")
    print("< Меньше")
    print(">= Больше или равно")
    print("<= Меньше или равно")
    
    operator = input("Выберите оператор: ")
    value1 = input("Введите первое значение: ")
    value2 = input("Введите второе значение: ")
    
    if value1.isdigit() and value2.isdigit():
        value1 = int(value1)
        value2 = int(value2)
    
    if operator == '==':
        result = value1 == value2
    elif operator == '!=':
        result = value1 != value2
    elif operator == '>':
        result = value1 > value2
    elif operator == '<':
        result = value1 < value2
    elif operator == '>=':
        result = value1 >= value2
    elif operator == '<=':
        result = value1 <= value2
    else:
        result = "Неверный оператор"
    
    print("Результат:", value1, operator, value2, "=", result)

elif choice == "3":
    print("Логические операторы:")
    print("and (И): Возвращает True, если оба выражения истинны.")
    print("or (ИЛИ): Возвращает True, если хотя бы одно из выражений истинно.")
    print("not (НЕ): Инвертирует значение выражения.")
    
    operator = input("Выберите оператор (and/or/not): ")
    
    if operator == "and":
        print("Введите четыре числа для сравнения:")
        num1 = int(input("Первое число: "))
        num2 = int(input("Второе число: "))
        num3 = int(input("Третье число: "))
        num4 = int(input("Четвертое число: "))
        
        result = (num1 > num2) and (num3 > num4)
        print("(", num1, ">", num2, ") and (", num3, ">", num4, ") =", result)
    
    elif operator == "or":
        print("Введите два числа для сравнения:")
        num1 = int(input("Первое число: "))
        num2 = int(input("Второе число: "))
        num3 = int(input("Третье число: "))
        num4 = int(input("Четвертое число: "))
        
        result = (num1 > num2) or (num3 > num4)
        print("(", num1, ">", num2, ") or (", num3, ">", num4, ") =", result)
    
    elif operator == "not":
        print("Введите два числа для сравнения:")
        num1 = int(input("Первое число: "))
        num2 = int(input("Второе число: "))
        
        result = not (num1 > num2)
        print("not (", num1, ">", num2, ") =", result)
    
    else:
        print("Неверный оператор. Выберите and, or или not")

elif choice == "4":
    print("Операторы принадлежности:")
    print("in - проверяет, есть ли элемент в списке")
    print("not in - проверяет, нет ли элемента в списке")
    
    operator = input("Выберите оператор (in/not in): ")
    
    
    items_input = input("Введите элементы списка через запятую: ")
    items = items_input.split(",")
    
    
    clean_items = []
    for item in items:
        clean_items.append(item.strip())
    
    element = input("Введите элемент для проверки: ")
    
    if operator == "in":
        result = element in clean_items
        print("Результат:", element, "in", clean_items, "=", result)
    elif operator == "not in":
        result = element not in clean_items
        print("Результат:", element, "not in", clean_items, "=", result)
    else:
        print("Неверный оператор")


elif choice == "5":
    print("Операторы тождественности:")
    print("is - проверяет, это тот же самый объект в памяти")
    print("is not - проверяет, это разные объекты в памяти")
    
    
    list1 = [1, 2, 3]
    list2 = [1, 2, 3]  
    list3 = list1       
    
    operator = input("Выберите оператор (is/is not): ")
    
    if operator == "is":
        print("list1 =", list1)
        print("list2 =", list2, "(такое же содержимое, но другой объект)")
        print("list1 is list2 =", list1 is list2)
        
        print("list1 =", list1)
        print("list3 =", list3, "(тот же самый объект)")
        print("list1 is list3 =", list1 is list3)
    
    elif operator == "is not":
        print("list1 =", list1)
        print("list2 =", list2, "(такое же содержимое, но другой объект)")
        print("list1 is not list2 =", list1 is not list2)
        
        print("list1 =", list1)
        print("list3 =", list3, "(тот же самый объект)")
        print("list1 is not list3 =", list1 is not list3)
    
    else:
        print("Неверный оператор")
elif choice == "6":
    print("До свидания!")

else:
    print("Неверный выбор. Введите число от 1 до 6.")