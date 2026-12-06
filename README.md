# Elective Registration Checker (Python sets)

A prototype of the registration backend. It uses **sets** to find missing prerequisites, timetable clashes, shared/unique courses and degree-requirement status. A responsive HTML report is generated from the same logic.

## Files
| File | Purpose |
|---|---|
| `data.py` | 8 courses, slots, `PREREQS` (dict of sets), 5 students |
| `registration.py` | Set logic (union, intersection, difference, symmetric difference, subset/superset) |
| `main.py` | Runs Tasks 1-3, writes `report.html` |
| `report.py` | Builds the responsive HTML report (CSS Grid, scrollable tables, mobile friendly) |
| `test_registration.py` | 15 unit tests: typical, boundary, invalid |
| `main_output.txt`, `test_output.txt` | Recorded outputs |

## How to run
Requires Python 3.8+ only (no libraries).
```
python main.py              # prints results, creates report.html
python test_registration.py # runs the tests
```
Open `report.html` in a browser (resize the window to see the responsive layout).

## Set operations used
| Operation | Where |
|---|---|
| Difference `-` | `PREREQS[course] - completed` = missing prerequisites |
| Intersection `&` | courses chosen by both students; valid requested codes |
| Symmetric difference `^` | courses chosen by exactly one student |
| Union `\|` | all courses chosen by either student |
| Subset / superset `<=`, `>=` | `core <= completed` validates the degree requirement |

## Task 1 – sample output (excerpt)
```
Bilal: completed={CS101}
  CS201: MISSING PREREQS  missing: {CS102}
  CS202: OK
  EL101: OK
  CLASH in Tue-09: {CS201, EL101}
Asha vs Bilal
  both (intersection): {CS201, CS202}
  exactly one (symmetric diff): {EL101, MA201}
```
Full output: `main_output.txt`.

## Task 2 – Duplicates to a set
`['CS101','MA101','CS101','CS201','MA101','CS101']` (6 items) becomes `{CS101, CS201, MA101}` (3 items).
**Lost:** how many times each code appeared (CS101 x3, MA101 x2), the original order, and positions. **Kept:** which distinct courses were chosen. For registration, losing the counts is fine (and even desirable, since a course can only be taken once), but for audit logs (e.g. "student clicked 3 times") a list or `Counter` is needed.

## Task 3 – Subset / superset
Core = `{CS101, CS102, CS201, MA101}`.
- Esha has completed the core plus extras, so `core <= completed` is `True` and `completed >= core` is `True`.
- Chen is missing only `MA101`, so both checks are `False` and `core - completed` gives `{MA101}`.
- Exact match: `core <= completed` is `True` but `core < completed` (proper subset) is `False`.

## Task 4 – Test inputs and results
All 15 tests pass (`test_output.txt`).

| Group | Input | Expected / observed |
|---|---|---|
| Typical | Completed `{CS101}`, request `CS201` | MISSING PREREQS, missing `{CS102}` |
| Typical | Request `CS201` + `EL101` | Clash in `Tue-09` |
| Boundary | Empty request set | Empty report, no crash |
| Boundary | Empty history, request `CS101` (no prereqs) | OK |
| Boundary | Request `CS101` and `CS202` together, nothing completed | `CS202` still missing `CS101` (same-term course doesn't count) |
| Boundary | Request course already completed | ALREADY COMPLETED |
| Boundary | `['CS101','CS101','cs101 ']` | `{CS101}` (cleaned and de-duplicated) |
| Invalid | Request `XX999` | UNKNOWN COURSE (no `KeyError`) |
| Invalid | Pass `"CS101"` (string, not list) | `TypeError` (prevents `{'C','S','1','0'}`) |
| Invalid | `['CS101', 42]`, `None`, `['CS101','  ']` | `ValueError` / `TypeError` |

## Analytical questions

**Q1. Why sets rather than lists?**
The questions are about membership and groups: "is this prerequisite completed?", "which courses do both students share?". Sets answer these directly with operators (`-`, `&`, `^`, `|`, `<=`) in one readable line, whereas lists need nested loops or `if x in list` scans. Membership tests are O(1) on average for sets versus O(n) for lists. Sets also remove duplicates automatically and order does not matter here (a course is either done or not). Dictionary-of-sets combines a fast lookup by course with a set of its prerequisites.

**Q2. Limitations and improvements**
- Prerequisites are only AND (all required); real rules include OR ("CS101 or CS100"), co-requisites and minimum grades. Improve with a rule tree or a small rule engine.
- Failed or withdrawn courses are not modelled; store course records (course, grade, term) and derive the completed set.
- Clash detection uses one slot per course; real timetables have multiple sessions, overlapping times and rooms. Use time intervals.
- No credit limits, seat capacity or term offering rules.
- Data is hard-coded; a real portal needs a database, authentication, and an API/UI for input.
- Prerequisite chains are one level (it does not check that a course in the prerequisite is itself valid for a past term).

**Q3. Most important test cases**
1. *Prerequisite requested in the same term*: a natural implementation (`PREREQS[c] <= completed | requested`) would wrongly approve `CS202` alongside `CS101`. This was the subtle logic error.
2. *String instead of list*: `set("CS101")` silently gives characters and every later check would be wrong without any error message.
3. *Unknown course code*: a direct `PREREQS[course]` raises `KeyError` and crashes the portal for a typo.
4. *Empty sets*: confirms that empty prerequisites mean "met" and empty requests are harmless.
These matter because they fail silently or crash, whereas the typical cases are the ones developers already check by hand.
