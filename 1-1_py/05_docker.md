# 05_docker

Docker 및 가상화/컨테이너화 강의 자료 정리.  
PPT: 01가상화_컨테이너화_강의자료, 02Docker_컨테이너화, 01docker ~ 03docker  
datacamp: datacamp-06, datacamp-07

---

## Part 1 — 가상화와 컨테이너화 개념

### PPT

#### 컴퓨터 시스템의 구성 요소
- 하드웨어: CPU, 메모리/저장장치, 메인보드, 입출력 장치
- 소프트웨어: 운영체제(OS), 응용 프로그램, 시스템 소프트웨어, 라이브러리 및 의존성 패키지

#### 물리 머신(Physical Machine)의 한계
- 비용 부담: 하드웨어 구매·전력·공간·인건비 등 초기 및 운영 비용이 매우 높음
- 유지보수와 다운타임: 장애·점검 시 서비스 중단, 백업과 복구에 많은 시간 소요
- 유연성과 확장성 부족: 사용량이 늘어나도 기기를 새로 들이지 않으면 확장 어려움

#### 가상 머신(Virtual Machine, VM)의 등장
- 하나의 물리 컴퓨터 안에서 동작하는, 또 다른 "가상의" 컴퓨터 시스템
- 각 VM은 독립적으로 동작. 자체 운영체제(OS)와 자원을 가짐
- 물리 자원을 논리적으로 분할

#### 가상 머신을 사용하는 이유
- 자원 최적화 / 비용 효율: 한 대의 물리 서버에서 여러 VM 운영
- 지속 가능성: 장비·전력 사용량을 줄여 친환경적 운영
- 확장성과 유연성: 필요할 때 빠르게 VM 추가/제거 가능
- 격리와 보안: 각 VM은 독립 환경, 한 VM의 문제가 다른 VM에 영향 없음
- 플랫폼 독립성: Windows 위에 Linux VM 운영 등 OS 자유로운 선택
- 백업과 복원의 용이성: VM은 파일로 존재하므로 스냅샷·복제·이전이 간단

#### 가상화(Virtualization)란?
- 물리적 컴퓨팅 자원의 "가상" 버전을 만들어내는 과정
- 전체 가상화(Full Virtualization): 전체 컴퓨터 시스템(하드웨어+OS)을 가상화 → VM

#### 컴퓨팅 환경(Environment)이란?
- IT 응용 프로그램을 둘러싸고 있는 시스템 전체
- 운영체제(OS), 하드웨어, 라이브러리·설정, 기타 소프트웨어 포함

#### OS 수준 가상화 (OS-level Virtualization)
- 하드웨어와 OS 커널은 가상화하지 않고 (공유됨)
- 격리된 사용자 공간(Isolated User Spaces)만 가상화 (분리됨)
- 커널을 공유하므로 VM보다 훨씬 가볍고 빠름

#### 컨테이너(Container)란?
- OS 수준 가상화 = 컨테이너화(Containerization)
- 격리된 사용자 공간 = 컨테이너(Containers)
- 격리된 환경에서 다른 컨테이너와 분리되어 독립 실행
- 애플리케이션 + 모든 의존성(코드·라이브러리·설정) 포함
- 가벼움(Lightweight): OS 커널을 공유하므로 매우 작은 용량

#### 컨테이너화(Containerization)의 정의와 장점
- OS 수준에서 가상화를 수행하여, 애플리케이션과 그 의존성을 하나의 컨테이너로 패키징하는 것
- 애플리케이션 간 격리: 각 앱은 자기 컨테이너 안에서만 동작
- 이식성 & 재현성: 어디서든 동일하게 실행 — "내 PC에서는 됐는데" 문제 해결
- 빠른 시작(Fast startup): VM 대비 수십 배 빠른 부팅, 초 단위 배포 가능

