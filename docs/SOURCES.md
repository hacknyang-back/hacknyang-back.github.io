# 그림과 글이 온 곳

## 사무실 그림과 움직임

[Multi-Agent-Orchestrator-MAO](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO) v0.3.0의 `hacknyang/web/office/`에서 가져왔습니다. 커밋은 `e34559a6a5dc8d5e687c1439ff1df33942bd7acf`(2026-12-24)입니다.

- 그대로 가져온 것: `walk.webp`
- 고쳐 쓴 것: `walk.js`(밤하늘과 달을 빼고, 책장에 다녀오는 길을 더함), `paint.js`(움직이는 방법은 같게 두고 이 사이트의 이야기와 넓은 사무실에 맞춤), `parts.js`와 `walk-parts.js`(자리표를 새 그림에 맞게 옮김)
- 새로 쓴 것: `cast.js`, `story.js`, `stage.js`
- 그림을 준비한 과정은 MAO 저장소의 `docs/OFFICE_ART.md`에 있습니다.

v1.1.0의 넓은 사무실(`base-2400.webp`, `base-3952.webp`)은 위의 사무실을 넓히고 냥이 아홉을 새로 앉힌 HackNyang의 그림입니다. 이 저장소에서는 완성된 그림을 받아 줄이고 조각으로 나누기만 했고, 고양이를 새로 그리지 않았습니다. 나눈 방법은 [tools/office.py](../tools/office.py)에 모두 적혀 있습니다. 나누기 전의 큰 원본은 저장소에 넣지 않았습니다.

v1.5.0의 손님, 문 앞에 나온 프리즘, 걷고 뛰는 낮잠 고양이, 연못 옆의 액세스도 HackNyang의 그림입니다. 이 저장소에서는 받은 그림을 [tools/steps.py](../tools/steps.py)로 오려 `visit.webp` 한 장에 모았습니다. 고양이가 떠난 뒤의 빈 캣타워는 새로 그리지 않고 둘레의 색과 선으로 메웠습니다. 새로 쓴 코드는 `actors.js`, `visit.js`, `nap.js`입니다.

v1.5.1의 걷는 액세스도 HackNyang의 그림입니다. 걷는 모습 한 장을 받아 [tools/stride.py](../tools/stride.py)로 다리, 팔, 꼬리를 조금씩 돌려 네 모습을 만들었고, 얼굴의 진한 무늬만 부드럽게 했습니다. 새로 쓴 코드는 `pond.js`입니다.

v1.8.0의 새 냥이 다섯과 걷고 앉는 아레나, 작은 방의 가구도 HackNyang의 그림입니다. 받은 그림에서 바탕을 지우고 줄여 앉혔고, 고양이를 새로 그리지 않았습니다. 작은 방의 벽과 바닥은 [tools/room.py](../tools/room.py)가 옛 그림에서 잰 색과 기울기로 그립니다. 새로 쓴 코드는 `arena.js`입니다.

## 냥이 얼굴

카드의 둥근 얼굴과 제품 페이지의 '자리' 그림은 모두 새 사무실 그림에서 잘랐습니다. 플로우, 프리즘, 액세스, 트레이스는 사무실에서 옆이나 뒤를 보고 일하므로, 둥근 얼굴만 이 넷이 정면을 보던 앞 그림에서 잘랐습니다. v1.0.0에서 쓰던 제품별 카드 그림은 더 쓰지 않습니다.

## 제품 글과 화면 그림

일본어, 러시아어, 스페인어, 인도네시아어판(v1.6.0)도 이 사이트의 한국어 글을 옮긴 것입니다. 새로 더한 내용은 없습니다. 원어민이 확인하지 않았습니다. 보안 낱말을 어떻게 골랐는지는 [WORDS.md](WORDS.md)에 있습니다.

영어판(v1.4.0)의 글은 이 사이트의 한국어 글을 옮긴 것입니다. 새로 더한 내용은 제품 화면의 언어뿐이고, 저장소의 문서와 코드에서 확인했습니다. 냥이의 영어 이름은 저장소와 그림 파일에서 쓰던 이름입니다.

공개 저장소의 README, 로드맵, 기록과 화면 그림만 썼습니다. 화면 그림은 크기를 줄이거나 필요한 곳만 잘랐습니다. v1.7.0을 만들며 다시 읽은 커밋은 다음과 같습니다. HSF와 Dev Kit만 v1.1.0 때 읽은 것입니다. DRC, FAC, FRC, KAC, MFC, PVC, SOC는 2026년 12월 28일에, ITOC, MAO, TAC는 12월 29일에, KSC와 SAC는 12월 30일에 새 버전에 맞춰 다시 읽었습니다. SOC의 로드맵은 2027년 1월 2일에 v1.5.0의 글로 다시 옮겼습니다. 아래의 Arena, HackNyang-Boost, HackNyang-Converter, HackNyang-Dot-Cat, HackNyang-Finder는 v1.8.0을 만들며 2027년 1월 2일에 읽었습니다. HackNyang-Boost, LAC, KAC, DAC, ITOC는 1월 3일에 새 버전에 맞춰 다시 읽었습니다.

