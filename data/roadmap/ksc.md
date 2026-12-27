## 개발 진행도

| STEP | 개발 단계 | 상태 |
| --- | --- | --- |
| 01 | Core Product Development | Completed |
| 02 | Development Environment | Completed |
| 03 | Enterprise UI/UX Redesign | Completed |
| 04 | Deep Functional Audit & Remediation | Completed |
| 05 | Security Assurance & Trust Center | Completed |
| 06 | Stable Baseline Release (v1.4.2) | Completed |
| 07 | AI Agent Boarding | Completed (v1.5.0에 포함) |
| 09-A | Standalone AI Security & Regression | Completed (v1.5.0에 포함, AI 개발 커밋 시점 코드 기준 검증) |
| 08 | Red Team / Blue Team Integration Validation | Postponed (두 제품을 단독으로 충분히 사용한 뒤 시작) |
| 09 | Final Security & Regression (통합 이후) | Planned |
| 10-A | Local AI Research Release | 개인 연구용 로컬 버전 (태그 `v1.5.0-local.1`·`local.2`) |
| 10 | AI-Integrated Public Release | On hold (AI 제공사 이용 조건 검토 후) |
| **11** | **HackNyang Design System & Scout Branding** | **Completed** — Design System 1.0.0 통합 · 고해상도 Scout 교체 · 브랜드 캐릭터와 기능 아이콘 분리(반복 마스코트 제거) · 교육형 UI 컴포넌트 5종 · AI 통합 후 자동 테스트 377개 통과 |
| **11-A** | **재검증 신뢰성 · OSINT 8종 · 검증 상태 표현 · 근거 흐름** | **Completed** (2026-12-15) — 실패·범위가 다른 재검사가 "재검증 완료"가 되던 결함(D1·D2) 수정 · OSINT 웹 서비스 8종(도구 88 → 96) · 신뢰도·상태 라벨과 검사 범위(coverage) · 근거 흐름 · 자동 테스트 467개 통과, 보안 검증 도구 재실행 NOT TESTED ([기록](CHANGELOG.md)) |
| **11-B** | **HackNyang KSC Scout UI 개편** | **Completed** (2026-12-15) — 제품군 공통 디자인 체계 패키지(LAC v1.1.0, Design System 1.0.0)를 원본 그대로 배치 · 브랜드 색 Scout 블루 · 전체 화면 정돈 · 67개 화면 × 12개 조합 감사 0건 · 자동 테스트 468개 · 스크린샷 전체 재촬영 ([기록](docs/design/README.md)) |
| **12** | **KSC v1.5.0 정식 릴리스** | **Completed** (2026-12-16) — 버전 `1.5.0`, 태그 `v1.5.0`, GitHub Release. 릴리스 점검: Bandit 높음 0 · pip-audit 0 · ZAP 로그인 전 높음 0 · 자동 테스트 468개 · 화면 감사 0건 |
| **13** | **KSC v1.6.0 정식 릴리스 — 범위·격리·안정성·결과 정확성** | **Completed** (2026-12-23) — 자동 테스트 712개 통과 · 독립 검토 반영 · 실제 도구 확인(컨테이너) · **실제 Kali 확인은 [남아 있음](docs/TO_VERIFY.md)** ([기록](docs/verification/IMPROVEMENT_2026-12-22.md)) |
| **14** | **KSC v1.6.1 정식 릴리스 — 보안 점검과 약점 24개 수정** | **Completed** (2026-12-23) — 전체 코드 점검(중간 4 · 낮음 20) · 기능 결함 1개 · 자동 테스트 812개 통과 · **실제 Kali 확인은 [남아 있음](docs/TO_VERIFY.md)** ([점검 기록](docs/security/2026-12-23-cloudflare-security-audit.md)) |
| **15** | **KSC v1.7.0 — 공통 틀(HSF 1.3.0)과 디자인 네 가지** | **Completed** (2026-12-25) — 화면만 변경 · **실제 Kali 확인은 [남아 있음](docs/TO_VERIFY.md)** ([기록](docs/design/HSF.md)) |
| **16** | **라이선스(Apache-2.0), 개발 기록과 발행 문** | **Completed** (2026-12-25) — 실행 파일은 그대로, v1.7.1에 함께 나감 ([개발 기록](DEV_LOG.md)) |
| **17** | **KSC v1.7.1 — 마스코트 Scout 교체** | **Completed** (2026-12-26) — 그림과 경로만 변경 · 자동 테스트 819개 통과(Kali) · **실제 Kali에서 도구로 점검하는 확인은 [남아 있음](docs/TO_VERIFY.md)** ([기록](VERIFICATION.md))