#### 가상화 vs 컨테이너화
| | 가상화(Virtualization) | 컨테이너화(Containerization) |
|---|---|---|
| 정의 | 컴퓨팅 자원의 가상 버전 생성 | 앱과 의존성을 격리 환경에 패키징 |
| 종류 | 전체 가상화(Full Virtualization) | OS 수준 가상화(OS-level) |
| 결과물 | VM (가상 머신) | 컨테이너(Container) |
| OS | 각 VM이 자체 OS 가짐 | OS 커널은 호스트와 공유 |
| 특성 | 강한 격리, 무거운 환경 | 가벼운 격리, 빠른 실행 |

#### 도구와 활용 사례
- VirtualBox / VMware: 가상화 도구 (VM 만들고 관리)
- Docker: 컨테이너 관리 (이미지 빌드 & 실행)
- Kubernetes: 컨테이너 오케스트레이션 (대규모 컨테이너 자동 관리)
- 가상화 활용: 서버 통합(여러 서버를 한 대로), 레거시 애플리케이션 운영
- 컨테이너 활용: 마이크로서비스 아키텍처, 컨테이너 오케스트레이션

---

### datacamp (datacamp-06)

#### 가상화(Virtualization)
- 컴퓨팅 자원의 가상 버전을 생성하는 과정
- VM(Virtual Machine): 다른 컴퓨터 안에서 동작하는 시뮬레이션된 컴퓨터 시스템. 자체 OS와 앱 포함
- 한 호스트 머신에서 여러 VM 실행 가능. 각 VM은 독립적으로 동작
- 장점: 자원 활용 극대화, 업그레이드 용이, VM 간 격리(보안), 다양한 OS 지원
- 가상화의 수준: 전체 가상화(VM), 특정 컴포넌트 가상화(OS, 스토리지 등)

#### 컨테이너화(Containerization)
- OS 수준 가상화. OS 커널 가상화 없이 격리된 사용자 공간 생성
- 컨테이너: 앱과 모든 의존성(소스 코드, 라이브러리, 설정)을 담은 격리된 환경
- 한 호스트 OS 위에서 여러 앱을 각자의 컨테이너로 신뢰성 있게 실행
- 장점: 격리(isolation), 이식성·재현성(portability·reproducibility), 빠른 시작 시간

#### 가상화 vs 컨테이너화 비교
- VM: OS 커널까지 포함한 더 강한 격리. 다양한 OS 지원. 무거움
- 컨테이너: 호스트 OS 커널 공유. 더 가볍고 빠름. 이식성 높음
- VM이 유리한 경우: 강한 격리 필요, 다른 OS 필요, 레거시 앱
- 컨테이너가 유리한 경우: 빠른 배포, 마이크로서비스, 이식성

#### Docker 소개
- 컨테이너를 빌드, 배포, 실행하는 가장 인기 있는 오픈소스 플랫폼
- Kubernetes: 다수 컨테이너를 자동으로 관리·조율하는 오케스트레이션 도구

---

## Part 2 — Docker 핵심

### PPT (02Docker_컨테이너화)

#### Docker 소개
- #1 가장 인기 있는 컨테이너화 도구 (Stack Overflow 개발자 설문 2023)
- 오픈소스, 거대한 사용자 커뮤니티, 산업 표준 컨테이너 기술

#### Docker의 컨테이너 생명주기
1. 빌드(Building): Dockerfile을 사용해 새로운 이미지를 만듦
2. 배포(Distributing): 이미지를 레지스트리에 공유·다운로드
3. 실행(Running): 이미지를 컨테이너로 실행해 사용

#### Docker의 핵심 구성 요소
- Docker Desktop: 데스크톱용 GUI 애플리케이션
- Docker Engine: Client(CLI/GUI)와 Daemon(서버)으로 구성된 실행 엔진
- Docker Objects: 이미지(Image)와 컨테이너(Container) 등
- Docker Registry: 이미지를 저장·공유하는 저장소 (대표: Docker Hub)

#### Docker 아키텍처
- Client-Server 구조: 사용자의 명령이 Daemon에 전달되어 객체를 관리
- Client: GUI(Docker Desktop) 또는 CLI(터미널 명령어) — 사용자가 명령을 입력하는 곳
- Server: Docker Daemon — 실제로 컨테이너를 관리·실행
- Registry: Docker Hub, Private Registry — 이미지를 저장하고 공유