| 저장소 | 커밋 |
| --- | --- |
| [Arena](https://github.com/hacknyang-back/Arena) | `a65510e` (2027-01-02) |
| [HackNyang-Boost](https://github.com/hacknyang-back/HackNyang-Boost) | `49653dd` (2027-01-03, v0.4.0) |
| [HackNyang-Converter](https://github.com/hacknyang-back/HackNyang-Converter) | `bfc9002` (2027-01-02, 개발 중인 가지) |
| [HackNyang-Dot-Cat](https://github.com/hacknyang-back/HackNyang-Dot-Cat) | `5d63467` (2027-01-02, v0.4.2) |
| [HackNyang-Finder](https://github.com/hacknyang-back/HackNyang-Finder) | `cda329f` (2027-01-02, v0.5.0-preview.1) |
| [Data-Recovery-and-Digital-Forensics-Center-DFC](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC) | `1a11e21` (2026-12-27) |
| [Database-Orchestration-Center-DBOC](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC) | `a613c3c` (2026-12-27) |
| [Disaster-Recovery-Center-DRC](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC) | `4e06a53` (2026-12-28) |
| [Docker-Administration-Center-DAC](https://github.com/hacknyang-back/Docker-Administration-Center-DAC) | `0bfca2a` (2027-01-02, v0.6.1) |
| [File-Recovery-Center-FRC](https://github.com/hacknyang-back/File-Recovery-Center-FRC) | `b569ef9` (2026-12-27) |
| [Firewall-Administration-Center-FAC](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC) | `46504a3` (2026-12-27) |
| [HackNyang-Dev-Kit](https://github.com/hacknyang-back/HackNyang-Dev-Kit) | `67156c0` (2026-12-25) |
| [IT-Operations-Center-ITOC](https://github.com/hacknyang-back/IT-Operations-Center-ITOC) | `892617a` (2027-01-03, v1.4.0) |
| [Kali-Security-Center-KSC](https://github.com/hacknyang-back/Kali-Security-Center-KSC) | `bf6ce35` (2026-12-29) |
| [Kubernetes-Administration-Center-KAC](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC) | `af94dd6` (2027-01-03, v0.9.0) |
| [Linux-Administration-Center-LAC](https://github.com/hacknyang-back/Linux-Administration-Center-LAC) | `c0d3400` (2027-01-03, v1.4.1) |
| [Mobile-Forensics-Center](https://github.com/hacknyang-back/Mobile-Forensics-Center) | `73f1c13` (2026-12-27) |
| [Multi-Agent-Orchestrator-MAO](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO) | `2c4862e` (2026-12-28) |
| [Password-Vault-Center-PVC](https://github.com/hacknyang-back/Password-Vault-Center-PVC) | `a4283a4` (2026-12-27) |
| [SCC](https://github.com/hacknyang-back/SCC) | `c2a91b8` (2026-12-27) |
| [Security-Assessment-Center-SAC](https://github.com/hacknyang-back/Security-Assessment-Center-SAC) | `129c93c` (2026-12-30) |
| [Security-Operations-Center-SOC](https://github.com/hacknyang-back/Security-Operations-Center-SOC) | `8f5713f` (2026-12-27) |
| [Shared-Foundation-HSF](https://github.com/hacknyang-back/Shared-Foundation-HSF) | `750bc0d` (2026-12-24) |
| [Terminal-Access-Center-TAC](https://github.com/hacknyang-back/Terminal-Access-Center-TAC) | `cc36446` (2026-12-28) |
| [Workflow-Center](https://github.com/hacknyang-back/Workflow-Center) | `8068b89` (2026-12-26) |

### 자세한 소개 (v1.7.0)

- **글**: 기능, 패치, 검증, 보안 점검, 잰 값은 위 저장소의 README, 변경 이력, 검증 기록, 보안 기록에서 골라 쉬운 말로 줄였습니다. 칸마다 원문으로 가는 링크가 있습니다. 숫자는 그 기록에 있는 것만 썼고, 1초보다 짧은 값은 읽기 쉽게 반올림했습니다.
- **로드맵**: `data/roadmap/`의 글은 저장소의 로드맵을 옮긴 것입니다. 줄이거나 뺀 것이 있으면 그 페이지에 적었습니다. SAC는 개발 명령 안내와 아직 고치지 않은 점을 말하는 한 문장을, MAO는 다른 컴퓨터에서 이어받는 방법을, DRC는 버전의 순서를 그린 그림을 뺐습니다. SOC는 아직 고치지 않은 약점을 말하는 두 곳을 빼고, 제목과 표의 모양을 다듬었습니다. TAC, SAC, MAO의 로드맵에서는 이 사이트의 글꼴에 없는 글자가 든 낱말 일곱 군데를, KSC의 로드맵에서는 한 군데를, SOC의 로드맵에서는 두 군데를 같은 뜻의 말로 바꿨습니다.
- **화면 76장**: 대부분은 저장소의 화면 사진을 줄이거나 자른 것입니다. 저장소의 사진이 옛 그림이거나 알아보기 어려운 것은 프로그램을 직접 돌려 새로 찍었습니다. DFC 4장(v0.6.0), TAC 4장(v1.4.2, 리눅스에서 띄움), SAC의 지식센터 2장(v0.6.0), DRC의 되살리기와 되살려 보기 2장입니다. PVC 4장(v0.2.0)은 저장소가 앱 코드를 PC에서 그려 둔 그림이고, 실제 폰에서 찍은 사진이 아닙니다. ITOC의 AI 보안 3장은 저장소가 발행 하루 전(2026-12-28)에 찍은 사진에서 필요한 곳만 잘랐습니다. TAC의 화이트 테마 화면(v1.7.0)과 MAO의 함께 일하는 사무실(v0.5.0)은 저장소의 사진입니다. 새로 찍은 화면의 서버, 파일, 사람은 모두 연습용입니다.
- **새 냥이 다섯의 화면 16장(v1.8.0)**: 모두 다섯 저장소에 있던 사진을 줄인 것입니다. 시험용 자료로 찍은 사진이고, 프로그램에는 아직 옛 이름(도트냥, 검색냥, 변환냥, 부스트냥)이 나옵니다. 아레나와 체인저는 개발 중인 화면입니다.
- **2027년 1월 3일에 바꾼 화면 4장**: 부스트의 화면 3장(v0.4.0)과 큐브의 배움터(v0.9.0)입니다. 저장소에 있는 사진의 크기만 줄였습니다. 부스트의 결과 화면은 시험용 앱을 닫은 것입니다.
- **같은 날 바꾼 독의 화면 4장**: 짧은 소개의 Easy Center, 대시보드, Learning Center를 v0.3.0에서 v0.4.0의 사진으로 바꾸고, 실시간 수업 비교(v0.6.0)를 더했습니다. 저장소에 있는 사진의 크기와 형식만 바꿨습니다.
- **로드맵에서 바꾼 낱말(2027년 1월 3일)**: 글꼴에 없는 글자가 있어, LAC의 "튀는 편집기"를 "맨 위로 가는 편집기"로, KAC의 "알아챈다"를 "알아본다"로, DAC의 "창이 있는 데스크톱"을 "창이 있는 우분투"로 적었습니다. ITOC의 로드맵에서는 개발 지침 참조와, 아직 고치지 않은 점을 말하는 두 항목을 뺐습니다.
- **화면 속의 주소와 이름**: 실습 화면에는 연습용 사설 주소와 `student` 같은 연습용 계정이 보입니다. 방화벽의 화면에서 주소를 가리면 무엇을 하는 화면인지 알 수 없어서 그대로 두었습니다. 진짜 장비의 주소와 진짜 계정은 없습니다.
- **네오(HKC)**: 공개 저장소가 없습니다. 하는 일과 기능은 이미 이 사이트에 공개한 소개 안에서만 적었고, 화면과 로드맵은 넣지 않았습니다. "냥이들이 남긴 말"의 여섯 줄과 줄의 수는 다른 제품의 공개 저장소에 있는 `memory/LOG.md`에서 가져왔습니다.

## 지식 위키

첫 화면의 위키 15쪽은 위 저장소의 공개 문서에 있는 내용을 골라 쉬운 말로 새로 썼습니다. 쪽마다 원문 링크가 있습니다. HKC의 내용은 들어 있지 않습니다.

## 글꼴

| 글꼴 | 어디에 | 받은 곳 |
| --- | --- | --- |
| Jua | 한국어, 영어, 인도네시아어의 제목과 상표 | Google Fonts(v18, 글꼴 안의 버전 1.001) |
| Pretendard | 본문(일본어의 가나와 한자는 빼고) | [Shared-Foundation-HSF](https://github.com/hacknyang-back/Shared-Foundation-HSF)에 있는 파일 |
| M PLUS Rounded 1c ExtraBold | 일본어, 러시아어, 스페인어의 제목 | Google Fonts 저장소(google/fonts)의 커밋 `bc0a790`, git이 붙인 파일 번호는 `c258033b`, SHA-256은 `990f0447`로 시작 |

셋 다 SIL Open Font License 1.1입니다. 받은 뒤 파일 안에 적힌 라이선스와 "끼워 넣기 제한 없음" 표시도 확인했습니다. 원본은 저장소에 넣지 않고, 이 사이트에 쓰는 글자만 남긴 파일을 넣었습니다. 일본어 본문은 글꼴을 내려받지 않고 보는 사람의 컴퓨터에 있는 글꼴로 보여 줍니다.
