AUTHOR = "Лавров В.О., З-41, варіант 2"

EXCELLENT_MIN = 90
GOOD_MIN = 74
PASS_MIN = 60
MAX_MARK = 100

LEVELS = [
    (EXCELLENT_MIN, "відмінно"),
    (GOOD_MIN, "добре"),
    (PASS_MIN, "задовільно"),
    (0, "незадовільно"),
]


def average(marks):
    return sum(marks) / len(marks)


def level_of(avg):
    for low, title in LEVELS:
        if avg >= low:
            return title
    return LEVELS[-1][1]


def low_marks(marks):
    return [m for m in marks if m < PASS_MIN]


def validate(students):
    for name, marks in students.items():
        for m in marks:
            if not 0 <= m <= MAX_MARK:
                raise ValueError(f"{name}: оцінка {m} поза межами 0..{MAX_MARK}")


def summarize(students):
    validate(students)
    rated = {name: average(marks) for name, marks in students.items() if marks}
    all_marks = [m for marks in students.values() for m in marks]
    counts = dict.fromkeys((title for _, title in LEVELS), 0)
    for avg in rated.values():
        counts[level_of(avg)] += 1
    best = max(rated, key=rated.get) if rated else None
    return {
        "group_avg": average(all_marks) if all_marks else 0.0,
        "counts": counts,
        "best": best,
        "rated": rated,
        "no_marks": [name for name, marks in students.items() if not marks],
    }


def print_warnings(students):
    for name, marks in students.items():
        for m in low_marks(marks):
            print(f"Увага: {name} має оцінку {m} нижче {PASS_MIN}")


def print_report(group_name, summary):
    print(f"Група: {group_name}")
    print(f"Середній бал групи: {summary['group_avg']:.1f}")
    for title, number in summary["counts"].items():
        print(f"{title.capitalize()}: {number}")
    best = summary["best"]
    if best:
        print(f"Найкращий: {best} ({summary['rated'][best]:.1f})")
    for name, avg in summary["rated"].items():
        print(f"{name} - {avg:.1f} - {level_of(avg)}")
    for name in summary["no_marks"]:
        print(f"{name} - немає оцінок")


def main():
    data = {
        "Андрій": [95, 92, 98],
        "Олена": [81, 77, 90],
        "Ігор": [64, 58, 70],
        "Марія": [100, 96, 91],
        "Сергій": [55, 49, 61],
        "Катерина": [],
    }
    print_warnings(data)
    print_report("З-41", summarize(data))


if __name__ == "__main__":
    main()
