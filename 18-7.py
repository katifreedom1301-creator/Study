import random

students = ['Аполлон', 'Ярослав', 'Александра', 'Дарья', 'Ангелина', 'Варвара', 'Мария']
students.sort()
classes = ['Математика', 'Русский язык', 'Информатика', 'Английский язык', 'История']
students_marks = {}
for student in students:
    students_marks[student] = {}
    for class_ in classes:
        marks = [random.randint(1, 5) for i in range(3)]
        students_marks[student][class_] = marks

while True:
    print('''
    ЭЛЕКТРОННЫЙ ДНЕВНИК
    ===================
    1. Показать всех учеников и предметы
    2. Показать все оценки
    3. Добавить оценку ученику
    4. Удалить оценку ученика
    5. Редактировать оценку ученика
    6. Показать оценки конкретного ученика
    7. Средний балл ученика по всем предметам вместе 
    8. Средний балл ученика по конкретному предмету
    9. Добавить нового ученика
    10. Удалить ученика
    11. Добавить новый предмет
    12. Удалить предмет
    13. Средний балл по предмету (все ученики)
    14. Лучший ученик по предмету
    15. Выход
    ''')
    
    command = int(input("Выберите команду (1-15): "))
    
    # КОМАНДА 1: Показать всех учеников и предметы
    if command == 1:
        print("\nУЧЕНИКИ:", students)
        print("ПРЕДМЕТЫ:", classes)
    
    # КОМАНДА 2: Показать все оценки
    elif command == 2:
        print("\nВСЕ ОЦЕНКИ:")
        for student in students:
            print(f"\n{student}:")
            for class_ in classes:
                print(f"  {class_}: {students_marks[student][class_]}")
    
    # КОМАНДА 3: Добавить оценку ученику
    elif command == 3:
        print("\nДОБАВИТЬ ОЦЕНКУ")
        student = input("Имя ученика: ")
        class_ = input("Предмет: ")
        # Проверка на сразу оба условия
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            mark = int(input("Оценка (1-5): "))
            if 1 <= mark <= 5:
                students_marks[student][class_].append(mark)
                print(f"Для {student} по предмету {class_} добавлена оценка {mark}")
            else:
                print("ОШИБКА: оценка должна быть от 1 до 5")
        else:
            print("ОШИБКА: неверное имя ученика или название предмета")
    
    # КОМАНДА 4: Удалить оценку ученика
    elif command == 4:
        print("\nУДАЛИТЬ ОЦЕНКУ")
        student = input("Имя ученика: ")
        class_ = input("Предмет: ")
        
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            if students_marks[student][class_]:
                print(f"Оценки {student} по {class_}: {students_marks[student][class_]}")
                index = int(input("Номер оценки для удаления (начиная с 0): "))
                if 0 <= index < len(students_marks[student][class_]):
                    removed = students_marks[student][class_].pop(index)
                    print(f"Удалена оценка {removed}")
                else:
                    print("ОШИБКА: неверный номер оценки")
            else:
                print("ОШИБКА: у ученика нет оценок по этому предмету")
        else:
            print("ОШИБКА: неверное имя ученика или название предмета")
    
    # КОМАНДА 5: Редактировать оценку ученика
    elif command == 5:
        print("\nРЕДАКТИРОВАТЬ ОЦЕНКУ")
        student = input("Имя ученика: ")
        class_ = input("Предмет: ")
        
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            if students_marks[student][class_]:
                print(f"Оценки {student} по {class_}: {students_marks[student][class_]}")
                index = int(input("Номер оценки для изменения (начиная с 0): "))
                if 0 <= index < len(students_marks[student][class_]):
                    new_mark = int(input("Новая оценка (1-5): "))
                    if 1 <= new_mark <= 5:
                        old_mark = students_marks[student][class_][index]
                        students_marks[student][class_][index] = new_mark
                        print(f"Изменена оценка {old_mark} на {new_mark}")
                    else:
                        print("ОШИБКА: оценка должна быть от 1 до 5")
                else:
                    print("ОШИБКА: неверный номер оценки")
            else:
                print("ОШИБКА: у ученика нет оценок по этому предмету")
        else:
            print("ОШИБКА: неверное имя ученика или название предмета")
    
    # КОМАНДА 6: Показать оценки конкретного ученика
    elif command == 6:
        print("\nОЦЕНКИ УЧЕНИКА")
        student = input("Имя ученика: ")
        
        if student in students_marks.keys():
            print(f"\nОЦЕНКИ УЧЕНИКА {student}:")
            for class_ in classes:
                print(f"  {class_}: {students_marks[student][class_]}")
        else:
            print("ОШИБКА: неверное имя ученика")
    
    # КОМАНДА 7: Средний балл ученика по всем предметам вместе
    elif command == 7:
        print("\nСРЕДНИЙ БАЛЛ УЧЕНИКА")
        student = input("Имя ученика: ")
        
        if student in students_marks.keys():
            total_marks = 0
            total_count = 0
            
            for class_ in classes:
                marks = students_marks[student][class_]
                if marks:
                    total_marks += sum(marks)
                    total_count += len(marks)
            
            if total_count > 0:
                average = total_marks / total_count
                print(f"Средний балл {student}: {average:.2f}")
            else:
                print(f"У {student} нет оценок")
        else:
            print("ОШИБКА: неверное имя ученика")
    
    # КОМАНДА 8: Средний балл ученика по конкретному предмету
    elif command == 8:
        print("\nСРЕДНИЙ БАЛЛ ПО ПРЕДМЕТУ")
        student = input("Имя ученика: ")
        class_ = input("Предмет: ")
        
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            marks = students_marks[student][class_]
            if marks:
                average = sum(marks) / len(marks)
                print(f"Средний балл {student} по {class_}: {average:.2f}")
            else:
                print(f"У {student} нет оценок по {class_}")
        else:
            print("ОШИБКА: неверное имя ученика или название предмета")
    
    # КОМАНДА 9: Добавить нового ученика
    elif command == 9:
        print("\nДОБАВИТЬ УЧЕНИКА")
        name = input("Имя нового ученика: ")
        
        if name not in students:
            students.append(name)
            students.sort()
            students_marks[name] = {}
            for class_ in classes:
                students_marks[name][class_] = []
            print(f"Добавлен ученик {name}")
        else:
            print("ОШИБКА: ученик уже существует")
    
    # КОМАНДА 10: Удалить ученика
    elif command == 10:
        print("\nУДАЛИТЬ УЧЕНИКА")
        student = input("Имя ученика для удаления: ")
        
        if student in students:
            students.remove(student)
            del students_marks[student]
            print(f"Ученик {student} удален")
        else:
            print("ОШИБКА: ученик не найден")
    
    # КОМАНДА 11: Добавить новый предмет
    elif command == 11:
        print("\nДОБАВИТЬ ПРЕДМЕТ")
        subject = input("Название нового предмета: ")
        
        if subject not in classes:
            classes.append(subject)
            for student in students:
                students_marks[student][subject] = [random.randint(2, 5) for _ in range(3)]
            print(f"Добавлен предмет {subject}")
        else:
            print("ОШИБКА: предмет уже существует")
    
    # КОМАНДА 12: Удалить предмет
    elif command == 12:
        print("\nУДАЛИТЬ ПРЕДМЕТ")
        subject = input("Название предмета для удаления: ")
        
        if subject in classes:
            classes.remove(subject)
            for student in students:
                del students_marks[student][subject]
            print(f"Предмет {subject} удален")
        else:
            print("ОШИБКА: предмет не найден")
    
    # КОМАНДА 13: Средний балл по предмету (все ученики)
    elif command == 13:
        print("\nСРЕДНИЙ БАЛЛ ПО ПРЕДМЕТУ (ВСЕ УЧЕНИКИ)")
        class_ = input("Предмет: ")
        
        if class_ in classes:
            total_marks = 0
            total_count = 0
            
            for student in students:
                marks = students_marks[student][class_]
                if marks:
                    total_marks += sum(marks)
                    total_count += len(marks)
            
            if total_count > 0:
                average = total_marks / total_count
                print(f"Средний балл по предмету {class_}: {average:.2f}")
            else:
                print(f"По предмету {class_} нет оценок")
        else:
            print("ОШИБКА: предмет не найден")
    
    # КОМАНДА 14: Лучший ученик по предмету
    elif command == 14:
        print("\nЛУЧШИЙ УЧЕНИК ПО ПРЕДМЕТУ")
        class_ = input("Предмет: ")
        
        if class_ in classes:
            best_student = None
            best_average = 0
            
            for student in students:
                marks = students_marks[student][class_]
                if marks:
                    average = sum(marks) / len(marks)
                    if average > best_average:
                        best_average = average
                        best_student = student
            
            if best_student:
                print(f"Лучший ученик по {class_}: {best_student} (средний: {best_average:.2f})")
            else:
                print(f"По предмету {class_} нет оценок")
        else:
            print("ОШИБКА: предмет не найден")
    
    # КОМАНДА 15: Выход
    elif command == 15:
        print("Выход из программы")
        break
    
    else:
        print("ОШИБКА: неверная команда! Выберите от 1 до 15")