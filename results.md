# 실행 결과 요약 (results.md)

제출 요구(PDF §6.1)에 따라 pycodestyle / pytest / `pip install .` 출력을 캡처한다.
아래는 프로젝트 루트에서 실행한 실제 출력이다.

> 재현: 명령을 다시 돌려 출력이 바뀌면 이 파일도 갱신할 것.

## 1. PEP 8 검사 — pycodestyle (경고 0건)

```text
$ pycodestyle media_library/ tests/
$ echo $?
0
```

출력이 한 줄도 없고 종료 코드가 0 → **경고 0건**(루브릭 3번 우수 조건).

## 2. 단위 테스트 — pytest (doctest 포함, 28 passed)

```text
$ pytest --doctest-modules media_library/ tests/
media_library\core.py .                                                  [  3%]
media_library\models.py .                                                [  7%]
media_library\utils.py .                                                 [ 10%]
tests\test_core.py ...................                                   [ 78%]
tests\test_utils.py ......                                               [100%]

============================= 28 passed in 0.10s ==============================
```

- 단위 테스트 25개 + doctest 3개(`render_stars`, `set_rating`, `Book.summary`)
- 정상 케이스/엣지 케이스(빈 컬렉션, 잘못된 타입·범위, 소수 둘째 자리, 없는 ID,
  경계값) 모두 통과, failed 0.

## 3. 패키지 설치 — pip install . (성공)

```text
$ pip install .
Processing c:\project\book_movie
Building wheels for collected packages: media_library
  Building wheel for media_library (pyproject.toml): finished with status 'done'
Successfully built media_library
Successfully installed media_library-0.1.0

$ python -c "import media_library; print(media_library.__all__)"
['Media', 'Book', 'Movie', 'Library']
```

새 환경에서 `pip install .` 한 번으로 설치되고, `import media_library`로 4개 클래스가
정상 노출된다(루브릭 1번 우수 조건).
