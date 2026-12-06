"""Three groups of test inputs: typical, boundary, invalid. Run: python test_registration.py"""
import unittest
from registration import *


class Typical(unittest.TestCase):
    def test_missing_prereq(self):
        r = check_requests({"CS101"}, {"CS201"})
        self.assertEqual(r["CS201"]["status"], "MISSING PREREQS")
        self.assertEqual(r["CS201"]["missing"], {"CS102"})

    def test_all_met(self):
        self.assertEqual(check_requests({"CS101", "CS102"}, {"CS201"})["CS201"]["status"], "OK")

    def test_clash(self):
        self.assertEqual(timetable_clashes({"CS201", "EL101", "CS101"}), {"Tue-09": {"CS201", "EL101"}})

    def test_common_and_exclusive(self):
        c = compare_students({"CS201", "CS202", "MA201"}, {"CS201", "CS202", "EL101"})
        self.assertEqual(c["both (intersection)"], {"CS201", "CS202"})
        self.assertEqual(c["exactly one (symmetric diff)"], {"MA201", "EL101"})


class Boundary(unittest.TestCase):
    def test_empty_request(self):
        self.assertEqual(check_requests({"CS101"}, set()), {})

    def test_no_prereq_course_with_empty_history(self):
        self.assertEqual(check_requests(set(), {"CS101"})["CS101"]["status"], "OK")

    def test_prereq_requested_same_term_does_not_count(self):
        r = check_requests(set(), {"CS101", "CS202"})
        self.assertEqual(r["CS202"]["missing"], {"CS101"})

    def test_already_completed(self):
        self.assertEqual(check_requests({"CS101"}, {"CS101"})["CS101"]["status"], "ALREADY COMPLETED")

    def test_duplicates_collapse(self):
        self.assertEqual(to_code_set(["CS101", "CS101", "cs101 "]), {"CS101"})

    def test_degree_exact_match_is_subset_and_superset(self):
        core = {"CS101"}
        self.assertTrue(core <= {"CS101"} and {"CS101"} >= core)
        self.assertFalse(core < {"CS101"})            # not a PROPER subset


class Invalid(unittest.TestCase):
    def test_unknown_course_flagged_not_crash(self):
        self.assertEqual(check_requests(set(), {"XX999"})["XX999"]["status"], "UNKNOWN COURSE")

    def test_string_instead_of_list(self):
        with self.assertRaises(TypeError):
            to_code_set("CS101")

    def test_none_and_number(self):
        with self.assertRaises(TypeError):
            to_code_set(None)
        with self.assertRaises(ValueError):
            to_code_set(["CS101", 42])

    def test_blank_code(self):
        with self.assertRaises(ValueError):
            to_code_set(["CS101", "  "])

    def test_unknown_ignored_in_clash_check(self):
        self.assertEqual(timetable_clashes({"XX999", "CS101"}), {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
