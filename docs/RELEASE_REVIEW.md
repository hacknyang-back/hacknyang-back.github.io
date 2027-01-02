# 제품별 공개판 검토 · 2027년 1월 2일

2027년 1월 2일 15시 59분 21초(한국 시간)에 공개 릴리스의 태그와 발행일을 대조했다. 홈페이지에 먼저 있던 제품 19개를 기준으로 정리했다. 같은 날 v1.8.0에서 더한 다섯은 [아래](#v180에서-더한-다섯-제품)에 따로 적었다. 각 제품에서 **받기**는 공개 릴리스로, 나머지 자료는 당시 태그의 원문으로 연결한다. 기본 브랜치나 개발 계획에만 있는 기능은 공개판 설명에 포함하지 않았다. 시험 수치는 각 제품에서 공개한 기록이다. 홈페이지 검사는 제품 자체의 시험을 다시 실행하지 않는다.

모든 제품의 첫 안내에 구체적인 사용 예를 여섯 언어로 더했다. 한국어 검증 첫 문단에는 검토한 판과 시험 조건을 적었다. 같은 버전을 유지한 경우에도 첫 안내, 파일 선택 방법과 시험 범위를 다시 확인했다. 날짜와 조건이 다른 과거 시험은 원래 버전 표시와 함께 읽어야 한다.

2027년 1월 3일에 LAC, KAC, 부스트를 새 릴리스에 맞춰 다시 검토했다. 세 제품의 공개 릴리스 페이지를 열어 시험판 표시가 없는 것을 보고, 태그의 글과 대조했다.

| 제품 | 소개 기준 변경 | 방문자가 확인할 내용 | 공개 원문 |
| --- | --- | --- | --- |
| MAO 아르콘 | v0.5.0 유지 | 모의 작업자로 작업 네 개를 돌렸습니다. 한 번에 하나씩 하면 84초, 둘씩 하면 51초였습니다. 실제 AI 계정이나 모델의 속도는 확인하지 않았습니다. | [받기](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/releases/tag/v0.5.0) · [이력](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/commits/v0.5.0/) · [안내](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/blob/v0.5.0/README.md) · [변경](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/blob/v0.5.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/blob/v0.5.0/docs/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/blob/v0.5.0/NEXT.md) · [구현](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/blob/v0.5.0/hacknyang/split.py) |
| HKC 네오 | 비공개 유지 | 사무실의 예시 위키를 안내한다. 내부 구현, 시험 결과와 다운로드 주소는 제공하지 않는다. | [공개 소개](../content/deep/hkc.json) |
| LAC 프롬프트 | v1.4.0 → v1.4.1 | Ubuntu 22.04.5에서 자동 시험 1,537개와 수업 문제의 답 판정 72개를 통과했습니다. 잘못된 표시와 지나친 자동 조회를 고친 버전이고 새 기능은 없습니다. 쓰고 있는 LAC의 업데이트, 서로 다른 실제 서버 두 대, 학생과 하는 수업은 확인하지 않았습니다. | [받기](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/releases/tag/v1.4.1) · [이력](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/commits/v1.4.1/) · [안내](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.1/README.md) · [변경](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.1/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.1/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.1/README.md) · [구현](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.1/lac/core/rollback.py) |
| DAC 독 | v0.5.0 → v0.6.0 | 전용 Docker Engine 29.1.3에서 외부 변경과 연결 복구, 편집 충돌을 확인했습니다. 모의 Engine에서는 과정 화면 272개를 검사했습니다. 실제 학생의 학습 효과는 측정하지 않았습니다. | [받기](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/releases/tag/v0.6.0) · [이력](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/commits/v0.6.0/) · [안내](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/README.md) · [변경](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/docs/TEST_REPORT.md) · [계획](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/apps/web/src/components/Course.tsx) |
| KAC 큐브 | v0.8.0 → v0.9.0 | 정규 수업 일곱 개를 더했습니다. 단위와 API 시험 816개를 통과하고 수업을 화면 없는 Chromium에서 끝까지 돌렸습니다. 진짜 쿠버네티스와 견준 값은 v0.8.0의 것입니다. 관리 화면을 진짜 클러스터에 연결하는 것과 학생과 하는 수업은 확인하지 않았습니다. | [받기](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/releases/tag/v0.9.0) · [이력](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/commits/v0.9.0/) · [안내](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.9.0/README.md) · [변경](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.9.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.9.0/docs/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.9.0/PROJECT_STATUS.md) · [구현](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.9.0/apps/web/src/lib/flows.ts) |
| DBOC 마에스트로 | v1.5.0-maestro → v1.6.0-maestro | 두 회차에 각각 실제 MariaDB 11.8.10에서 424건을 대조하고 주문 실험 30단계와 자료 18개를 확인했습니다. 한 가상 머신에서 DB 세 개를 사용했습니다. 독립 서버와 실제 systemd, ProxySQL, Galera, 물리 백업과 실제 수업 효과는 이번 시험에 포함하지 않았습니다. | [받기](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/releases/tag/v1.6.0-maestro) · [이력](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/commits/v1.6.0-maestro/) · [안내](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/README.md) · [변경](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/docs/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/dboc/static/basics.js) |
| FAC 이지스 | v0.7.0 → v0.8.0 | Ubuntu 22.04와 24.04에서 각각 입력 28,000개를 대조해 잘못 허용하거나 차단한 결과는 없었습니다. 시뮬레이터 비교는 지원하는 새 연결 12,890개로 한정했습니다. 실제 LAN, 물리 네트워크 카드, 재부팅, 실물 인쇄와 학생 평가는 미실시입니다. | [받기](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/releases/tag/v0.8.0) · [이력](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/commits/v0.8.0/) · [안내](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/README.md) · [변경](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/frontend/js/edu/academy-policy.js) |
| KSC 스카우트 | v1.7.2 → v1.8.0 | Kali 가상 머신에서 자동 시험 978건과 Chromium 수업 965회, 화면 검사 2,640건을 확인했습니다. 기존 교육 예제 110건 중 70건을 실행해 대조했습니다. 실습 서버 시험 15건은 제외했습니다. | [받기](https://github.com/hacknyang-back/Kali-Security-Center-KSC/releases/tag/v1.8.0) · [이력](https://github.com/hacknyang-back/Kali-Security-Center-KSC/commits/v1.8.0/) · [안내](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/README.md) · [변경](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/README.md) · [구현](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/ksc/evidence.py) |
| SOC 센티넬 | v1.4.0 → v1.5.0 | Ubuntu 22.04와 24.04에서 각각 965개 시험을 통과했습니다. 격리한 실제 Wazuh Manager 4.14.11-1에서 규칙 32개와 업데이트, 복구를 확인했습니다. 별도 합성 사례 500개에서 공격 574개 중 573개를 찾고 49건을 잘못 알렸습니다. 실제 망의 탐지율은 확인하지 않았습니다. | [받기](https://github.com/hacknyang-back/Security-Operations-Center-SOC/releases/tag/v1.5.0) · [이력](https://github.com/hacknyang-back/Security-Operations-Center-SOC/commits/v1.5.0/) · [안내](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/README.md) · [변경](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/soc/correlate.py) · [성능](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/docs/PERFORMANCE_v1.4.0.md) |
| SAC 프리즘 | v0.7.2 유지 | 시험 도우미의 기준만 바꾼 경우를 수정의 증거로 받지 않게 고쳤습니다. 자동 시험 1,906개를 통과했습니다. 실제 클라우드 계정은 시험하지 않았습니다. | [받기](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/releases/tag/v0.7.2) · [이력](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/commits/v0.7.2/) · [안내](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/blob/v0.7.2/README.md) · [변경](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/blob/v0.7.2/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/blob/v0.7.2/docs/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/blob/v0.7.2/STATUS.md) · [구현](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/blob/v0.7.2/prism/proof.py) |
| DFC 루페 | v0.6.0 → v0.7.0 | Windows 자동 시험 690건 통과, 39건 건너뜀, 장치 관련 5건은 미리 제외했습니다. 합성 실습에서는 삭제 파일 18개 중 17개의 등급이 정답과 같았습니다. 실제 매체의 복구율은 아닙니다. | [받기](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/releases/tag/v0.7.0) · [이력](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/commits/v0.7.0/) · [안내](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/README.md) · [변경](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/docs/windows/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/backend/dfc/academy.py) · [과정](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/docs/ACADEMY_MATRIX.md) |
| MFC 트레이스 | v0.3.0 유지 | 만든 휴대폰 자료 1,515개에 흔적을 넣고 결과를 대조했습니다. 실제 휴대폰과 연결해 확인한 결과는 아닙니다. | [받기](https://github.com/hacknyang-back/Mobile-Forensics-Center/releases/tag/v0.3.0) · [이력](https://github.com/hacknyang-back/Mobile-Forensics-Center/commits/v0.3.0/) · [안내](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/README.md) · [변경](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/docs/security/verification.md) · [계획](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/src/hacknyang/analyze.py) · [채점](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/docs/devlog/v0.3.0-answer-key.md) |
| FRC 레스큐 | v0.2.0 유지 | 8GB USB에서 지운 시험 파일 44개를 모두 되찾았습니다. NTFS 빠른 포맷 뒤에는 40개였습니다. 다른 저장 장치로 넓혀 해석할 수 없습니다. | [받기](https://github.com/hacknyang-back/File-Recovery-Center-FRC/releases/tag/v0.2.0) · [이력](https://github.com/hacknyang-back/File-Recovery-Center-FRC/commits/v0.2.0/) · [안내](https://github.com/hacknyang-back/File-Recovery-Center-FRC/blob/v0.2.0/README.md) · [검증](https://github.com/hacknyang-back/File-Recovery-Center-FRC/blob/v0.2.0/docs/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/File-Recovery-Center-FRC/blob/v0.2.0/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/File-Recovery-Center-FRC/blob/v0.2.0/src/Frc.Core/Jobs/RecoveryJob.cs) · [개발 기록](https://github.com/hacknyang-back/File-Recovery-Center-FRC/blob/v0.2.0/docs/DEVLOG.md) |
| DRC 노아 | Linux v0.6.0 유지 · Windows v0.3.0 → v0.4.1 | 리눅스 가상 컴퓨터에서 주문 50만 건에 초당 200건을 쓰며 백업했습니다. MySQL 쓰기 시간의 중앙값은 5.1에서 8.6밀리초로 늘었습니다. 한가한 시간에 백업하세요. | [받기](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/releases/tag/v0.6.0) · [이력](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/commits/v0.6.0/) · [안내](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.6.0/README.md) · [변경](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.6.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.6.0/docs/linux/TO_VERIFY.md) · [계획](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.6.0/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.6.0/internal/app/backup.go) |
| ITOC 아틀라스 | v1.3.0 유지 | 실제 PostgreSQL에서 단위 시험과 API 시험 413개를 통과했습니다. 직원 PC의 점검과 개발자 PC의 차단은 서로 다른 기능입니다. | [받기](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/releases/tag/v1.3.0) · [이력](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/commits/v1.3.0/) · [안내](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/v1.3.0/README.md) · [변경](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/v1.3.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/v1.3.0/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/v1.3.0/PROJECT_STATUS.md) · [구현](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/v1.3.0/apps/api/src/modules/tickets/service.ts) |
| TAC 액세스 | v1.7.0 → v1.7.1 | Windows에서 여러 탭을 열 때 쓰는 메모리는 줄었습니다. 실제 한글 입력기와 8시간 연속 사용은 확인하지 않았습니다. | [받기](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/releases/tag/v1.7.1) · [이력](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/commits/v1.7.1/) · [안내](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/blob/v1.7.1/README.md) · [변경](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/blob/v1.7.1/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/blob/v1.7.1/docs/TEST_MATRIX.md) · [계획](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/blob/v1.7.1/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/blob/v1.7.1/src/terminal.ts) |
| PVC 볼트 | v0.2.0 유지 | 단위 시험 222개를 통과했습니다. Galaxy S24+에서는 시험 계정으로 지문과 자동 채우기, 패스키를 확인했습니다. 다른 폰으로 옮기기는 아직입니다. | [받기](https://github.com/hacknyang-back/Password-Vault-Center-PVC/releases/tag/v0.2.0) · [이력](https://github.com/hacknyang-back/Password-Vault-Center-PVC/commits/v0.2.0/) · [안내](https://github.com/hacknyang-back/Password-Vault-Center-PVC/blob/v0.2.0/README.md) · [검증](https://github.com/hacknyang-back/Password-Vault-Center-PVC/blob/v0.2.0/docs/testing/TEST_MATRIX.md) · [계획](https://github.com/hacknyang-back/Password-Vault-Center-PVC/blob/v0.2.0/README.md) · [구현](https://github.com/hacknyang-back/Password-Vault-Center-PVC/blob/v0.2.0/app/src/main/kotlin/com/hacknyang/pvm/backup/KdbxBackup.kt) |
| SCC 스냅 | v0.2.0 → v0.3.0 | 자동 시험 223개와 실제 입력 시험 53개를 통과했습니다. 일회용 Windows에서 합성 화면으로 120분간 시험했습니다. 실제 교실의 혼합 배율과 프로젝터는 확인하지 않았습니다. | [받기](https://github.com/hacknyang-back/SCC/releases/tag/v0.3.0) · [이력](https://github.com/hacknyang-back/SCC/commits/v0.3.0/) · [안내](https://github.com/hacknyang-back/SCC/blob/v0.3.0/README.md) · [변경](https://github.com/hacknyang-back/SCC/blob/v0.3.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/SCC/blob/v0.3.0/docs/bench/0.3.0/release.md) · [계획](https://github.com/hacknyang-back/SCC/blob/v0.3.0/NEXT.md) · [구현](https://github.com/hacknyang-back/SCC/blob/v0.3.0/src/HackNyang.SCC/Capture/ScreenCapturer.cs) |
| WFC 플로우 | v0.7.2 → v0.8.0 | 공개판에서 합성 자료로 Chromium, Firefox, WebKit과 세 수업의 아홉 조합을 확인했습니다. Windows에서 수업별로 30회씩 전환해도 그림과 진도를 유지했습니다. 60분 시험은 발행 전 기록입니다. | [받기](https://github.com/hacknyang-back/Workflow-Center/releases/tag/v0.8.0) · [이력](https://github.com/hacknyang-back/Workflow-Center/commits/v0.8.0/) · [안내](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/README.md) · [변경](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/docs/VERIFICATION.md) · [계획](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/docs/ROADMAP.md) · [구현](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/src/board.js) |

## v1.8.0에서 더한 다섯 제품

소개를 정식 버전에 맞춘 것은 도트, 부스트, 파인더다. 파인더는 2027년 1월 3일에 다시 검토했다. 체인저(v0.5.0)와 아레나(v0.1.0)도 1월 3일에 릴리스가 나왔지만, 아래의 글은 그 전의 것이다.

| 제품 | 소개 기준 | 방문자가 확인할 내용 | 공개 원문 |
| --- | --- | --- | --- |
| ATC 도트 | v0.4.2 | 프로그램에는 아직 옛 이름 "도트냥"이 나온다. 실행 파일에 서명이 없다. | [받기](https://github.com/hacknyang-back/HackNyang-Dot-Cat/releases/tag/v0.4.2) · [안내](https://github.com/hacknyang-back/HackNyang-Dot-Cat/blob/v0.4.2/README.md) |
| FFC 파인더 | v0.5.0-preview.1 (시험판) → v0.6.0 | 첫 정식판 v0.5.0에서 단축키로 부르는 검색창이, v0.6.0에서 똑같은 파일 치우기와 종류별로 나누기, 되돌리기가 생겼다. 직접 만든 시험 파일로만 확인했다. 실제 OneDrive 폴더, 정리 도중 뽑은 외장 드라이브, 갑자기 나간 전원, Windows 10은 확인하지 않았다. 사진 속 글자는 아직 찾지 못한다. | [받기](https://github.com/hacknyang-back/HackNyang-Finder/releases/tag/v0.6.0) · [안내](https://github.com/hacknyang-back/HackNyang-Finder/blob/v0.6.0/README.md) · [변경](https://github.com/hacknyang-back/HackNyang-Finder/blob/v0.6.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/HackNyang-Finder/blob/v0.6.0/docs/VERIFICATION-v06.md) |
| PBC 부스트 | v0.2.0-preview.1 (시험판) → v0.4.0 | 첫 정식판 v0.3.0부터 앱 닫기, CPU 양보, 광고와 추천 끄기, 모두 되돌리기가 됩니다. 관리자 권한이 필요한 항목은 실제 권한 창을 거쳐 시험하지 않았고, 앱 닫기와 양보는 시험용 앱으로만 확인했습니다. | [받기](https://github.com/hacknyang-back/HackNyang-Boost/releases/tag/v0.4.0) · [안내](https://github.com/hacknyang-back/HackNyang-Boost/blob/v0.4.0/README.md) · [변경](https://github.com/hacknyang-back/HackNyang-Boost/blob/v0.4.0/CHANGELOG.md) · [검증](https://github.com/hacknyang-back/HackNyang-Boost/blob/v0.4.0/DEV_LOG.md) |
| MCC 체인저 | 개발 중 (커밋 `bfc9002`) | 받을 수 있는 버전이 없다. 사진에서 읽은 글자에는 틀린 곳이 남는다. | [저장소](https://github.com/hacknyang-back/HackNyang-Converter) |
| AAC 아레나 | 개발 중 (커밋 `a65510e`) | 받을 수 있는 버전이 없다. 실제 AI 모델과 끝까지 한 경기를 해 보지 않았다. | [저장소](https://github.com/hacknyang-back/Arena) |

## 판정과 제외 범위

- DFC v0.7.0은 기본 브랜치와 공개 태그의 코드가 달라 문서와 구현을 태그에서 대조했다. Windows용 실행 ZIP과 엔진 소스는 용도가 다르다. 690건은 Windows 시험이며, 이전 리눅스 시험 수와 합산하지 않았다.
- TAC v1.7.1의 메모리와 탭 복제 시간은 같은 PC의 루프백 시험이다. 입력 지연의 개선을 일반화하지 않았고 첫 다운로드 중단 시험이 지연된 사실을 남겼다.
- SOC의 정답지 채점은 합성 경보를 사건으로 묶는 기능에 한정한다. 실제 환경의 탐지율과 계획 단계의 기능은 포함하지 않았다.
- FRC와 PVC는 해당 태그에 최상위 CHANGELOG가 없어 릴리스 설명과 개발 이력, 검증 문서를 사용했다. ITOC의 발행 후 실사용 기록은 [별도 검증 기록](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/d13f5a6dc222b12ef6aac7122006838e5d6b2f3f/VERIFICATION.md)에서 확인할 수 있다.
- 내려받기는 GitHub 공식 릴리스에서 진행한다. 별도 파일을 올리지 않은 제품에는 GitHub의 소스 압축 파일을 안내하고, DRC는 Linux와 Windows의 정식 배포 파일을 따로 확인한다.

## 처리 시간과 자원 사용량

아래 화살표는 각 행에 적은 조건의 전후 값이다. 시험 개수는 속도와 구분한다. 개발 중 비교, 서로 다른 환경, 한 번의 측정은 공개판 전체의 개선율로 환산하지 않았다. 별도 근거가 없는 항목은 개선 원인과 변화량을 판단할 수 없다.

### MAO 아르콘

Ubuntu 22 가상 머신에서 20초씩 걸리는 모의 작업 네 개를 한 줄로 실행하면 83.6초, 둘씩 실행하면 51초였습니다. 대기 시간이 겹치는 효과입니다. 실제 AI의 응답 시간과 비용은 비교하지 않았습니다. 나눈 뒤 하나씩 하면 91.5초로 더 늦다. 별도 Ubuntu 22.04 2코어 VM, GPU 없이 Chromium 1440×900에서 v0.4.0과 v0.5.0을 두 번씩 교차했다. 움직임이 적을 때 그리는 횟수를 줄여 대기 CPU 20.6·21.0→12.8·13.6%, 다시 열 때 전송량 1,367·1,366→11·11KB. 시작 시간과 서버 메모리 개선은 확인하지 못했다.

[측정 범위](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO/blob/v0.5.0/docs/VERIFICATION.md)

### HKC 네오

공개 비교 자료가 없어 속도와 메모리 변화는 확인할 수 없습니다. 예시 위키에서 기능만 살펴볼 수 있습니다.

### LAC 프롬프트

Ubuntu 22.04.5 가상 머신에서 처음 그리는 목록을 60줄로 줄였습니다. v1.3.1과 v1.4.0의 첫 화면 중앙값은 첫 3회에서 615→459ms였지만, 3회를 더한 6회에서는 498→673ms, 조건을 맞춰 따로 잰 9회에서는 558→579ms였습니다. 첫 화면이 빨라졌다고 볼 수 없습니다. 서비스 첫 조작도 첫 3회는 432→287ms, 6회는 355→410ms였고, 6회 가운데 가장 오래 걸린 조작은 536→643ms로 늘었습니다. 4 vCPU, 약 8GiB, Python 3.10, Chromium 1366×768, 로컬 접속 3회 교차. 검색과 더 보기는 유지했다. 브라우저 작업 1,121→659ms, 작업 중 한 코어 기준 CPU 67.82→91.77%, 서버 RSS 59.63→60.00MiB. 별도 연속 시험에서 서버 +1.27MiB, 브라우저 +56.8MiB. 앞서 v1.2.1에서 실제 서버의 서비스 목록은 8→0.19초, 외부 명령 최대 대기는 7.8→0.04초였다.

[측정 범위](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.0/docs/education/PERFORMANCE.md) [docs/PERFORMANCE.md](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.0/docs/PERFORMANCE.md) [docs/education/VERIFICATION.md](https://github.com/hacknyang-back/Linux-Administration-Center-LAC/blob/v1.4.0/docs/education/VERIFICATION.md)

저장 전후에 서비스가 모두 실행 중이어도 같은 실행인지 시작 시각과 실행 번호로 확인하세요. vi로 저장한 파일을 다시 읽고 다른 사람이 고친 내용과 충돌하면 덮어쓰지 않습니다. 로그인한 뒤 한국어와 영어로 실습하거나 docs/education/index.html을 열어 한국어 교재를 인쇄하세요. 설정을 저장해도 서비스가 자동으로 다시 시작되지는 않습니다.

기존 설치를 백업하세요. lac-1.4.1.tar.gz와 SHA256SUMS를 같은 폴더에 받아 sha256sum -c SHA256SUMS로 확인하고 압축을 풉니다. 새 설치는 일반 사용자로 ./install.sh --service를 실행하고 시스템 변경에 필요한 도우미는 설치 안내를 따르세요. v1.3.0 이상에서는 기존 폴더에서 ./run.sh update로 올리고, 도우미는 다시 설치하지 않습니다.

### DAC 독

전용 Docker에서 편집 중의 반복 조회와 중복 전송을 줄였습니다. 외부 명령이 끝나고 생성 결과가 보이기까지 중앙값은 4,345→29ms, 삭제는 4,425→319ms였습니다. 조회 시점에 따라 달라집니다. 실제 Engine 6회에서 vi 저장도 2,313→820ms. 별도 모의 Engine은 Ubuntu 22.04.5, 4 vCPU, Node 26.15.1, Chromium 1366×768, v0.5.0과 v0.6.0 교차 6회. 정지한 SVG를 다시 그리지 않아 대기 4초 CPU 중앙값 21→0%(반올림), RSS 808→797MiB, 요청 103→85회, 수신 2,798,307→2,268,529바이트, 렌더러 작업 2,668→2,002ms. 첫 목록 조작 p95는 583→595ms. 별도 60분 482회 전환에서 페이지 오류 0건이나 처음과 끝 10분의 RSS 중앙값 +90MiB, 전환 p95 +22ms. 다중 사용자 미확인.

[측정 범위](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/docs/TEST_REPORT.md) [docs/CLASS_BENCHMARK.md](https://github.com/hacknyang-back/Docker-Administration-Center-DAC/blob/v0.6.0/docs/CLASS_BENCHMARK.md)

11단원에서 app과 db를 열고 Compose Studio에서 같은 요청을 보낸 뒤 결과를 고정하세요. vi 저장, 재시작, 재생성, 다시 만들어 교체하기를 비교합니다. 14·17단원에서 같은 주소의 응답과 상태 검사를 따로 확인하세요. 비교 화면은 지정한 실습 두 개에서 열립니다. 정규 과정 17단원, 명령 묶음 76개, 모듈 39개와 Easy 20단계를 함께 씁니다.

기존 프로그램을 끄고 자료와 작업 폴더를 백업하세요. Ubuntu에 전용 Docker Engine, Compose, Buildx와 Node.js 22.18 이상을 준비합니다. 세 파일을 받아 sha256sum -c SHA256SUMS로 확인하고 압축을 푼 폴더에서 sha256sum -c ../dac-dock-v0.6.0-files.sha256 뒤 ./install.sh를 실행하세요.

### KAC 큐브

v0.8.0에서 같은 Pod의 상태를 여러 번 계산하지 않게 했습니다. Pod 5,000개의 진단 계산은 259→185ms로 줄었지만 화면이 더 빨리 열린다는 근거는 없습니다. 100~5,000 Pod 규모별 비교. 샘플 Deployment 상세 요청 94→55회, 10초에 변경 10회일 때 510→78회. 모의 시간 30걸음 125→71ms. 실제 클러스터 전체 처리량은 미확인.

[측정 범위](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.8.0/docs/PERFORMANCE.md) [CHANGELOG.md](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC/blob/v0.8.0/CHANGELOG.md)

### DBOC 마에스트로

v1.6.0-maestro · 학습·설계에서 DB 기초를 열고 강의 시연으로 들어갑니다. 첫 5분의 주문 R13에서 요청 키는 그대로 두고 조회 조건과 거래 완료 시점, 복제 서버가 받은 기록과 적용한 기록을 비교하세요. 주문이 보이지 않는 이유를 찾은 뒤 다시 주문할지 판단합니다. 5분 시연에서 시작해 50분에는 두 표를 잇는 조건과 두 세션을 비교하고 90분에는 백업 시점에 따라 어떤 주문이 남는지 확인합니다. 목차에서 학생용 A4 실습지와 강사용 시연표를 따로 받습니다. 운영 메뉴와 계정이 숨겨진 뒤에만 시연 탭을 공유하세요.

예열 뒤 S05 단원 열기의 p95는 117.7→78.4ms, S07 전환은 103.0→61.5ms로 줄었습니다. 새 브라우저에서는 평가 자료도 처음에 읽어 첫 조작이 더 느렸습니다. 재시험 p95는 308.1→374.0ms였습니다. 수업 전에 단원을 한 번 열어 두세요. Ubuntu 22.04 한 VM, 논리 CPU 4개, 약 7.7 GiB, Chromium 1366×768. v1.5.0과 교육 개발판, v1.6.0을 예열하고 순서를 바꿔 20회씩 두 묶음으로 비교했다. 최근 여섯 파일까지 재사용한다. S05와 S07의 p95는 위와 같고 목차는 약 4ms 늘었다. 새 프로필의 첫 조작 p95는 364.7→508.3ms로 늘어 20개씩 재시험했다. 초기 관찰과 평가 모듈 네 개가 추가됐다. 실제 수강생의 성취도와 실물 투사는 미확인이다.

[수업](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/docs/evidence/20270102/CLASS.md) · [검증](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/docs/evidence/20270102/RESULTS.md) · [설치](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/docs/INSTALL.md) · [구현](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/dboc/static/basics/observe.js) · [화면 원본](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.6.0-maestro/docs/evidence/20270102/replica.png)

**이전 판의 측정**

서버마다 연결 하나로 묻고 모아서 저장합니다. 모의 서버 50대에서 SQL 수집이 v1.3.2의 1,072ms에서 v1.4.0의 385ms로 줄었습니다. 개요 화면은 차이가 없었습니다. 교차 5회씩 중앙값. 모의 5대 131→47ms, 20대 385→149ms. 50대 대기 CPU 18.2→8.3%, 메모리 67.5→66.6MB. 실제 DB의 쿼리 처리량과 구분한다.

[측정 범위](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC/blob/v1.5.0-maestro/CHANGELOG.md)

### FAC 이지스

v0.8.0 · 한 가상 머신에서 브라우저와 전용 터미널을 나란히 엽니다. 출발 포트와 실험 번호로 기존 연결과 새 연결을 구분하세요. 시뮬레이터는 새 연결을 판단합니다. 커널의 공유 횟수 변화와 서버 수신 기록, 요청자의 응답을 함께 확인하세요. 5부 19단원, 23개 레슨, 31개 실습에 다섯 장면과 90분 종합 과제가 이어집니다. 시간 초과, 기존 연결, 주소 변환, 예상과 달라진 지점, 복구 결과를 차례로 설명합니다. 확정과 취소, 시간 초과와 프로세스 중단 뒤에도 다시 요청해 복구를 확인합니다.

합성 세션 600개에서 중복 조회를 없애 첫 요청은 두 번에서 한 번, 표시 시간 중앙값은 266→194ms로 줄었습니다. 첫 조작은 736→1,149ms로 늘었습니다. 연속 수업에서도 브라우저와 시험 도구가 쓰는 메모리가 늘어 전체가 빨라졌다고 보기는 어렵습니다. Ubuntu 22.04.5, 4 vCPU, 7.7 GiB. 합성 세션에서 이전 판·시작점·후보 표시 중앙값 266·197·194ms, 첫 조작 736·1,233·1,149ms. 같은 코드의 두 기준에서도 편차가 컸다. 별도 연속 시험에서 처음과 마지막 10분의 FAC 본체 RSS 중앙값은 61.7→62.0MiB, 브라우저와 시험 도구 합계는 1,260.6→1,526.5MiB였다. 중복 기록 전송을 줄였지만 두 장면의 요청 수도 달라 전체 전송량 차이를 단일 변경의 효과로 환산하지 않았다.

[수업](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/docs/education/CLASSROOM.md) · [검증](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/docs/verification/v0.8.0/README.md) · [연속 실습](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/docs/verification/v0.8.0/SOAK.md) · [구현](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/frontend/js/edu/classroom.js) · [화면 원본](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.8.0/docs/screenshots/readme/classroom.png)

**이전 판의 측정**

규칙 1,000개를 변환하는 시간은 v0.5.1에서 107ms, v0.6.0에서 46ms였습니다. Ubuntu 22.04에서 커널과 맞춰 보는 단계까지 포함하면 첫 적용은 1.03초에서 1.47초로 늘었습니다. 같은 주소를 한 번만 풀어 변환한다. 확정할 구성을 따로 올려 커널과 대조하므로 적용 비용은 늘었다. v0.5.1→v0.6.0 교차 중앙값은 Ubuntu 22.04에서 107.38→46.34ms, 첫 적용 1,027.49→1,471.20ms. Ubuntu 24.04에서 각각 78.42→35.79ms, 624.74→846.81ms.

[측정 범위](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC/blob/v0.7.0/docs/verification/v0.6.0/README.md)

### KSC 스카우트

v1.8.0 · 학습·지식에서 한국어와 영어로 제공하는 정보보안 교육 과정을 여세요. 정보보안 교육 과정 4부 19단원에서 저장된 결과를 비교하고 정상 동작의 근거와 조치를 학생 보고서에 적으세요. 기존 교육 기록 110건에서 실행 시각과 도구 정보 또는 미실시 사유를 먼저 확인하세요. 11단원의 새 비교 예시 6개는 합성 자료입니다. 정상 기능이 유지되는지 확인한 근거까지 남겨 보세요.

기존 앱을 종료하고 데이터 폴더 전체를 백업하세요. Kali Linux에서 Source code를 풀고 SHA256SUMS를 확인한 뒤 일반 계정으로 install.sh와 run.sh를 차례로 실행하세요. 업데이트 후 다시 로그인하세요.

발행된 tar.gz에서 검증합 609개를 확인했습니다. Chromium에서 비교, 저장, 학생 출력 6회를 포함한 확인 기록은 25.20초였습니다. 이전 판과 같은 조건으로 속도를 비교한 수치는 없습니다.

[수업 안내](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/README.md) · [검증과 한계](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/docs/education/SCOUT_CLASSROOM_VERIFICATION.md) · [화면 원본](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.8.0/docs/screenshots/ksc-academy.webp)

**이전 판의 측정**

같은 클라우드 환경에서 무선 기지국 16,000개를 읽는 시간이 v1.6.0의 25.4초에서 v1.6.1의 0.9초로 줄었습니다. 색인으로 중복을 찾고 500개씩 저장합니다. 무선 장비의 수집 속도와는 다릅니다. 8,000개도 7.3→0.3초. 파일 반입을 별도 작업으로 분리했다.

[측정 범위](https://github.com/hacknyang-back/Kali-Security-Center-KSC/blob/v1.7.2/CHANGELOG.md)

### SOC 센티넬

v1.5.0 개발 중 임시 DB에 만든 로그 100만 건을 넣었습니다. 기록 파일 관리 방식을 바꿔 WAL은 두 번 모두 16MiB로 줄었지만 처음 넣는 시간은 6.4~8.7% 늘었습니다. 후보 b4f86b과 수정 355b50의 체크포인트 간격 비교. WAL 29.32→16.00, 31.37→16.00MiB. 반입 123.080→130.931초, 103.855→112.843초. 별도 로컬 초당 2,000건 × 301초는 대기분 처리 후 602,000건 일치. 지속 처리 보장은 없다. v1.3.1→1.4.0 합성 100만 건의 7일 검색은 분석가 892→418ms, 열람자 1,866→504ms. 사건을 묶는 시간은 늘었다.

[측정 범위](https://github.com/hacknyang-back/Security-Operations-Center-SOC/blob/v1.5.0/VERIFICATION.md)

FAC·LAC·KSC 파일을 먼저 보고 가져오세요. 자동 반입은 처음에는 꺼져 있습니다. 설치마다 밀린 양을 보고 일부 Sigma 규칙을 Wazuh 경보용으로 바꿔 과거 사건을 다시 재생합니다. 24단원에서 LV1부터 LV8까지 진도를 이어 가고 강사 평가를 받습니다. 학습 단계가 올라가도 운영 권한은 그대로입니다. 오프라인 지표의 점수 근거와 실행 전 대응 절차를 확인하세요.

기존 자료를 백업하세요. hacknyang-soc-sentinel-1.5.0.tar.gz와 SHA256SUMS를 받아 sha256sum -c SHA256SUMS로 확인한 뒤 압축을 풉니다. 새 설치는 설치 안내를 따르고 기존 설치는 이벤트까지 백업한 뒤 soc-ctl update와 soc-ctl verify로 확인하세요. 로그 파일이 바뀌거나 짧아질 때 중복과 누락이 생기던 문제를 고쳤습니다.

합성 이야기 3,000개에서 사건 혼합 3건, 분할 2건, 필수 경보 누락 52건이 수정 후 모두 0건이었다. 별도 500개 시험과 표본이 다르다. 실제 장비 연동과 보안 점검 7개는 미확인이다. STEP 10은 계획이다.

### SAC 프리즘

짧은 작업이 끝났는지 처음에 더 자주 확인합니다. 가상 머신에서 파일 12개를 검사한 시간은 v0.6.0의 5.17초에서 v0.7.0의 3.72초로 줄었습니다. 큰 저장소의 전체 시간은 차이를 확인하기 어려웠습니다. 개발 VM 4 vCPU, RAM 7.9GB, 다른 창을 연 채 5회씩 교차한 중앙값. 대기 메모리 90.8→91.6MB는 범위가 겹친다.

[측정 범위](https://github.com/hacknyang-back/Security-Assessment-Center-SAC/blob/v0.7.2/docs/VERIFICATION.md)

### DFC 루페

v0.7.0 개발 중 화면에 50개씩 보여 주고 중복 조회를 줄였습니다. 자료 3,000건에서 작업 화면의 서버 처리 시간은 198.65→1.97ms, HTML 보고서는 211.19→88.39ms였습니다. 디스크를 읽는 속도와는 다릅니다. 별도 Windows 60분 719회 시험에서 보고서 12→66ms. 대기 뒤 메모리가 원래대로 돌아오지 않았다. 별도 4코어 VM의 과정 첫 화면은 본문을 미리 받지 않아 18단원과 복제한 100단원에서 248·245ms, JS 힙 모두 2.36MB였다(로컬 각 9회 중앙값).

[측정 범위](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/docs/PERFORMANCE_v0.7.0.md) [CHANGELOG.md](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/CHANGELOG.md) [docs/windows/VERIFICATION.md](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC/blob/v0.7.0/docs/windows/VERIFICATION.md)

### MFC 트레이스

정답을 아는 자료로 찾은 흔적과 빠진 흔적을 셌습니다. 같은 휴대폰에서 처리 시간이나 메모리를 전후로 비교한 값은 확인하지 못했습니다. 응답을 0.1초로 설정한 모의 시험에서 앱당 약 0.19초. 300개 뒤의 앱도 검사하도록 개수 제한을 없애고 시간 한도 10분을 뒀다. 검사 범위 변경이며 속도 개선율은 확인 불가.

[측정 범위](https://github.com/hacknyang-back/Mobile-Forensics-Center/blob/v0.3.0/docs/devlog/v0.3.0-answer-key.md)

### FRC 레스큐

만든 결과 100만 개를 보이지 않는 화면에 그렸을 때 창을 열며 가장 길게 멈춘 시간은 207~243ms였습니다. 이전 판과의 속도 차이나 실제 디스크 복구 시간은 이 시험으로 알 수 없습니다. 목록 읽기를 화면 처리에서 분리. 목록을 훑을 때 가장 긴 멈춤 61~67ms, 격자는 102~150ms. 이전 수치 미확인.

[측정 범위](https://github.com/hacknyang-back/File-Recovery-Center-FRC/blob/v0.2.0/docs/VERIFICATION.md)

### DRC 노아

**2027년 1월 2일 추가 확인** · [Linux v0.6.0](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/releases/tag/v0.6.0)은 DB와 재해 훈련을 지원한다. 당시 릴리스에 적힌 Windows 링크는 이전 판이다. [Windows v0.4.1](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/releases/tag/v0.4.1)은 폴더 백업과 잠긴 S3 사본, 원격 장애 중 로컬 백업, 복구 종이를 지원한다. 권한과 추가 데이터 스트림은 자동 복제하지 않는다.

Windows 설치용 EXE에는 서명이 없습니다. EXE 또는 설치 없이 쓰는 ZIP과 SHA256SUMS-windows를 받아 이름과 해시를 확인하세요. 차단되면 중지하세요. 교체 전에 마지막 정상 사본을 새 폴더에 복원하고 복구 종이와 사본을 보관하세요. 같은 설정으로 두 프로그램을 함께 켜지 마세요.

격리한 MinIO, Windows와 리눅스 사이의 실제 복원, VSS, 설치와 120분 시험을 확인했습니다. 외부 클라우드, 실제 USB와 NAS, 8시간 시험, 사용자가 혼자 복구하는 훈련은 미확인입니다. 전송이 끝나도 새 폴더에 되살려 원본과 견주기 전에는 복원 성공을 알 수 없습니다. [설치](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.4.1/docs/windows/README.md) · [시험 기록](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.4.1/docs/windows/STATUS.md) · [발행 후 재검사](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/main/docs/windows/STATUS.md)

아래 DB 수치는 Linux 시험이다. Windows와 같은 조건에서 비교한 값은 확인하지 못했다.

백업 중 쓰기가 늦어지는 정도를 따로 쟀습니다. 같은 부하에서 MariaDB는 3.9→5.9ms였습니다. 버전 간 비교가 아니라 백업을 시작하기 전과 진행 중의 차이입니다. Linux VM 2 CPU, 8GB, 주문 50만 건에 초당 200건 쓰기. MySQL 중앙값도 5.1→8.6ms. PostgreSQL 2.0→2.4ms. 같은 디스크에서 11분 지난 파일 10만 개의 첫 백업과 변경 없는 재백업은 49→8초, 새 자료는 다시 읽어 99→73초였다.

[측정 범위](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC/blob/v0.6.0/README.md)

### ITOC 아틀라스

v1.2.0 가상 머신에서 사용자 10명의 요청을 10분간 보냈습니다. 8,845건 중 실패는 없었고 95%가 34ms 안에 끝났습니다. 버전 간 차이나 최대 인원은 확인하지 않았습니다. 2코어 8GB VM의 부하 시험. 이전 수치와 개선 원인은 확인 불가.

[측정 범위](https://github.com/hacknyang-back/IT-Operations-Center-ITOC/blob/v1.3.0/VERIFICATION.md)

### TAC 액세스

같은 Windows PC 안에서 SSH 연결 32개를 열고 v1.7.0과 v1.7.1을 비교했습니다. 그래픽 처리와 타이머 부담을 줄여 메모리는 1,257.32→683.2MiB로 줄었지만 입력 지연은 꾸준히 줄지 않았습니다. 루프백 교차 3회 중앙값. 탭 1→30개 복제 1,262→1,000ms. 첫 다운로드 시험은 407초에도 진행 중이었으나 감시 제한을 넘어 실패했다. 외부 네트워크는 미포함.

[측정 범위](https://github.com/hacknyang-back/Terminal-Access-Center-TAC/blob/v1.7.1/docs/TEST_MATRIX.md)

### PVC 볼트

Galaxy S24+ 한 기기에서 설정별 시간과 메모리 사용에 문제가 없는지 확인했습니다. 같은 설정으로 이전 판과 견준 값이나 다른 기기에서의 차이는 확인하지 못했습니다.

[측정 범위](https://github.com/hacknyang-back/Password-Vault-Center-PVC/blob/v0.2.0/docs/testing/TEST_MATRIX.md)

### SCC 스냅

v0.3.0 · Ctrl+Shift+F2로 멈추고 F1로 수업 메뉴를 여세요. F3을 누르고 있으면 판서만 잠시 사라집니다. Ctrl+F4로 이전 화면을 남기고 바뀐 화면에서 F4와 Space로 차이를 보여 주세요. F6으로 칠판을 열고 같은 키로 돌아옵니다. 강의 세션에서 직접 담은 장면만 고르면 Ctrl+Enter로 갱신하고 Ctrl+Shift+Enter로 별도 사본을 남길 수 있습니다. B로 민감한 부분을 덮고 학생용 HTML, Markdown, PNG를 미리 보세요. 편집 원본에는 원래 화면이 남습니다.

설정과 강의 폴더를 백업하고 이전 앱을 종료하세요. Windows 10·11 x64용 ZIP을 새 폴더에 풀고 ZIP과 EXE의 SHA-256을 확인한 뒤 실행하세요.

120분 시험 중 화면 정지 100회의 중앙값은 272.5ms, 상위 5% 경계는 295ms, 최대는 307ms였습니다. 실제 강의 PC의 첫 화면 속도나 구판과의 차이를 나타내지 않습니다.

[수업 안내](https://github.com/hacknyang-back/SCC/blob/v0.3.0/docs/USAGE.md) · [검증과 한계](https://github.com/hacknyang-back/SCC/blob/v0.3.0/docs/bench/0.3.0/release.md) · [화면 원본](https://github.com/hacknyang-back/SCC/blob/v0.3.0/docs/images/settings-toolbar.png)

**이전 판의 측정**

Windows에서 만든 1080p 장면 10개를 학생용으로 내보낼 때 v0.1.3은 약 8.95초, v0.2.0은 약 3.12초가 걸렸습니다. 실제 4K 모니터를 두 대 연결해 잰 값은 아닙니다. GitHub Windows 4코어에서 두 판을 교대로 두 번씩 측정. 원본을 24비트 PNG로 저장해 작은 장면을 다시 열 때 약 6ms 늘었다. 그리기와 저장 처리 변경 후 200획 다시 저장 78.2·79.9→47.2·46.7ms. 실제 실행 파일 대기 메모리 7.84→7.77MB는 범위가 겹친다.

[측정 범위](https://github.com/hacknyang-back/SCC/blob/v0.2.0/docs/bench/README.md)

### WFC 플로우

v0.8.0 · 견본 고치기 → 주문 조회가 왜 실패했나 → 구조 설명하기 → 구조 발표를 선택하세요. 주문 조회 견본에서 정상 경로를 따라간 뒤 502 응답에서 멈추세요. 가상 기록을 열기 전에 어느 구간을 먼저 확인할지 물어보세요. 5분 시연에서는 프록시 기록과 수신 포트를 보여 주고 복구된 응답과 주문 내용을 함께 대조하세요. 50분 수업에서는 학생용을 배포한 뒤 같은 판의 강사 원본에 회신을 모아 막힌 곳을 다시 설명하세요.

작업을 백업하고 SHA256SUMS로 내려받은 파일을 확인하세요. 공식 HTML은 최신 브라우저에서 오프라인으로 엽니다. Windows에서는 EXE로 바로 실행하거나 Setup으로 현재 사용자에게 설치하세요. 학생용은 답을 빼고 연습용은 답을 담습니다. 출처를 모르는 HTML은 열지 마세요.

발행 전 Windows x64에서 직접 그리기와 준비한 글로 초안 만들기를 각각 6회 시험했습니다. 중앙값은 619ms와 283ms였습니다. 문장 작성 시간은 제외했으며 같은 판의 두 방법을 비교했습니다.

[수업 안내](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/docs/CLASSROOM.md) · [검증과 한계](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/docs/VERIFICATION.md) · [설치와 복원](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/docs/RELEASE-0.8.md) · [화면 원본](https://github.com/hacknyang-back/Workflow-Center/blob/v0.8.0/docs/images/structure-08.png)

**이전 판의 측정**

같은 컴퓨터에서 흐름 500개를 다시 열 때 v0.2.0은 2,172ms, v0.7.0은 140ms가 걸렸습니다. 한 번씩 잰 값이며 열고 고치기를 300번 한 뒤의 메모리는 오히려 늘었습니다. 검색 글자 하나 655→86ms. 목록 JS 힙 9→2.9MB, 반복 편집 후 3.4→4.2MB. 브라우저 전체 메모리는 제외했다. 개별 변경의 기여분은 확인 불가.

[측정 범위](https://github.com/hacknyang-back/Workflow-Center/blob/v0.7.2/docs/VERIFICATION.md)
