# HackNyang 홈페이지

서버와 보안을 맡은 고양이 열아홉 마리를 소개하는 사이트입니다. 고양이 한 마리가 프로그램 하나를 맡습니다.

**사이트 열기: https://hacknyang-back.github.io**

[English](https://hacknyang-back.github.io/en/) · [日本語](https://hacknyang-back.github.io/ja/) · [Русский](https://hacknyang-back.github.io/ru/) · [Español](https://hacknyang-back.github.io/es/) · [Bahasa Indonesia](https://hacknyang-back.github.io/id/)

![고양이 사무실이 보이는 첫 화면](docs/img/home.webp)

![일본어, 러시아어, 스페인어, 인도네시아어로 본 휴대폰 첫 화면](docs/img/languages.webp)

## 무엇을 볼 수 있나

- **첫 화면**: 고양이들이 일하는 사무실이 움직입니다. 냥이에 마우스를 올리면 한 줄 소개가 나오고, 누르면 그 냥이의 페이지가 열립니다.
- **이어지는 장면**: 페이지를 열면 액세스가 연못가를 걷고, 손님이 길을 따라 걸어와 문을 두드립니다. 프리즘이 무지갯빛으로 살펴보고 문을 열어 줍니다. 손님이 일을 맡기고 돌아가면 낮잠 자던 고양이가 일어나 담을 넘어 산책을 다녀옵니다.
- **아르콘과 네오**: 아르콘을 누르면 지금 누가 무슨 일을 하는지 보이는 지휘판이, 네오를 누르면 서로 이어진 지식 위키가 열립니다. 둘 다 예시이고, 실제 작업 기록이 아닙니다.
- **찾기**: "복구", "휴대폰 보안"처럼 하고 싶은 일로 찾습니다. 다 치지 않아도(돜), 첫소리만 쳐도(ㄷㅋ) 찾습니다. 다른 언어에서도 됩니다.
- **냥이 카드**: 둥근 얼굴 아래에 이름, 제품, 하는 일, 특징이 늘 같은 순서로 나옵니다. 제품을 만드는 순서와 발행 문도 그림 두 장으로 보여 줍니다.
- **제품 페이지 19장**: 카드와 같은 냥이가 맞아 줍니다. 하는 일, 알아 둘 점, 화면, 로드맵, 필요한 환경, 받는 방법, 만든 기록으로 가는 링크가 있습니다.
- **여섯 언어**: 오른쪽 위의 "한국어 / English / 다른 언어"를 누르면 보던 페이지의 다른 언어판으로 갑니다. "다른 언어"에는 일본어, 러시아어, 스페인어, 인도네시아어가 있습니다. 한국어가 아닌 글은 원어민이 확인하지 않은 번역입니다.

## 처음 읽는다면

| 궁금한 것 | 읽을 글 |
| --- | --- |
| 무엇이 끝났고 다음에 무엇을 하나 | [ROADMAP.md](ROADMAP.md) |
| 왜 이렇게 만들었고 어디서 막혔나 | [docs/HISTORY.md](docs/HISTORY.md) |
| 무엇을 시험했고 무엇을 못 했나 | [docs/VERIFICATION.md](docs/VERIFICATION.md) |
| 그림과 글은 어디서 왔나 | [docs/SOURCES.md](docs/SOURCES.md) |
| 보안 낱말을 여섯 언어로 어떻게 옮기나 | [docs/WORDS.md](docs/WORDS.md) |

## 어떻게 만들어지나

서버도, 큰 도구도 쓰지 않습니다. 파이썬 파일 하나가 글과 그림을 모아 HTML을 만들고, GitHub가 그 파일을 그대로 보여 줍니다.

```
content/   냥이 소개, 위키, 사무실 이야기와 다섯 언어의 번역 (글은 여기만 고칩니다)
data/      제품의 버전과 날짜 (사람이 고치지 않습니다)
src/       그림, 글꼴, CSS, 자바스크립트
tools/     release 읽기, 만들기, 검사하기
```

내 컴퓨터에서 보려면 파이썬 3.12 이상만 있으면 됩니다.

```bash
python tools/build.py
python tools/check.py
python -m http.server 8765 --directory _site
```

그다음 브라우저에서 `http://localhost:8765`를 엽니다.

### 버전과 날짜가 저절로 바뀌는 방법

[pages.yml](.github/workflows/pages.yml)이 하루에 한 번 돕니다. 공개 저장소의 릴리스를 읽어 `releases.json`을 새로 만들고, 사이트를 다시 만들어 올립니다. 읽지 못하면 앞의 값을 그대로 쓰고, 화면에는 언제 확인한 값인지 적습니다. 방문자의 브라우저가 GitHub에 묻지는 않습니다.

저장소에 60일 동안 아무 일도 없으면 GitHub가 이 예약을 멈춥니다. 그때는 저장소의 Actions 화면에서 다시 켭니다.

### 글을 고치면 다른 언어는 어떻게 되나

`content/`의 [en.json](content/en.json), [ja.json](content/ja.json), [ru.json](content/ru.json), [es.json](content/es.json), [id.json](content/id.json)에 한국어 글과 그 언어의 글이 짝지어 있습니다. 한국어를 고치면 짝이 없어지므로, `build.py`가 멈추고 어느 언어의 어느 글이 없는지 알려 줍니다. 그래서 한국어만 새것이고 다른 언어는 옛것인 채로 올라가는 일이 없습니다. 움직이는 사무실의 말은 [src/js/words/](src/js/words)에 언어마다 한 파일씩 있습니다.

언어를 하나 더하려면 `content/`와 `src/js/words/`에 파일을 하나씩 만들고, `tools/build.py`의 `TONGUES`에 한 줄을 더합니다. 새 글자가 필요하면 `tools/glyphs.py`에 어느 글꼴에 넣을지 적고 `tools/fonts.py`를 돌립니다.

### 사무실 그림을 바꾸는 방법

[tools/office.py](tools/office.py)가 큰 사무실 그림 한 장에서 바탕, 움직이는 조각, 카드의 둥근 얼굴, 제품 페이지의 자리 그림을 모두 만듭니다. 네 곳의 냥이가 늘 같은 까닭은 한 그림에서 나오기 때문입니다. 다만 일하느라 옆이나 뒤를 보는 플로우, 프리즘, 액세스, 트레이스는 둥근 얼굴만 정면을 보던 앞 그림에서 잘랐습니다. 필요한 재료는 그 파일의 맨 위에 적혀 있습니다. 걷고 뛰는 모습은 [tools/steps.py](tools/steps.py)가 네 마리가 그려진 그림 한 장에서 한 마리씩 오려 냅니다. 걷는 액세스만은 그림이 한 장뿐이라, [tools/stride.py](tools/stride.py)가 다리와 팔과 꼬리를 조금씩 돌려 네 모습으로 만듭니다.

## 지키는 것

- 확인하지 못한 것은 못 했다고 쓰고, 준비 중인 제품은 준비 중이라고 씁니다.
- 쿠키, 방문자 세기, 광고, 바깥 글꼴과 스크립트를 쓰지 않습니다. 브라우저에도 이 사이트의 파일만 읽도록 알려 둡니다(CSP).
- 올릴 때마다 메일 주소, 내부 IP, 폴더 이름, 공개 목록에 없는 저장소 이름이 섞였는지 검사하고, 하나라도 나오면 올리지 않습니다.

## 라이선스

이 사이트의 코드와 그림의 라이선스는 아직 정하지 않았습니다. 글꼴 세 가지는 SIL Open Font License 1.1이고, 상업용으로도 쓸 수 있습니다. 자세한 것은 [NOTICE.md](NOTICE.md)에 있습니다.

Product Design: HackNyang
