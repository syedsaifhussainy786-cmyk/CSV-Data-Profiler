# csv-data-profiler

CSV 파일의 행 수, 결측치, 숫자 열의 평균·최솟값·최댓값을 확인하는 도구.

## 주요 기능

- 결측치 및 고유값 개수 계산
- 모든 유효 값이 유한한 숫자일 때 숫자 통계 제공
- CSV 형식 오류 검출

샘플의 score 열은 결측치 1개, 평균 85.0으로 출력됩니다. 전체 데이터를 메모리에 읽으므로 소규모 CSV에 적합합니다.

## 실행 환경

Python 3.10 이상, 외부 패키지 설치 불필요. 터미널에서 프로젝트 폴더로 이동한 후 실행하세요.

```bash
python profiler.py sample.csv
```

## 테스트

```bash
python -m unittest discover -v
```

## 기여 및 라이선스

버그 제보와 기능 개선은 Issue 또는 Pull Request로 제안할 수 있습니다. MIT 라이선스의 예제 프로젝트입니다.
