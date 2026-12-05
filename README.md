grok-subtitle-corrector
=======================

Grok API를 사용해 한국어 SRT 자막을 교정하는 간단한 도구입니다.

오타, 어색한 표현, 띄어쓰기 등을 Grok이 자연스럽게 수정해 줍니다.

## 기능

- SRT 파일 파싱 및 타임코드 유지
- Grok (xAI) API를 통한 한국어 자막 교정
- 교정된 SRT 파일 출력
- CLI로 간편하게 사용

## 설치

```bash
git clone https://github.com/YOUR_USERNAME/grok-subtitle-corrector.git
cd grok-subtitle-corrector
pip install -r requirements.txt
```

## 사용법

1. xAI API 키 발급: [https://console.x.ai](https://console.x.ai)
2. 환경 변수 설정 또는 실행 시 입력

```bash
export XAI_API_KEY="your-api-key-here"
python corrector.py sample.srt -o corrected.srt
```

또는

```bash
python corrector.py sample.srt --api-key your-api-key-here -o corrected.srt
```

### 옵션

- `-o, --output`: 출력 파일 경로 (기본: `corrected.srt`)
- `--api-key`: xAI API 키 (환경변수 `XAI_API_KEY` 우선)
- `--model`: 사용할 모델 (기본: `grok-3`)

## 예제

샘플 파일 `sample.srt`가 포함되어 있습니다.

교정 전:
```
안녕하세요 여러분 오늘은 그록에 대해서 알아보겠습니다
```

교정 후 (예시):
```
안녕하세요, 여러분. 오늘은 Grok에 대해서 알아보겠습니다.
```

## 라이선스

MIT License

## 기여

이슈와 PR 환영합니다. Grok for Builders 프로그램 신청용 샘플 프로젝트입니다.
