class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 20:
            self.grades.append(grade)
            print("نمره با موفقیت ثبت شد.")
        else:
            print("خطا: نمره باید بین 0 تا 20 باشد.")

    def calculate_average(self):
        if len(self.grades) == 0:
            return None

        return sum(self.grades) / len(self.grades)

    def __str__(self):
        average = self.calculate_average()

        if average is None:
            average_text = "هنوز نمره‌ای ثبت نشده است"
        else:
            average_text = f"{average:.2f}"

        return (
            f"نام دانشجو: {self.name}\n"
            f"شماره دانشجویی: {self.student_id}\n"
            f"میانگین نمرات: {average_text}"
        )

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False

        avg1 = self.calculate_average()
        avg2 = other.calculate_average()

        if avg1 is None or avg2 is None:
            return False

        return avg1 == avg2


# ساخت دو نمونه از کلاس Student

student1 = Student("Ali", "401001")
student2 = Student("Sara", "401002")

# ثبت نمرات دانشجوی اول
student1.add_grade(18)
student1.add_grade(16)
student1.add_grade(20)

# ثبت نمرات دانشجوی دوم
student2.add_grade(17)
student2.add_grade(18)
student2.add_grade(19)

# نمایش اطلاعات دانشجویان
print("\nاطلاعات دانشجوی اول:")
print(student1)

print("\nاطلاعات دانشجوی دوم:")
print(student2)

# مقایسه دو دانشجو
print("\nنتیجه مقایسه:")
print(student1 == student2)