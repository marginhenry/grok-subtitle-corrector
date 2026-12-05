#!/usr/bin/env python3
"""
Grok Korean Subtitle Corrector
SRT 자막 파일을 Grok API로 교정합니다.
"""

import argparse
import os
import sys
from typing import List

try:
    import pysrt
    from openai import OpenAI
except ImportError:
    print("필수 패키지가 설치되지 않았습니다. pip install -r requirements.txt 를 실행하세요.")
    sys.exit(1)


def get_client(api_key: str) -> OpenAI:
    return OpenAI(
        api_key=api_key,
        base_url="https://api.x.ai/v1",
    )


def correct_text(client: OpenAI, text: str, model: str) -> str:
    """Grok에게 한국어 자막 한 줄을 교정하도록 요청합니다."""
    prompt = f"""다음 한국어 자막 문장을 자연스럽고 정확하게 교정해 주세요.
- 오타, 띄어쓰기, 문법 오류를 수정하세요.
- 구어체 자막에 맞게 자연스러운 표현으로 다듬으세요.
- 의미는 바꾸지 마세요.
- 교정된 문장만 출력하세요. 설명이나 따옴표는 넣지 마세요.

원문: {text}"""

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=200,
        )
        corrected = response.choices[0].message.content.strip()
        # 가끔 따옴표가 붙는 경우 제거
        if corrected.startswith('"') and corrected.endswith('"'):
            corrected = corrected[1:-1]
        if corrected.startswith("'") and corrected.endswith("'"):
            corrected = corrected[1:-1]
        return corrected
    except Exception as e:
        print(f"API 오류: {e}", file=sys.stderr)
        return text  # 실패 시 원문 유지


def correct_srt(input_path: str, output_path: str, api_key: str, model: str) -> None:
    if not os.path.exists(input_path):
        print(f"파일을 찾을 수 없습니다: {input_path}")
        sys.exit(1)

    subs = pysrt.open(input_path, encoding="utf-8")
    client = get_client(api_key)

    print(f"총 {len(subs)}개의 자막을 교정합니다...")

    for i, sub in enumerate(subs, 1):
        original = sub.text.strip()
        if not original:
            continue
        print(f"[{i}/{len(subs)}] 교정 중: {original[:40]}...")
        corrected = correct_text(client, original, model)
        sub.text = corrected
        print(f"  → {corrected[:40]}...")

    subs.save(output_path, encoding="utf-8")
    print(f"\n완료! 교정된 파일: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Grok으로 한국어 SRT 자막 교정")
    parser.add_argument("input", help="입력 SRT 파일 경로")
    parser.add_argument("-o", "--output", default="corrected.srt", help="출력 SRT 파일 경로")
    parser.add_argument("--api-key", help="xAI API 키 (또는 환경변수 XAI_API_KEY)")
    parser.add_argument("--model", default="grok-3", help="사용할 Grok 모델 (기본: grok-3)")

    args = parser.parse_args()

    api_key = args.api_key or os.getenv("XAI_API_KEY")
    if not api_key:
        print("오류: API 키가 필요합니다.")
        print("  --api-key 옵션을 사용하거나 환경변수 XAI_API_KEY를 설정하세요.")
        print("  API 키 발급: https://console.x.ai")
        sys.exit(1)

    correct_srt(args.input, args.output, api_key, args.model)


if __name__ == "__main__":
    main()
