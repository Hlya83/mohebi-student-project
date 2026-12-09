import students as st
import storage
import charts


def add_student():
    name = input("Name: >>>   ")
    try:
        height = float(input("Height (m)>>>>  "))
        weight = float(input("Weight (kg): >>>>  "))
    except ValueError:
        print("You need to import Digit")
        return

    student = {"name": name,
               "height": height,
               "weight": weight}
    st.students.append(student)


def menu():
    print("*" * 40)
    print("Welcome to my program".center(40))
    print("1. add student")
    print("2. save to file")
    print("3. Average of height")
    print("4. Maximum weight")
    print("5. Statistic")
    print("6. BMI ")
    print("7. Open GUI")
    print("8. Charts")
    print("0. exit")


while True:
    menu()
    try:
        choice = int(input("Please select 0-8 >>>> "))
    except ValueError:
        print("Enter a number!")
        continue

    if choice == 1:
        add_student()
    elif choice == 2:
        storage.save_to_file()
    elif choice == 3:
        print(f"average height = {st.average_height()}")
    elif choice == 4:
        print(f"Heaviest student = {st.maximum_weight()}")
    elif choice == 5:
        print(st.statistics())
    elif choice == 6:
        print(f"student BMI is {st.bmi_calculate()}")
    elif choice == 7:
        import gui
        gui.run()
    elif choice == 8:
        charts.menu()
    elif choice == 0:
        break

print("students list: >>", st.students)
