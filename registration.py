"""Core set-based logic for the elective registration prototype."""
from data import CATALOGUE, PREREQS, SLOTS


def to_code_set(codes):
    """Clean user input into a set of upper-case course codes.

    Duplicates vanish automatically because a set stores each item once.
    A plain string is rejected: set("CS101") would silently become the
    characters {'C','S','1','0'} - a classic bug.
    """
    if isinstance(codes, str) or not hasattr(codes, "__iter__"):
        raise TypeError("Course codes must be given as a list/set of strings")
    cleaned = set()
    for c in codes:
        if not isinstance(c, str) or not c.strip():
            raise ValueError(f"Invalid course code: {c!r}")
        cleaned.add(c.strip().upper())
    return cleaned


def missing_prereqs(course, completed):
    """Set DIFFERENCE: prerequisites of `course` not yet completed."""
    return PREREQS[course] - completed


def check_requests(completed, requested):
    """Return {course: {'status', 'missing'}} for each requested course."""
    report = {}
    for course in sorted(requested):
        if course not in CATALOGUE:
            report[course] = {"status": "UNKNOWN COURSE", "missing": set()}
        elif course in completed:
            report[course] = {"status": "ALREADY COMPLETED", "missing": set()}
        else:
            miss = missing_prereqs(course, completed)
            report[course] = {"status": "OK" if not miss else "MISSING PREREQS", "missing": miss}
    return report


def timetable_clashes(requested):
    """Group valid requested courses by slot; any slot with 2+ courses clashes."""
    by_slot = {}
    for c in requested & CATALOGUE:             # INTERSECTION ignores unknown codes
        by_slot.setdefault(SLOTS[c], set()).add(c)
    return {slot: cs for slot, cs in by_slot.items() if len(cs) > 1}


def compare_students(req_a, req_b):
    """Pairwise comparison using all four basic set operations."""
    return {
        "both (intersection)":          req_a & req_b,
        "exactly one (symmetric diff)": req_a ^ req_b,
        "only first (difference)":      req_a - req_b,
        "either (union)":               req_a | req_b,
    }


def degree_check(completed, core):
    """Subset / superset validation of a degree requirement."""
    return {
        "core <= completed (issubset)":   core <= completed,
        "completed >= core (issuperset)": completed >= core,
        "still needed (core - completed)": core - completed,
    }


def fmt(s):
    """Readable, sorted string for a set."""
    return "{" + ", ".join(sorted(s)) + "}" if s else "{}"
