"""
students.py
مشخصات تمام استیودنت ها را نگه میدارد و روی این اطلاعات و مشخصات با توابعی که داره محاسبات انجام میده
با ماژول بندی شدن پروژه به راحتی میتوان توابع رو بعدا هم ادیت کرد و هر تابعی مثل میانگین وزن قد و ... را میتوانیم
به راحتی اضافه کنیم به این پروژه و برنامه
"""

students = []

def average_height():
    if len(students) == 0:
        print("No data available!")
    else:
        result = 0
        for student in students:
            result += student["height"]
        average = result / len(students)
        return average
# بجای پرینت گرفتن این فانکشن ها حالا ریترن میکنن و {} خالی هم برداشته شد
def maximum_weight():
    if len(students) == 0:
        print("No data available!")
    else:
        maximum = students[0]["weight"]
        maximum_name = students[0]["name"]
        for student in students:
            if student["weight"] > maximum:
                maximum = student["weight"]
                maximum_name = student["name"]
        return maximum_name

def statistics():
    average_weight = 0
    average_height = 0
    if len(students) == 0:
        print("No data available!")
        return None
    else:
        result = 0
        for student in students:
            result += student["height"]
        average_height = result / len(students)

        result = 0
        for student in students:
            result += student["weight"]
        average_weight = result / len(students)

    max_height = students[0]["height"]
    min_height = students[0]["height"]
    mean_height = average_height
    max_weight = students[0]["weight"]
    min_weight = students[0]["weight"]
    mean_weight = average_weight

    for student in students:
        if student["height"] > max_height:
            max_height = student["height"]
        if student["height"] < min_height:
            min_height = student["height"]
        if student["weight"] > max_weight:
            max_weight = student["weight"]
        if student["weight"] < min_weight:
            min_weight = student["weight"]

    return {
        "Max_height": max_height,
        "Min_height": min_height,
        "mean_height": mean_height,
        "Max_weight": max_weight,
        "Min_weight": min_weight,
        "mean_weight": mean_weight,
    }

def bmi_calculate():
    if len(students) == 0:
        print("No data available!")
    else:
        result = []
        for student in students:
            bmi = student["weight"] / student["height"]
            result.append((student["name"], round(bmi, 1)))
        return result