class Student:
    def __init__(self, name: str, age: int, average_grade: float):
        self._name = name
        self._age = age
        self._average_grade = average_grade
        self._university = "Нет данных"
        self._faculty = "Не указан"

    # Методы доступа для имени
    def get_name(self) -> str:
        return self._name
    
    def set_name(self, new_name: str):
        self._name = new_name

    # Методы доступа для возраста
    def get_age(self) -> int:
        return self._age
    
    def set_age(self, new_age: int):
        if new_age > 0:
            self._age = new_age

    # Методы доступа для среднего балла
    def get_average_grade(self) -> float:
        return self._average_grade
    
    def set_average_grade(self, new_grade: float):
        if 0.0 <= new_grade <= 10.0:
            self._average_grade = new_grade

    # Методы доступа для университета
    def get_university(self) -> str:
        return self._university
    
    def set_university(self, university: str):
        self._university = university

    # Методы доступа для факультета
    def get_faculty(self) -> str:
        return self._faculty
    
    def set_faculty(self, faculty: str):
        self._faculty = faculty

    # Вывод информации о студенте
    def display_info(self):
        print(f"Студент: {self._name}")
        print(f"Возраст: {self._age} лет")
        print(f"Средний балл: {self._average_grade:.1f}")
        print(f"Университет: {self._university}")
        print(f"Факультет: {self._faculty}")
        print(f"Успеваемость: {self.calculate_grade()}")
        print("-" * 30)

    # Определение успеваемости
    def calculate_grade(self) -> str:
        if self._average_grade >= 8.5:
            return "Отлично"
        elif self._average_grade >= 6.5:
            return "Хорошо"
        elif self._average_grade >= 5.0:
            return "Удовлетворительно"
        else:
            return "Неудовлетворительно"
    
    # Дополнительный метод: сдача экзамена
    def pass_exam(self, exam_grade: float):
        if exam_grade < 0 or exam_grade > 10:
            print("Ошибка! Оценка должна быть от 0 до 10")
            return
        
        # Обновляем средний балл с весом экзамена 30%
        self._average_grade = round(self._average_grade * 0.7 + exam_grade * 0.3, 1)
        print(f"{self._name} сдал экзамен на {exam_grade}. Новый средний балл: {self._average_grade}")


# Демонстрация использования класса
if __name__ == "__main__":
    # Создаем студентов
    student1 = Student("Иван Петров", 20, 8.3)
    student2 = Student("Мария Сидорова", 19, 9.7)
    student3 = Student("Алексей Иванов", 21, 4.8)

    # Устанавливаем дополнительные данные
    student1.set_university("МГУ")
    student1.set_faculty("Физический")
    
    student2.set_university("СПбГУ")
    student2.set_faculty("Математико-механический")
    
    student3.set_university("Синергия")
    student3.set_faculty("Экономический")

    # Выводим информацию о студентах
    student1.display_info()
    student2.display_info()
    student3.display_info()

    # Показываем работу дополнительного метода
    student1.pass_exam(9.5)
    student3.pass_exam(6.0)
    
    # Выводим обновленную информацию
    print("\nПосле экзаменов:")
    student1.display_info()
    student3.display_info()
    
    # Изменяем данные одного из студентов
    student2.set_age(20)
    student2.set_average_grade(9.9)
    print("\nОбновленные данные Марии:")
    student2.display_info()