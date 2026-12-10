# Django 기반 계정 정보 관리 시스템

여러 온라인 서비스의 계정 정보를 한 곳에서 등록하고 관리하는 웹 애플리케이션입니다. 서비스명, 사용자명, 이메일, 메모를 기록하며 계정 비밀번호는 저장 항목에 포함되지 않습니다.

## 주요 기능

| 기능 | 설명 |
| --- | --- |
| 목록 조회 | 등록된 계정을 ID 내림차순으로 표시합니다. |
| 상세 조회 | 계정 정보와 등록·수정 시간을 확인할 수 있습니다. |
| 계정 등록 | 서비스명, 사용자명, 이메일, 메모를 입력해 계정 정보를 저장합니다. |
| 계정 수정 | 상세 정보에서 기존 계정 정보를 불러와 수정합니다. |
| 계정 삭제 | 선택한 계정 정보를 삭제하고 목록으로 돌아갑니다. |

## 기술 스택 및 구현

- **백엔드** — Python, Django 5.0.3
- **화면** — Django Templates, HTML, CSS
- **데이터베이스** — MySQL, mysqlclient
- **요청 처리** — Django URL 패턴을 함수형 뷰에 연결했습니다. 등록·수정·삭제는 POST 요청으로 처리한 뒤 목록으로 이동합니다.
- **데이터 처리** — Django의 DB 커서로 SQL을 실행하고, 사용자 입력과 계정 ID는 쿼리 매개변수로 전달합니다.

## 실행 영상

[프로젝트 구동 영상 보기](https://github.com/CBY000724/account-management-project/blob/main/프로젝트1%20구동영상.mp4)

## 로컬 실행 방법

1. Python 3.10 이상과 MySQL을 준비합니다.

   ```bash
   git clone https://github.com/CBY000724/account-management-project.git
   cd account-management-project
   python -m venv .venv
   ```

2. 가상 환경을 활성화한 다음 필요한 패키지를 설치합니다. Windows PowerShell에서는 `.\.venv\Scripts\Activate.ps1`, macOS/Linux에서는 `source .venv/bin/activate`를 실행합니다.

   ```bash
   python -m pip install Django==5.0.3 mysqlclient
   ```

3. MySQL에서 [테이블 정의서](project1%28테이블%20정의서%29.sql)를 실행해 `project1` 데이터베이스와 `accounts` 테이블을 만듭니다. 예시 데이터가 필요하면 이어서 [예시 데이터 SQL](project1%28insert%29.sql)을 실행합니다.
4. `config/settings.py`의 `DATABASES['default']`에서 DB 사용자명과 비밀번호를 로컬 MySQL 설정에 맞춥니다. 기본 접속 주소는 `localhost:3306`입니다.
5. Django 기본 테이블을 준비하고 개발 서버를 실행합니다.

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

6. 브라우저에서 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)을 열면 계정 목록이 표시됩니다.

## 주요 파일

| 경로 | 역할 |
| --- | --- |
| `account/urls.py` | 계정 목록·상세·등록·수정·삭제 경로 정의 |
| `account/views.py` | 폼 요청 처리, SQL 실행, 화면 렌더링 |
| `account/templates/account/` | 목록·상세·등록·수정 화면 |
| `account/static/account/style.css` | 계정 관리 화면 스타일 |
| `config/settings.py` | Django 및 MySQL 연결 설정 |
