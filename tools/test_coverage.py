import unittest

from coverage_check import gaps


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.release = {"version": "v1.7.1"}
        self.detail = {
            "version": "v1.7.1", "duties": ["작업"], "features": ["기능"],
            "patches": {"rows": [["v1.7.1", "1월", "탭", "입력 위치 유지"]]},
            "checks": {"review": {"version": "v1.7.1", "summary": "시험 환경에서 확인",
                                  "performance": "비교 자료 미확인"},
                       "link": ["기록", "TEST.md"], "list": ["시험 결과"]},
        }

    def test_equal(self):
        self.assertEqual(gaps(self.release, self.detail), [])

    def test_prefix_is_not_a_match(self):
        for tag in ("v1.7.10", "v1.7.1-preview", "v1.7.1-maestro"):
            self.assertEqual(gaps({"version": tag}, self.detail), ["소개", "패치", "검증"])

    def test_separate_versions(self):
        self.detail["version"] = "v1.7.0"
        self.assertEqual(gaps(self.release, self.detail), ["소개"])
        self.detail["version"] = "v1.7.1"
        self.detail["checks"]["review"]["version"] = "v1.7.0"
        self.assertEqual(gaps(self.release, self.detail), ["검증"])

    def test_missing_performance(self):
        review = self.detail["checks"]["review"]
        del review["performance"]
        self.assertEqual(gaps(self.release, self.detail), ["검증"])
        review["performance"] = "  "
        self.assertEqual(gaps(self.release, self.detail), ["검증"])

    def test_missing_records(self):
        self.assertTrue(gaps(None, self.detail))
        self.assertEqual(gaps(self.release, {}), ["소개", "패치", "검증"])
        self.detail["patches"]["rows"].clear()
        self.detail["checks"]["review"]["summary"] = " "
        self.assertEqual(gaps(self.release, self.detail), ["패치", "검증"])


if __name__ == "__main__":
    unittest.main()
