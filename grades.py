import sys

AUTHOR = "Лавров В.О., З-41, варіант 2"


def process_grades(students, group_name, teacher, semester, show_details):
    total = 0
    count = 0
    excellent = 0
    good = 0
    satisfactory = 0
    failed = 0
    best_name = ""
    best_avg = 0
    temp = []
    report = []
    for name in students:
        marks = students[name]
        s = 0
        for m in marks:
            s = s + m
        if len(marks) > 0:
            avg = s / len(marks)
        else:
            avg = 0
        if avg >= 90:
            if avg <= 100:
                excellent = excellent + 1
                report.append(name + " - " + str(round(avg, 1)) + " - " + "відмінно")
        elif avg >= 74:
            if avg < 90:
                good = good + 1
                report.append(name + " - " + str(round(avg, 1)) + " - " + "добре")
        elif avg >= 60:
            if avg < 74:
                satisfactory = satisfactory + 1
                report.append(name + " - " + str(round(avg, 1)) + " - " + "задовільно")
        else:
            failed = failed + 1
            report.append(name + " - " + str(round(avg, 1)) + " - " + "незадовільно")
        if avg > best_avg:
            best_avg = avg
            best_name = name
        total = total + s
        count = count + len(marks)
        for m in marks:
            if m < 60:
                if show_details == True:
                    print("Увага: " + name + " має оцінку " + str(m) + " нижче 60")
    try:
        group_avg = total / count
    except:
        group_avg = 0
    # print(temp)
    # print(teacher, semester)
    print("Група: " + group_name)
    print("Середній бал групи: " + str(round(group_avg, 1)))
    print("Відмінників: " + str(excellent))
    print("Хорошистів: " + str(good))
    print("Задовільно: " + str(satisfactory))
    print("Незадовільно: " + str(failed))
    print("Найкращий: " + best_name + " (" + str(round(best_avg, 1)) + ")")
    for line in report:
        print(line)
    return group_avg


if __name__ == "__main__":
    data = {
        "Андрій": [95, 92, 98],
        "Олена": [81, 77, 90],
        "Ігор": [64, 58, 70],
        "Марія": [100, 96, 91],
        "Сергій": [55, 49, 61],
        "Катерина": [],
    }
    process_grades(data, "З-41", "Петренко", 1, True)
    sys.exit(0)