#### Dockerfile · 이미지 · 컨테이너
- Dockerfile: 설계도(텍스트 파일). 이미지를 만들기 위한 명령어들이 적힌 파일
- Docker Image: 패키지(읽기 전용). 애플리케이션과 환경을 묶은 템플릿
- Docker Container: 실행 중인 인스턴스. 이미지를 실제로 실행한 프로세스
- 비유: Dockerfile은 "레시피", Image는 "포장된 음식", Container는 "식탁에 올라온 요리"

#### Dockerfile 주요 명령어
- `FROM`: 기반 이미지 지정. `FROM python:3.10`
- `COPY`: 파일 복사. `COPY . .`
- `RUN`: 이미지 빌드 단계에서 실행할 셸 명령어. `RUN pip install -r requirements.txt`
- `ENTRYPOINT`: 컨테이너가 시작될 때 실행되는 명령어. `ENTRYPOINT ["python", "app.py"]`
- 명령어는 위에서 아래로 순차 실행. 보통 FROM이 가장 먼저

#### Docker CLI 명령어
- `docker build <context>`: Dockerfile을 읽어 새로운 이미지 생성
- `docker run <image_name>`: 이미지를 기반으로 컨테이너 생성·실행

#### 컨테이너 오케스트레이션 (Kubernetes)
- 많은 컨테이너를 자동으로 관리: 선언적 프로그래밍("무엇을" 원하는지 선언)
- 쉬운 확장, 자동화, 비용 절감, 성능 향상

#### Kubernetes 핵심 구성 요소
- Pod: 배포 가능한 가장 작은 단위. 하나 이상의 컨테이너를 묶음
- Node: Pod이 실행되는 실제(또는 가상) 머신
- Control Plane: 전체 노드를 관리하는 "두뇌". 어떤 Pod을 어디에 배치할지 결정
- Cluster: 여러 노드를 묶은 전체 그룹

#### Docker vs Kubernetes
| | Docker | Kubernetes |
|---|---|---|
| 역할 | 컨테이너 생성·실행 도구 | 컨테이너 오케스트레이션 도구 |
| 규모 | 1개~소수의 컨테이너 | 수십~수천 개의 컨테이너 |
| 단위 | Container | Pod / Node / Cluster |
| 주요 명령 | `docker build / run` | `kubectl apply / get` |
| 사용 사례 | 로컬 개발, 소규모 앱 | 대규모 서비스, 클라우드 배포 |

---

## Part 3 — Docker CLI 실습

### PPT (01docker)

#### Docker CLI와 핵심 개념
- Docker CLI: 우리가 입력한 명령을 Docker daemon에 전달하는 도구
- 이미지(Image): Ubuntu OS 전체 설치본 (읽기 전용 템플릿)
- 컨테이너(Container): 실제로 실행 중인 Ubuntu 환경
- 모든 명령은 `docker`로 시작

#### 컨테이너 실행: docker run
```bash
docker run hello-world
```
- 이미지에서 새로운 컨테이너를 만들어 실행하는 가장 기본 명령
- 내부 동작: 클라이언트 → daemon 요청 → 이미지로 컨테이너 생성 → 결과 스트리밍

#### 대화형 컨테이너: docker run -it
```bash
docker run -it ubuntu
# 컨테이너 안의 셸에 직접 접속
ls
exit  # 컨테이너에서 빠져나와 원래 호스트로
```

#### 백그라운드 실행: docker run -d
```bash
docker run -d postgres
# → 긴 컨테이너 ID 출력 (이후 명령에 사용)
```
- 데이터베이스, 웹 서버 등 오래 켜 두어야 하는 서비스에 사용

#### 컨테이너 목록 보기: docker ps
```bash
docker ps
# CONTAINER ID / IMAGE / COMMAND / CREATED / STATUS / PORTS / NAMES
```
- 현재 실행 중인 컨테이너 목록 확인

