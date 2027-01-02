## 개발 여정

LAC는 2026-12-04, "실제 Linux를 관리하면서 GUI 작업이 어떤 명령인지 배울 수 있는 도구"라는 요청서에서 시작했습니다. 아래는 당시 기록에 남은 흐름이며, 수치는 **각 시점의 결과**입니다.

| 시기 | 한 일 | 그때의 성과·확인 |
|---|---|---|
| **12-04** 최초 Standalone | 18개 관리 영역, GUI↔CLI 연결, Action 레지스트리, root 소유 헬퍼, Web·TUI·터미널 | 작업 74개, root 권한 실측 28/28 + 9/9 |
| **12-07** 배포 검수·첫 공개 | 설치·복구 다듬기, 개발용 sudo 옵션 제거 | 별도 clone 설치 확인, GitHub 첫 커밋 |
| **12-09** Phase 4 · 중앙 관리 | SSH 조회·검증 + Ansible 변경, 호스트 키 신뢰, 대상 서버 안의 자동 롤백 | 원격 노드 82/82. SSH가 끊긴 서버가 스스로 복구 |
| **12-09** Phase 5 · 원격 접속 | Tailscale Serve HTTPS | 실제 휴대폰 로그인 확인 |
| Phase 6 · Docker | 계획만 | **구현하지 않음** |
| **12-09~10** 운영 영역 확장 | RAID·LVM·쿼터·ACL·NFS·Samba·DNS·DHCP·NTP·웹·DB·백업·파티션·스왑·타이머 등 | 영역마다 원격 노드에서 실제 변경 후 재확인 |
| **12-11** 보안 평가 · **v1.0.1** | 10개 영역 검사, 7건 수정, 설치·업데이트·롤백 | [v1.0.1](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.0.1) |
| **12-12~13** **v1.1.0** | 설정 편집기, 탐색기, 실시간 토폴로지, 통합 대시보드, 서비스 콘솔 10종, 제품 감사, 원격 노드 검증, 관계 시각화 | 원격 노드 930 검사(관계 시각화 추가 전 코드), [v1.1.0](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.1.0) |
| **12-16~17** **v1.2.0** | Ember·Orbit 디자인, 기본 포트 18710, 실행 효율 개선(측정 전후 비교), 화면 누수 수정 | [성능 보고서](docs/PERFORMANCE.md), [v1.2.0](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.2.0) |
| **12-17** **v1.2.1** | systemd 병목 해결(서비스·타이머 조회), 실행 상태와 부팅 설정 분리, 2차 성능 개선 | 격리된 실제 systemd 47/47, 브라우저 27/27, [v1.2.1](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.2.1) |
| **12-23** **v1.2.2** | 보안 업데이트: 결함 17건 수정, root 헬퍼 재설치 필요 | 자동 테스트 629개([결과와 한계](VERIFICATION.md)), 출시 때 22.04 VM 확인 전, [v1.2.2](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.2.2) |
| **12-23** **v1.2.3** | 설치 스크립트와 문서의 업데이트 안내 수정 | [v1.2.3](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.2.3) |
| **12-23** **v1.2.4** | AI 보안 점검에서 나온 약점 2건과 같은 종류의 문제 수정: 원격 GPG 를 root 없이 실행, 서버 응답의 크기 한도, root 헬퍼 재설치 필요 ([무엇이 문제였나](docs/DEVELOPMENT_JOURNEY.md#104-보안-점검에서-나온-약점-수정--v124-12-23)) | [검증 기록](VERIFICATION.md), [v1.2.4](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.2.4) |
| **12-25** **v1.3.0** | 일곱 분야 보안 점검에서 재현된 약점 수정, 공통 디자인 넷과 Orbit, root 헬퍼 재설치 필요 ([무엇이 문제였나](docs/SECURITY_LESSONS.md)) | [검증 기록](VERIFICATION.md), [v1.3.0](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.3.0) |
| **12-26** **v1.3.1** | 마스코트 프롬프트를 홈페이지와 같은 새 고양이로 바꿈. 기능과 root 헬퍼는 v1.3.0 과 같음 | [검증 기록](VERIFICATION.md), [v1.3.1](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.3.1) |
| **01-02** **v1.4.0** | 서버별 수업 관찰, vi 저장과 편집 충돌 비교, 9개 단원의 독립 확인 | [수업 진행표](docs/education/CLASSROOM.md), [실측](docs/education/PERFORMANCE.md) |
| **01-03** **v1.4.1** | 수업과 운영 화면의 거짓 "변경"·"실패" 표시, 저절로 맨 위로 가는 편집기, 지나친 자동 조회를 고침 | [무엇을 고쳤나](CHANGELOG.md), [검증 기록](VERIFICATION.md) |

**다음 순서**: 수업에서 나온 문제 수정(계속) → Ubuntu 22.04 두 대와 실제 서비스로 [실사용 확인](docs/TO_VERIFY.md)(2027년 2~3월 예정) → 보안 10개 영역 재평가 → Phase 6 Docker 배포(계획만). 자세한 표는 [로드맵](docs/DEVELOPMENT_JOURNEY.md#11-로드맵-2026-12-26)에 있습니다.

단계별 목표·구현·해결한 문제·검증·근거는 **[개발 역사 문서](docs/DEVELOPMENT_JOURNEY.md)** 에 있습니다. 초기 개발 로드맵의 "Phase" 번호는 원본 기록에 4·5·6만 남아 있어, 1~3과 7~10은 만들지 않았습니다.
