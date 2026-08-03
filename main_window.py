import sys
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QComboBox, QPushButton, QTableWidget, QTableWidgetItem, 
    QMessageBox, QHeaderView, QGroupBox, QSizePolicy
)

from PyQt5.QtCore import Qt 
from db_manager import DBManager

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = DBManager()   # DBManager 객체를 생성하여 DB연동 준비
        self.selected_id = None  # 클릭한 항목의 material_id 저장용
        self.initUI()   # 화면 UI 요소들을 배치
        self.load_data()    # DB의 기존 식자재 목록을 가져와 테이블에 표시


    # 식자재 재고 관리 메인 화면
    def initUI(self):
        self.setWindowTitle("돈까스 식자재 재고 관리 시스템")
        self.resize(800, 600)  # 창 초기 크기 설정

        # 메인 위젯 및 메인 레이아웃 설정
        main_widget = QWidget()
        self.setCentralWidget(main_widget) # 생성한 메인 위젯을 QMainWindow의 중앙 영역으로 생성
        main_layout = QVBoxLayout()

        # 1. 상단 입력/수정 폼 (QGroupBox)
        group_box = QGroupBox("식자재 정보 입력 및 수정")

        # 1-1. 후술될 버튼 레이아웃에서 설정된 버튼들의 기능을 세로(위에서 아래, V)로 쌓아둘 예정
        form_layout = QVBoxLayout()

        # 입력 필드 레이아웃
        input_layout = QHBoxLayout()
        
        input_layout.addWidget(QLabel("재료명:"))
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("재료명 (예: 돼지 등심)")
        input_layout.addWidget(self.name_input)

        input_layout.addWidget(QLabel("분류:"))
        self.category_combo = QComboBox()
        self.category_combo.addItems(["육류", "곡물류", "치즈/가공품", "소스", "야채류", "기타"])
        input_layout.addWidget(self.category_combo)

        input_layout.addWidget(QLabel("재고량:"))
        self.quantity_input = QLineEdit()
        self.quantity_input.setPlaceholderText("재고량 (숫자만)")
        input_layout.addWidget(self.quantity_input)

        # 버튼 레이아웃
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("신규 추가")
        self.add_btn.clicked.connect(self.add_ingredient)

        self.edit_btn = QPushButton("선택 항목 수정")
        self.edit_btn.clicked.connect(self.update_ingredient)

        self.delete_btn = QPushButton("선택 항목 삭제")
        self.delete_btn.setStyleSheet("background-color: #ffcccc; color: red; font-weight: bold;")
        self.delete_btn.clicked.connect(self.delete_data)

        self.reset_btn = QPushButton("초기화")
        self.reset_btn.clicked.connect(self.clear_inputs)

        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.edit_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.reset_btn)

        form_layout.addLayout(input_layout) # form_layout = QVBoxLayout()
        form_layout.addLayout(btn_layout) # form_layout = QVBoxLayout()
        group_box.setLayout(form_layout)

        
        #하단 식자재 목록 테이블 (QTableWidget)
        
        title_label = QLabel("<b>[전체 식자재 목록] (항목을 클릭하면 수정/삭제가 가능합니다)</b>")
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["재료ID", "재료명", "분류", "현재 재고량"])
        self.table.cellClicked.connect(self.on_cell_clicked)

        # <추가> 기존의 main_window창에서 중복되어 좌측 세로에 숫자가 두번 표시되지 않도록 설정 
        self.table.verticalHeader().setVisible(False)

        # <추가> 식자재 목록의 여백이 많아 추가한 코드. horizontalHeader(): 수평 헤더를 반환
        # setSectionResizeMode(): 헤더의 크기를 조절하는 방식을 지정
        # QHeaderView.Stretch: 헤더의 폭을 위젯의 폭과 같도록 설정
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # <추가> 모든 위젯들은 기본 사이즈에 대한 정책을 가지고 있음(SizePolicy)
        # Expanding: 창의 크기가 커짐에 따라 위젯들이 공백 없이 가득채워주는 정책
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        #메인 레이아웃에 위젯 추가
    
        main_layout.addWidget(group_box)
        main_layout.addWidget(title_label)
        
        #stretch=1을 부여하여 남은 세로 여백 전체를 표가 차지하도록 설정
        main_layout.addWidget(self.table, stretch=1)

        main_widget.setLayout(main_layout)

    
    # DB 연동 및 기능 메서드들
    
    def load_data(self):
        rows = self.db.get_all_ingredients() # DB 전체 데이터를 가져옴 from db_manager.py
        self.table.setRowCount(len(rows)) # len(rows) == 2일 경우, 표의 줄 수를 2줄로 세팅

        # 가져온 데이터의 개수만큼 반복문을 실행
        for row_idx, row in enumerate(rows):
            # 화면 첫 번째 열에는 무조건 1부터 차례대로 번호를 찍음
            display_num = str(row_idx + 1 )
            id_item = QTableWidgetItem(display_num)

            # 진짜 DB의 material_id는 id_item 내부에 몰래 저장(UserRole)
            # UserRole: 정의된 데이터가 아닌 사용자가 커스텀한 데이터가 저장됨
            id_item.setData(Qt.UserRole, row['material_id'] )
            self.table.setItem(row_idx, 0, id_item)
            self.table.setItem(row_idx, 1, QTableWidgetItem(row['material_name']))
            self.table.setItem(row_idx, 2, QTableWidgetItem(row['category']))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(row['stock_quantity'])))

    # <수정> 화면에 보이는 1,2,3 대신 숨겨둔 진짜 DB material_id를 가져옴
    def on_cell_clicked(self, row, column):
       
        self.selected_id = self.table.item(row, 0).data(Qt.UserRole)

        self.name_input.setText(self.table.item(row, 1).text())
        category_text = self.table.item(row, 2).text()
        index = self.category_combo.findText(category_text)
        if index >= 0:
            self.category_combo.setCurrentIndex(index)

        self.quantity_input.setText(self.table.item(row, 3).text())

    # 새로운 식자재 추가
    def add_ingredient(self):
        name = self.name_input.text().strip()
        category = self.category_combo.currentText()
        quantity = self.quantity_input.text().strip()

        # 식자재 이름 or 재고량을 입력하지 않을 경우
        if not name or not quantity:
            QMessageBox.warning(self, "경고", "재료명과 재고량을 모두 입력해주세요.")
            return

        try:
            self.db.add_ingredient(name, category, int(quantity))
            QMessageBox.information(self, "성공", "새 식자재가 추가되었습니다.")
            self.clear_inputs()
            self.load_data()
        except ValueError:
            QMessageBox.warning(self, "경고", "재고량은 숫자만 입력 가능합니다.")

    # 식자재 수정하기
    def update_ingredient(self):

        # 식자재 테이블에서 선택하지 않았을 경우
        if not self.selected_id:
            QMessageBox.warning(self, "경고", "수정할 항목을 테이블에서 먼저 선택해주세요.")
            return

        name = self.name_input.text().strip()
        category = self.category_combo.currentText()
        quantity = self.quantity_input.text().strip()

        try:
            self.db.update_ingredient(self.selected_id, name, category, int(quantity))
            QMessageBox.information(self, "성공", "식자재 정보가 수정되었습니다.")
            self.clear_inputs()
            self.load_data()
        except ValueError:
            QMessageBox.warning(self, "경고", "재고량은 숫자만 입력 가능합니다.")

    # 식자재 삭제하기
    def delete_data(self):
        if not self.selected_id:
            QMessageBox.warning(self, "경고", "삭제할 항목을 테이블에서 먼저 선택해주세요.")
            return

        reply = QMessageBox.question(self, "확인", "정말로 이 식자재를 삭제하시겠습니까?",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.db.delete_ingredient(self.selected_id)
            QMessageBox.information(self, "성공", "삭제되었습니다.")
            self.clear_inputs()
            self.load_data()

    # 입력한 양식 (ex.재료명, 분류, 재고량)을 초기화 해주는 함수
    def clear_inputs(self):
        self.selected_id = None
        self.name_input.clear() # 재료명의 QLineEdit에 있던 텍스트를 싹 다 지움
        self.category_combo.setCurrentIndex(0) # QComboBox의 선택 위치를 가장 첫 번째 항목으로 되돌려줌 ex.육류
        self.quantity_input.clear() # 재고량의 QLineEdit에 있던 텍스트를 싹 다 지움