#### 이름 지정과 필터링
```bash
docker run --name db_pipeline_v1 postgres
docker stop db_pipeline_v1
docker ps -f "name=db_pipeline_v1"
```

#### 컨테이너 로그 확인: docker logs
```bash
docker logs 43aa37614330          # 기존 로그 보기
docker logs -f 43aa37614330       # 실시간 로그 (CTRL+C로 종료)
```

#### 컨테이너 중지와 삭제
```bash
docker stop 43aa37614330
docker container rm 43aa37614330
```
- 실행 중 → docker stop → 중지됨 → docker container rm → 삭제됨

#### Docker Hub: 이미지 저장소
- 전 세계에서 가장 큰 컨테이너 이미지 라이브러리. 100,000개 이상의 공식·커뮤니티 이미지
- 대표 이미지: ubuntu, postgres, nginx, node, redis, mongo, python, httpd, mariadb, alpine

#### 이미지 다운로드: docker pull
```bash
docker pull hello-world           # 최신 버전
docker pull ubuntu:22.04          # 특정 버전
docker pull ubuntu:jammy          # 코드명으로도 가능
```
- 버전(태그) 생략 시 자동으로 `latest`. 실무에서는 항상 명시 권장

#### 로컬 이미지 관리
```bash
docker images                     # 이미지 목록 보기
docker image rm hello-world       # 이미지 삭제
```
- 사용 중인 컨테이너가 있는 이미지는 삭제 불가. 먼저 컨테이너를 stop → rm 후 삭제

#### 한꺼번에 정리하기: prune
```bash
docker container prune            # 중지된 컨테이너 전부 삭제
docker image prune -a             # 사용 안 하는 이미지 전부 삭제
```

---

### datacamp (datacamp-07)

#### Docker CLI 기본
- `docker run <image>`: 이미지에서 컨테이너 생성 및 실행
- `docker run -it <image>`: 인터랙티브 셸 접속. `exit`으로 종료 (컨테이너도 중지됨)
- `docker run -d <image>`: 백그라운드(detached)로 실행. 데이터베이스 등 지속 실행 서비스에 사용
- `docker ps`: 실행 중인 컨테이너 목록. 컨테이너 ID, 이미지, 상태, 이름 등 확인
- `docker stop <id>`: 컨테이너 중지

#### 컨테이너 관리
- `docker run --name <name> <image>`: 이름 지정으로 관리 편의성 향상
- `docker ps -f "name=<name>"`: 이름으로 필터링
- `docker logs <id>`: 컨테이너 출력 확인 (디버깅 등)
- `docker logs -f <id>`: 실시간 로그 스트리밍. CTRL+C로 종료
- `docker container rm <id>`: 중지된 컨테이너를 완전히 삭제 (중지만으로는 공간 차지)

#### 이미지 관리
- `docker pull <image>`: Docker Hub에서 이미지 다운로드
- `docker pull <image>:<version>`: 특정 버전 다운로드
- `docker images`: 로컬에 있는 이미지 목록 확인 (이름, 태그, 크기, ID 등)
- `docker image rm <image>`: 이미지 삭제. 해당 이미지 기반 컨테이너 있으면 삭제 불가
- `docker container prune`: 중지된 컨테이너 일괄 삭제
- `docker image prune -a`: 사용하지 않는 이미지 일괄 삭제 (`-a` = all)
- 댕글링(dangling) 이미지: 이름이 없는 이미지. 같은 이름으로 새 이미지 빌드 시 발생

#### 이미지 배포
- 사설 Docker 레지스트리: 품질 보증 없음. URL이 포함된 이름
  - `docker pull dockerhub.myprivateregistry.com/image_name:v1`
- 이미지 태그 및 푸시
  ```bash
  docker tag classify_spam:v1 dockerhub.myprivateregistry.com/classify_spam:v1
  docker image push dockerhub.myprivateregistry.com/classify_spam:v1
  ```
