"""Sample data: 8 courses, timetable slots, prerequisites and 4 students."""

# Every course offered, with its timetable slot (two courses in one slot clash).
SLOTS = {
    "CS101": "Mon-09", "CS102": "Mon-11", "CS201": "Tue-09", "CS202": "Tue-11",
    "CS301": "Wed-09", "MA101": "Wed-11", "MA201": "Thu-09", "EL101": "Tue-09",  # EL101 clashes with CS201
}
CATALOGUE = set(SLOTS)                       # set of all valid course codes

# Dictionary of sets: course -> set of prerequisite courses (empty set = none)
PREREQS = {
    "CS101": set(),
    "CS102": set(),
    "CS201": {"CS101", "CS102"},
    "CS202": {"CS101"},
    "CS301": {"CS201", "CS202"},
    "MA101": set(),
    "MA201": {"MA101"},
    "EL101": set(),
}

# Degree requirement (core courses every student must finish)
DEGREE_CORE = {"CS101", "CS102", "CS201", "MA101"}

# Students: completed set and requested set
STUDENTS = {
    "Asha":  {"completed": {"CS101", "CS102", "MA101"},          "requested": {"CS201", "CS202", "MA201"}},
    "Bilal": {"completed": {"CS101"},                             "requested": {"CS201", "CS202", "EL101"}},
    "Chen":  {"completed": {"CS101", "CS102", "CS201", "CS202"}, "requested": {"CS301", "MA101", "EL101"}},
    "Divya": {"completed": set(),                                 "requested": {"CS101", "MA101", "CS202"}},
    # Final-year student: has MORE than the core (completed is a proper superset of core)
    "Esha":  {"completed": {"CS101", "CS102", "CS201", "CS202", "MA101", "MA201"}, "requested": {"CS301", "EL101"}},
}
