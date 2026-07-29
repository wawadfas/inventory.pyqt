---1. donkatsu_db 데이터베이스 생성하기
CREATE DATABASE donkatsu_db DEFAULT CHARACTER SET utf8mb4;

---2. 생성한 데이터베이스 사용하기
USE donkatsu_db;

---3. ingredients (식자재) 테이블 생성
CREATE TABLE ingredients (
    material_id INT AUTO_INCREMENT PRIMARY KEY,
    material_name VARCHAR(50) NOT NULL,
    category VARCHAR(30) NOT NULL,
    stock_quantity INT DEFAULT 0 
);

---4. 샘플 데이터 입력
INSERT INTO ingredients (material_id, material_name, category, stock_quantity)
VALUES
(1, '돼지 등심', '육류', 20),
(2, '습식 빵가루', '곡물류', 1),
(3, '모짜렐라 치즈', '치즈/가공품', 11),
(4, '돈까스 소스', '소스', 13);