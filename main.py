"""Run all tasks and print results. Also builds report.html."""
from data import STUDENTS, DEGREE_CORE
from registration import *
from report import build_report


def task1():
    print("=== TASK 1: Prerequisite and clash report ===")
    for name, d in STUDENTS.items():
        print(f"\n{name}: completed={fmt(d['completed'])}")
        for course, r in check_requests(d["completed"], d["requested"]).items():
            extra = f"  missing: {fmt(r['missing'])}" if r["missing"] else ""
            print(f"  {course}: {r['status']}{extra}")
        clash = timetable_clashes(d["requested"])
        for slot, cs in clash.items():
            print(f"  CLASH in {slot}: {fmt(cs)}")
    print("\n--- Pairwise comparison: Asha vs Bilal ---")
    for k, v in compare_students(STUDENTS["Asha"]["requested"], STUDENTS["Bilal"]["requested"]).items():
        print(f"  {k}: {fmt(v)}")


def task2():
    print("\n=== TASK 2: List with duplicates -> set ===")
    raw = ["CS101", "MA101", "CS101", "CS201", "MA101", "CS101"]
    unique = set(raw)
    print("List :", raw, "| length", len(raw))
    print("Set  :", fmt(unique), "| length", len(unique))
    print("Lost : counts ->", {c: raw.count(c) for c in unique if raw.count(c) > 1}, "; original order and positions")


def task3():
    print("\n=== TASK 3: Degree requirement (subset / superset) ===")
    print("Core =", fmt(DEGREE_CORE))
    for name, d in STUDENTS.items():
        print(f"{name}:", {k: (fmt(v) if isinstance(v, set) else v) for k, v in degree_check(d["completed"], DEGREE_CORE).items()})


if __name__ == "__main__":
    task1(); task2(); task3()
    build_report("report.html")
    print("\nWrote report.html (responsive web view of the results)")
