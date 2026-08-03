import pymysql

class DBManager:
    def __init__(self):
        self.host = 'localhost'
        self.user = 'root'
        self.password = 'wodh110112' #(중요!!!!) 본인 MySQL 비밀번호에 맞게 수정하기
        self.db_name = 'donkatsu_db'

        #프로그램 실행 시 DB 및 테이블 존재 여부 확인 후 자동 생성
        self.init_database()

    #보통 DB에 접근할 때는 어떤 DB를 쓸지 db ='*****'형태로 지정해주지만,처음에는 db자체가 존재하지 않을 수 있기 때문에, DB이름을 빼고 MySQL서버 자체에 접속
    def init_database(self):
        conn = pymysql.connect(
            host = self.host,
            user = self.user,
            password = self.password,
            charset = 'utf8mb4'
        )

        #DB작업을 하다 중간에 에러가 나더라도, finally 블록을 통해 MySQL 연결을 안전하게 종료하도록 보장
        try:
            with conn.cursor() as cursor:
                #1. 데이터베이스 생성
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.db_name} DEFAULT CHARACTER SET utf8mb4")
                cursor.execute(f"USE {self.db_name};")

                #2. 식자재 테이블 생성
                create_table_sql = """
                CREATE TABLE IF NOT EXISTS ingredients (
                material_id INT AUTO_INCREMENT PRIMARY KEY,
                material_name VARCHAR(50) NOT NULL,
                category VARCHAR(30) NOT NULL,
                stock_quantity INT DEFAULT 0
                );
                """
                cursor.execute(create_table_sql)
            conn.commit()
        finally:
            conn.close()

    def get_connection(self):
        #생성된 donkatsu_db 데이터베이스 연결 생성
        return pymysql.connect(
            host = self.host,
            user = self.user,
            password = self.password,
            db = self.db_name,
            charset = 'utf8mb4',
            cursorclass = pymysql.cursors.DictCursor
        )

    #CRUD 기능 쿼리

    #1. 목록 보여주기, Read
    def get_all_ingredients(self):
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "SELECT material_id, material_name, category, stock_quantity FROM ingredients ORDER BY material_id ASC "
                cursor.execute(sql)
                return cursor.fetchall()
        finally:
            conn.close()

    #2. 추가하기, Create
    def add_ingredient(self, name, category, quantity):
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO ingredients (material_name, category, stock_quantity) VALUES (%s, %s, %s)"
                cursor.execute(sql, (name, category, quantity))
                conn.commit()
        finally:
            conn.close()

    #3. 수정하기, Update
    def update_ingredient(self, m_id, name, category, quantity):
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "UPDATE ingredients SET material_name = %s, category = %s, stock_quantity = %s WHERE material_id = %s"
                cursor.execute(sql, (name, category, quantity, m_id))
                conn.commit()
        finally:
            conn.close()

    #4. 삭제하기, Delete
    def delete_ingredient(self, m_id):
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "DELETE FROM ingredients WHERE material_id = %s"
                cursor.execute(sql, (m_id,))
            conn.commit()
        finally:
            conn.close()
