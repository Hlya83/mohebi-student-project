import matplotlib.pyplot as plt
import students as st


def show_averages():
    if len(st.students) == 0:
        print("No data available!")
        return

    total_height = 0
    total_weight = 0

    for student in st.students:
        total_height += student["height"]
        total_weight += student["weight"]

    average_height = total_height / len(st.students)
    average_weight = total_weight / len(st.students)

    names = ["Average Height", "Average Weight"]
    values = [average_height, average_weight]

    plt.bar(names, values)
    plt.title("Average Height and Weight")
    plt.ylabel("Average")
    plt.tight_layout()
    plt.show()


def show_heights():
    if len(st.students) == 0:
        print("No data available!")
        return

    names = []
    heights = []

    for student in st.students:
        names.append(student["name"])
        heights.append(student["height"])

    plt.bar(names, heights)
    plt.title("Students Heights")
    plt.xlabel("Students")
    plt.ylabel("Height (m)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def show_weights():
    if len(st.students) == 0:
        print("No data available!")
        return

    names = []
    weights = []

    for student in st.students:
        names.append(student["name"])
        weights.append(student["weight"])

    plt.bar(names, weights)
    plt.title("Students Weights")
    plt.xlabel("Students")
    plt.ylabel("Weight (kg)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def menu():
    while True:
        print("*" * 40)
        print("Charts Menu".center(40))
        print("1. Average Height and Weight")
        print("2. Students Heights")
        print("3. Students Weights")
        print("0. Back")

        try:
            choice = int(input("Select 0-3 >>> "))
        except ValueError:
            print("Enter a number!")
            continue

        if choice == 1:
            show_averages()
        elif choice == 2:
            show_heights()
        elif choice == 3:
            show_weights()
        elif choice == 0:
            break
        else:
            print("Invalid choice!")


