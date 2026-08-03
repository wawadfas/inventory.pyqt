# inventory.pyqt: 식자재 관리 프로그램 (관리자 전용)
-> 음식점 주인이 다룰 수 있는 간단한 재고 관리 프로그램

# 주요 기능 
1. 관리자 전용 로그인 기능 지원
2. 식자재 목록 조회 및 자동 정렬
3. 신규 식자재 등록 (Create)
4. 식자재 정보 수정 (Update)
5. 선택한 식자재 삭제 (Delete)

# 사용한 기술 스택
-- Language: Python 3.10
-- GUI Framwork: PyQt5
-- Database: MySQL / PyMySQL
-- IDE / Tools: VS Code, MySQL Workbench

# 프로젝트 구조
inventroy.pyqt
|
|- donkatsu_db.sql
|- db_manager.py
|- login_window.py
|- main_window.py
|- main.py
|- ReadMe.md

# 실행 방법
1. Python 3.10version 
2. MySQL Server 구동 및 DB 접속 정보 설정 (self.password = '본인 MySQL 비밀번호')
3. 필수 라이브러리 설치 -> powershell에서 pip install PyQt5 pymysql 

# 참고 사항 
PyQt5 SizePolicy: https://studyingrabbit.tistory.com/24
PyQt5 setHorizontalHeaderLabels(): https://wikidocs.net/312789

# 실행 화면
-- login_window
<img width="294" height="170" alt="Image" src="https://github.com/user-attachments/assets/dfc9fc17-a473-4ba8-ae60-f5b87bd3545e" />

-- main_window
<img width="791" height="619" alt="Image" src="https://github.com/user-attachments/assets/dd321bb5-13e9-4197-b25b-9c7169028933" />