import unittest

from coverage_check import gaps, windows_gaps
from releases import newest_preview, noah_releases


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


class NoahTests(unittest.TestCase):
    @staticmethod
    def row(tag, day, suffix, **flags):
        return {"tag_name": tag, "published_at": day, "html_url": "https://example.org/" + tag,
                "assets": [{"name": "noah-" + tag[1:] + suffix, "size": 42, "browser_download_url": "url"}],
                "draft": False, "prerelease": False, **flags}

    def test_independent_platforms(self):
        rows = [self.row("v0.6.0", "2026-12-27", "-linux-amd64.tar.gz"),
                self.row("v0.3.0", "2026-12-26", "-windows-amd64.zip"),
                self.row("v0.9.0", "2027-01-03", "-windows-amd64.zip", prerelease=True),
                self.row("v0.8.0", "2027-01-03", "-linux-amd64.tar.gz", draft=True),
                self.row("v0.4.1", "2027-01-01", "-windows-amd64.zip")]
        data = noah_releases(rows)
        self.assertEqual(data["version"], "v0.6.0")
        self.assertEqual(data["windows"]["version"], "v0.4.1")
        with self.assertRaises(ValueError):
            noah_releases(rows[:1])

    def test_windows_coverage(self):
        release = {"windows": {"version": "v0.4.1", "files": [
            {"name": name} for name in ("noah-0.4.1-windows-amd64.zip",
                                         "noah-setup-0.4.1.exe", "SHA256SUMS-windows")]}}
        detail = {"patches": {"rows": [["v0.4.1", "", "Windows", "S3"]]},
                  "checks": {"review": {"windows": {"version": "v0.4.1", "summary": "MinIO"}}}}
        self.assertEqual(windows_gaps(release, detail), [])
        release["windows"]["files"].pop()
        self.assertEqual(windows_gaps(release, detail), ["Windows 배포 파일"])
        release["windows"]["version"] = "v0.4.2"
        self.assertEqual(windows_gaps(release, detail), ["Windows 패치", "Windows 검증", "Windows 배포 파일"])
        self.assertTrue(windows_gaps({}, detail))


class PreviewTests(unittest.TestCase):
    def test_newest_preview(self):
        row = NoahTests.row
        rows = [row("v0.1.0-preview.4", "2026-12-31", ".zip", prerelease=True),
                row("v0.2.0-preview.1", "2027-01-02", ".zip", prerelease=True),
                row("v0.3.0-preview.1", "2027-01-03", ".zip", prerelease=True, draft=True)]
        data = newest_preview(rows)
        self.assertEqual((data["version"], data["preview"]), ("v0.2.0-preview.1", True))
        self.assertIsNone(newest_preview([]))
        self.assertIsNone(newest_preview([row("v1.0.0", "2027-01-02", ".zip")]))


if __name__ == "__main__":
    unittest.main()