- 레지스트리 로그인: `docker login dockerhub.myprivateregistry.com`
- 이미지를 파일로 저장/불러오기
  ```bash
  docker save -o image.tar classify_spam:v1   # 저장
  docker load -i image.tar                    # 불러오기
  ```

---

## Part 4 — Dockerfile 작성 및 최적화

### PPT (02docker, 03docker)

#### Dockerfile 기본: FROM
- Dockerfile은 항상 다른 이미지에서 시작
- `FROM postgres:15.0` — 특정 버전 태그 지정 권장 (재현 가능한 빌드를 위해)

#### Dockerfile 빌드와 이름 지정
```bash
docker build .                    # 현재 디렉토리
docker build -t first_image .     # 이름 지정
docker build -t first_image:v0 .  # 이름 + 태그(버전) 지정
```

#### 이미지 커스터마이징: RUN
```dockerfile
FROM ubuntu
RUN apt-get update
RUN apt-get install -y python3
```
- `-y` 플래그 필수: 빌드 중에는 사용자 입력 불가. 자동 승인

#### 파일 복사: COPY
```dockerfile
COPY /projects/pipeline_v3/pipeline.py /app/pipeline.py   # 파일 한 개
COPY /projects/pipeline_v3/ /app/                          # 폴더 전체
```
- 상위 디렉토리(빌드 컨텍스트 바깥)에서는 복사 불가: `COPY ../init.py /` → 에러

#### 파일 다운로드 최적화
- 문제: 각 RUN 명령어가 별도의 레이어를 생성. 나중에 파일을 삭제해도 크기는 줄지 않음
- 해결: 하나의 RUN으로 묶기 (다운로드, 압축 해제, 정리를 한 번에)
```dockerfile
RUN curl <url> -o <dest>/<filename>.zip \
    && unzip <dest>/<filename>.zip -d <unzipped-dir> \
    && rm <dest>/<filename>.zip
```

#### 시작 명령어: CMD
```dockerfile
CMD <shell-command>
```
- 컨테이너가 시작될 때 자동으로 실행되는 명령어
- 이미지 크기를 증가시키지 않음. 여러 개 있으면 마지막 것만 적용
- `docker run -it ubuntu bash` 처럼 run 명령에 추가하면 CMD를 일시적으로 덮어쓸 수 있음

#### Docker 캐싱 원리
- Dockerfile의 각 명령은 파일 시스템을 변경 → 그 변경 사항(diff)이 레이어
- 이미지 = 모든 레이어의 합
- 변하지 않은 레이어는 캐시에서 재사용 → 빠른 빌드
- 바뀐 명령 이후의 모든 레이어는 다시 빌드됨

#### 명령어 순서 최적화
- ❌ 잘못된 순서: COPY(자주 바뀌는 파일)를 먼저 → 그 뒤 모든 레이어 캐시 무효화
- ✅ 올바른 순서: 자주 바뀌지 않는 명령(패키지 설치)을 먼저, COPY를 맨 뒤로
```dockerfile
# ✅ 올바른 순서
FROM ubuntu
RUN apt-get update
RUN apt-get install -y python3
COPY /app/pipeline.py /app/pipeline.py
```

#### WORKDIR — 작업 디렉토리 설정
```dockerfile
# ❌ WORKDIR 없이
RUN /home/repl/projects/pipeline/init.sh
RUN /home/repl/projects/pipeline/start.sh

# ✅ WORKDIR 사용
WORKDIR /home/repl/projects/pipeline/
RUN ./init.sh
RUN ./start.sh
```
- 이후의 COPY, RUN, CMD 명령이 모두 이 경로를 기준으로 실행
- 컨테이너 실행 시 명령어도 WORKDIR에서 실행

#### USER — root 대신 일반 사용자로
```dockerfile
FROM ubuntu
RUN apt-get update
# 여기까지는 root로 실행
USER repl
# 이후부터는 repl 사용자
RUN whoami  # → repl
```
- Best Practice: root로 모든 작업을 하지 말 것. 필요한 권한만 가진 사용자 사용

