from dataclasses import dataclass, field
from typing import Set, List, Iterable, Optional


# -------------------------------
# Визначення класу Teacher
# -------------------------------
@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: Set[str]
    # поля заповнюються під час складання розкладу
    assigned_subjects: Set[str] = field(default_factory=set)


# -------------------------------
# Жадібне покриття множини (Set Cover)
# -------------------------------
def create_schedule(
    subjects: Iterable[str], teachers: List[Teacher]
) -> Optional[List[Teacher]]:
    """
    Повертає список обраних викладачів із призначеними предметами або None,
    якщо покрити всі предмети неможливо.
    Правило вибору на кроці:
      1) максимальна кількість нових предметів, які ще не покриті;
      2) за рівності — молодший за віком.
    """
    uncovered = set(subjects)
    if not uncovered:
        return []

    # працюємо з копіями, щоби не псувати вхідні дані, якщо функцію викличуть повторно
    pool = [
        Teacher(t.first_name, t.last_name, t.age, t.email, set(t.can_teach_subjects))
        for t in teachers
    ]
    chosen: List[Teacher] = []

    while uncovered:
        # оцінюємо покриття кожним викладачем саме тих предметів, які ще не покриті
        best = None
        best_cover_size = -1

        for t in pool:
            cover = t.can_teach_subjects & uncovered
            csz = len(cover)
            if csz > best_cover_size:
                best = t
                best_cover_size = csz
            elif csz == best_cover_size and csz > 0 and best is not None:
                # tie-breaker: молодший за віком
                if t.age < best.age:
                    best = t

        if best_cover_size <= 0 or best is None:
            # жоден викладач не додає нових предметів — покрити неможливо
            return None

        # призначаємо викладачу тільки ті предмети, які ще не покриті
        assigned = best.can_teach_subjects & uncovered
        best.assigned_subjects = assigned
        uncovered -= assigned

        # додаємо до розкладу та прибираємо з пулу (щоб не обирати повторно)
        chosen.append(best)
        pool.remove(best)

    return chosen


# -------------------------------
# Приклад використання
# -------------------------------
if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    # Створення списку викладачів
    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}
        ),
        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            subj_list = ", ".join(sorted(teacher.assigned_subjects))
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(f"   Викладає предмети: {subj_list}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
