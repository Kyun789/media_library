# 실행 결과 요약 (results.md)

## 1. PEP 8 검사 — pycodestyle (경고 0건)

![pycodestyle 실행 결과](images/pycodestyle.png)

출력이 한 줄도 없고 종료 코드가 0 → **경고 0건**(루브릭 3번 우수 조건).

## 2. 단위 테스트 — pytest (doctest 포함, 28 passed)

![pytest 실행 결과](images/pytest.png)

- 단위 테스트 25개 + doctest 3개(`render_stars`, `set_rating`, `Book.summary`)
- 정상 케이스/엣지 케이스(빈 컬렉션, 잘못된 타입·범위, 소수 둘째 자리, 없는 ID,
  경계값) 모두 통과, failed 0.

## 3. 패키지 설치 — pip install . (성공)

![pip install 실행 결과](images/pip_install.png)

새 환경에서 `pip install .` 한 번으로 설치되고, `import media_library`로 4개 클래스가
정상 노출된다(루브릭 1번 우수 조건).