#### ARG vs ENV 변수
- ARG: 빌드 시점에만 유효한 변수. `--build-arg`로 덮어쓰기 가능
  ```dockerfile
  ARG python_version=3.9.7-1
  RUN apt-get install python3=$python_version
  ```
- ENV: 빌드와 런타임 모두에서 사용하는 환경 변수. `docker run --env`로 런타임에 덮어쓰기 가능
  ```dockerfile
  ENV DB_USER=pipeline_user
  CMD psql -U $DB_USER
  ```
- ⚠️ 민감한 정보(비밀번호 등)를 변수로 저장하면 안 됨 (`docker history`로 누구나 볼 수 있음)

#### 안전한 Docker 이미지를 위한 4가지 원칙
1. 신뢰할 수 있는 출처: Docker Hub의 'Docker Official Image', 'Verified Publisher' 이미지 사용
2. 항상 최신 상태로: 베이스 이미지와 패키지를 주기적으로 업데이트
3. 이미지를 최소화: 필요한 패키지만 설치. 불필요한 소프트웨어는 공격 표면을 늘림
4. root로 실행하지 않기: USER 명령으로 권한이 제한된 일반 사용자 지정

#### Dockerfile 명령어 요약
| 명령 | 용도 |
|---|---|
| `FROM` | 베이스 이미지 지정 |
| `RUN` | 빌드 시 셸 명령 실행 |
| `COPY` | 호스트 파일을 이미지로 복사 |
| `CMD` | 컨테이너 시작 시 실행할 명령 |
| `WORKDIR` | 작업 디렉토리 변경 |
| `USER` | 사용자 변경 |
| `ARG` | 빌드 타임 변수 |
| `ENV` | 빌드+런타임 환경 변수 |

---

### datacamp (datacamp-07 — Dockerfile 관련)

#### 이미지 배포 방법
- 사설 레지스트리: URL 포함 이미지 이름 사용. `docker login <registry-url>`로 인증
- `docker tag`: 이미지에 새 이름 붙이기
- `docker image push`: 레지스트리에 업로드
- `docker save -o <file>`: 이미지를 `.tar` 파일로 저장
- `docker load -i <file>`: `.tar` 파일에서 이미지 복원

#### Dockerfile 작성
- `FROM <image>`: 베이스 이미지. 태그 없으면 `latest` 사용. 실무에서는 태그 명시 권장
- `RUN <command>`: 빌드 시 셸 명령 실행. 비대화형(`-y` 플래그) 필수
- `COPY <src> <dest>`: 호스트 파일을 이미지로 복사. 빌드 컨텍스트 바깥 불가
- `CMD <command>`: 컨테이너 시작 시 실행. 이미지 크기 증가 없음. 마지막 CMD만 적용
- `docker build -t <name>:<tag> .`: Dockerfile 빌드

#### 레이어와 캐싱
- 각 Dockerfile 명령 = 레이어(파일 시스템 변경사항)
- 변경되지 않은 레이어 = 캐시에서 재사용 → 빠른 빌드
- 변경된 명령 이후의 모든 레이어는 다시 빌드
- 최적화: 자주 바뀌지 않는 것(패키지 설치)을 먼저, 자주 바뀌는 것(소스 코드 복사)을 나중에

#### WORKDIR, USER, ARG, ENV
- `WORKDIR <path>`: 이후 COPY, RUN, CMD의 기준 경로 설정
- `USER <user>`: root 대신 권한 제한된 사용자로 전환 (보안 Best Practice)
- `ARG <name>=<value>`: 빌드 시점 변수. `--build-arg`로 덮어쓰기
- `ENV <name>=<value>`: 빌드+런타임 환경 변수. `--env`로 덮어쓰기
- 민감 정보를 변수에 저장하지 말 것 (`docker history`로 노출됨)

#### 보안
- 신뢰할 수 있는 이미지 사용 (Official Images, Verified Publisher)
- 최신 상태 유지 (보안 취약점 방지)
- 최소 패키지만 설치 (공격 표면 최소화)
- root 사용 금지 (`USER` 명령으로 일반 사용자 사용)
