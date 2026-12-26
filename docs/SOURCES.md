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

## 냥이 얼굴

카드의 둥근 얼굴과 제품 페이지의 '자리' 그림은 모두 새 사무실 그림에서 잘랐습니다. 플로우, 프리즘, 액세스, 트레이스는 사무실에서 옆이나 뒤를 보고 일하므로, 둥근 얼굴만 이 넷이 정면을 보던 앞 그림에서 잘랐습니다. v1.0.0에서 쓰던 제품별 카드 그림은 더 쓰지 않습니다.

## 제품 글과 화면 그림

일본어, 러시아어, 스페인어, 인도네시아어판(v1.6.0)도 이 사이트의 한국어 글을 옮긴 것입니다. 새로 더한 내용은 없습니다. 원어민이 확인하지 않았습니다. 보안 낱말을 어떻게 골랐는지는 [WORDS.md](WORDS.md)에 있습니다.

영어판(v1.4.0)의 글은 이 사이트의 한국어 글을 옮긴 것입니다. 새로 더한 내용은 제품 화면의 언어뿐이고, 저장소의 문서와 코드에서 확인했습니다. 냥이의 영어 이름은 저장소와 그림 파일에서 쓰던 이름입니다.

공개 저장소의 README, 로드맵, 기록과 화면 그림만 썼습니다. 화면 그림은 크기를 줄이거나 필요한 곳만 잘랐습니다. v1.1.0을 만들며 다시 읽은 커밋은 다음과 같습니다.

| 저장소 | 커밋 |
| --- | --- |
| [Data-Recovery-and-Digital-Forensics-Center-DFC](https://github.com/hacknyang-back/Data-Recovery-and-Digital-Forensics-Center-DFC) | `a005f5c` (2026-12-25) |
| [Database-Orchestration-Center-DBOC](https://github.com/hacknyang-back/Database-Orchestration-Center-DBOC) | `83910fb` (2026-12-25) |
| [Disaster-Recovery-Center-DRC](https://github.com/hacknyang-back/Disaster-Recovery-Center-DRC) | `ddaec22` (2026-12-25) |
| [Docker-Administration-Center-DAC](https://github.com/hacknyang-back/Docker-Administration-Center-DAC) | `dc9201b` (2026-12-23) |
| [File-Recovery-Center-FRC](https://github.com/hacknyang-back/File-Recovery-Center-FRC) | `a7061dd` (2026-12-25) |
| [Firewall-Administration-Center-FAC](https://github.com/hacknyang-back/Firewall-Administration-Center-FAC) | `5be2f43` (2026-12-25) |
| [HackNyang-Dev-Kit](https://github.com/hacknyang-back/HackNyang-Dev-Kit) | `67156c0` (2026-12-25) |
| [IT-Operations-Center-ITOC](https://github.com/hacknyang-back/IT-Operations-Center-ITOC) | `86ce6a9` (2026-12-25) |
| [Kali-Security-Center-KSC](https://github.com/hacknyang-back/Kali-Security-Center-KSC) | `64b5847` (2026-12-25) |
| [Kubernetes-Administration-Center-KAC](https://github.com/hacknyang-back/Kubernetes-Administration-Center-KAC) | `1bfa9db` (2026-12-24) |
| [Linux-Administration-Center-LAC](https://github.com/hacknyang-back/Linux-Administration-Center-LAC) | `13cb05f` (2026-12-25) |
| [Mobile-Forensics-Center](https://github.com/hacknyang-back/Mobile-Forensics-Center) | `a103d35` (2026-12-25) |
| [Multi-Agent-Orchestrator-MAO](https://github.com/hacknyang-back/Multi-Agent-Orchestrator-MAO) | `f99c32e` (2026-12-25) |
| [Password-Vault-Center-PVC](https://github.com/hacknyang-back/Password-Vault-Center-PVC) | `99ea7e5` (2026-12-25) |
| [SCC](https://github.com/hacknyang-back/SCC) | `cc080a0` (2026-12-25) |
| [Security-Assessment-Center-SAC](https://github.com/hacknyang-back/Security-Assessment-Center-SAC) | `aadda21` (2026-12-26) |
| [Security-Operations-Center-SOC](https://github.com/hacknyang-back/Security-Operations-Center-SOC) | `45feb77` (2026-12-25) |
| [Shared-Foundation-HSF](https://github.com/hacknyang-back/Shared-Foundation-HSF) | `750bc0d` (2026-12-24) |
| [Terminal-Access-Center-TAC](https://github.com/hacknyang-back/Terminal-Access-Center-TAC) | `9f99f5b` (2026-12-25) |
| [Workflow-Center](https://github.com/hacknyang-back/Workflow-Center) | `ef68f46` (2026-12-25) |

HKC(네오)는 공개 저장소가 없어 카드의 소개만 적었습니다. DRC(노아)는 설계서와 로드맵만 있고 받을 수 있는 버전은 아직 없습니다.

## 지식 위키

첫 화면의 위키 15쪽은 위 저장소의 공개 문서에 있는 내용을 골라 쉬운 말로 새로 썼습니다. 쪽마다 원문 링크가 있습니다. HKC의 내용은 들어 있지 않습니다.

## 글꼴

| 글꼴 | 어디에 | 받은 곳 |
| --- | --- | --- |
| Jua | 한국어, 영어, 인도네시아어의 제목과 상표 | Google Fonts |
| Pretendard | 본문(일본어의 가나와 한자는 빼고) | [Shared-Foundation-HSF](https://github.com/hacknyang-back/Shared-Foundation-HSF)에 있는 파일 |
| M PLUS Rounded 1c ExtraBold | 일본어, 러시아어, 스페인어의 제목 | Google Fonts 저장소(google/fonts)의 커밋 `bc0a790`, 파일의 SHA-256은 `c258033b`로 시작 |

셋 다 SIL Open Font License 1.1입니다. 받은 뒤 파일 안에 적힌 라이선스와 "끼워 넣기 제한 없음" 표시도 확인했습니다. 원본은 저장소에 넣지 않고, 이 사이트에 쓰는 글자만 남긴 파일을 넣었습니다. 일본어 본문은 글꼴을 내려받지 않고 보는 사람의 컴퓨터에 있는 글꼴로 보여 줍니다.
