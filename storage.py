import csv
import students as st
def save_to_file():
    if len(st.students) == 0:
        print("No data available!")
    else:
        filename = input("Your file name>>>")
        with open(f"{filename}.csv", "w", newline="") as csvfile:
            fieldnames = [i for i in st.students[0].keys()]
            writer = csv.DictWriter(csvfile,fieldnames)
            writer.writeheader()
            for student in st.students:
                writer.writerow(student)

