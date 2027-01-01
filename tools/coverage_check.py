"""공개판의 태그를 소개, 패치, 검증 기록과 각각 대조한다."""


def gaps(release, detail):
    tag = (release or {}).get("version")
    if not tag:
        return ["공개 릴리스 정보 없음"]
    missing = []
    if detail.get("version") != tag or not all(detail.get(k) for k in ("duties", "features")):
        missing.append("소개")
    rows = (detail.get("patches") or {}).get("rows") or []
    if not any(len(row) >= 4 and row[0] == tag and row[3].strip() for row in rows):
        missing.append("패치")
    checks = detail.get("checks") or {}
    review = checks.get("review") or {}
    if (review.get("version") != tag or not review.get("summary", "").strip()
            or not review.get("performance", "").strip()
            or not checks.get("link") or not (checks.get("table", {}).get("rows") or checks.get("list"))):
        missing.append("검증")
    return missing


def windows_gaps(release, detail):
    win = (release or {}).get("windows") or {}
    tag = win.get("version")
    if not tag:
        return ["Windows 공개판 없음"]
    missing = []
    rows = detail.get("patches", {}).get("rows", [])
    if not any(len(row) >= 4 and row[0] == tag and "Windows" in row[2] and row[3].strip() for row in rows):
        missing.append("Windows 패치")
    review = detail.get("checks", {}).get("review", {}).get("windows", {})
    if review.get("version") != tag or not review.get("summary", "").strip():
        missing.append("Windows 검증")
    version = tag.removeprefix("v")
    required = {f"noah-{version}-windows-amd64.zip", f"noah-setup-{version}.exe", "SHA256SUMS-windows"}
    if not required.issubset({f["name"] for f in win.get("files", [])}):
        missing.append("Windows 배포 파일")
    return missing