<sub>번호는 개발 이력 그대로이며 순서가 연속적이지 않습니다. STEP 11과 11-B는 UI만 바꿨고 진단 실행·범위·인증 로직은 바꾸지 않았습니다. 11-A는 재검증·결과 표시 로직을 바꿨습니다. 이 저장소의 main이 이후 개발의 단일 기준선입니다.</sub>

### v1.7.1에서 달라진 것

마스코트 Scout의 그림만 바꿨습니다. 옛 로봇 냥이 대신 HackNyang 홈페이지의 Scout 카드 그림(둥근 파란 테두리)을 메뉴, 로그인, 안내 화면, 정보 화면, 다이어그램의 KSC 노드, 브라우저 탭 아이콘에 씁니다. 진단 도구, 명령, 범위 검증, 로그인, 데이터는 바뀌지 않았습니다. 그림의 출처와 SHA-256은 [PROVENANCE](docs/brand/PROVENANCE.md)에 있고, 문서의 화면 사진은 다시 찍지 않고 마스코트 자리만 바꿔 넣었습니다.

### v1.7.0에서 달라진 것

메뉴, 위쪽 막대, 표, 단추를 HackNyang 제품이 함께 쓰는 공통 틀(HSF 1.3.0)로 옮겼습니다. 진단 도구, 명령, 범위 검증, 로그인, 데이터는 바뀌지 않았습니다.

- **디자인 네 가지**: 위쪽 막대의 화면 모양 단추에서 고릅니다. 고르지 않으면 클래식입니다.
- **범위가 늘 보입니다**: 고른 프로젝트의 승인된 범위 개수가 모든 화면의 위쪽 막대에 있습니다. 범위가 없으면 경고색입니다.
- **판정 한 줄**: 대시보드 맨 위에서 범위, 미해결 긴급·높음, 덜 끝난 검사, 실행 중인 작업을 한 문장으로 알려 줍니다. 점검한 적이 없으면 "정상"이라고 하지 않습니다.
- **이어받는 것**: 쓰던 밝기와 접은 메뉴는 처음 열 때 한 번 옮겨 옵니다.

### v1.6.1에서 달라진 것

보안 점검 스킬로 코드 전체를 점검하고 약점 24개를 고쳤습니다. 하나씩 무엇이 문제였고 왜 생겼고 어떻게 고쳤는지는 **[점검 기록](docs/security/2026-12-23-cloudflare-security-audit.md)** 에 있습니다. 배우는 자료로 읽어도 좋습니다.

- **점검 범위**: Nmap의 버전 확인과 스크립트가 제외한 서버로 따라가지 않습니다. 이름 하나에 서버가 여러 대면 같은 서버를 다시 점검했을 때만 재검증으로 셉니다.
- **나쁜 서버와 나쁜 파일**: 대상이 끝없이 긴 답을 보내거나 아주 큰 결과 파일을 가져와도 KSC와 이 컴퓨터가 멈추지 않습니다.
- **로그인과 접속**: 시도 제한을 피해 갈 수 없고, 비밀번호를 바꾸면 복사된 쿠키는 쓸 수 없습니다. 다른 이름으로 들어온 요청(DNS 재바인딩)을 거절합니다.
- **AI 탑승**: 읽고 있던 제안의 자리가 바뀌지 않고, 가져온 파일의 글이 확인 없이 AI로 가지 않습니다.
- **결과 정확성**: 정상 인증서에 "TLS 인증서 검증 실패"가 붙지 않습니다. 이전 버전의 이 결과는 다시 확인하세요.

업그레이드할 때 볼 것은 [변경 이력](CHANGELOG.md)의 "업그레이드"에 있습니다.

- **STEP 08 계획:** HackNyang FAC Aegis(방화벽)와 연동한 Red Team / Blue Team 통합 검증.
- 모든 AI 진단과 통합 실증은 **허가된 격리 실습 환경**과 **등록된 진단 범위** 안에서만 수행합니다.
