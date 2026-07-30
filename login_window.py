from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("관리자 로그인")
        self.resize(300, 150)

        layout = QVBoxLayout()

        #ID 입력칸
        id_layout = QHBoxLayout()
        id_layout.addWidget(QLabel("아이디: "))
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("admin")
        id_layout.addWidget(self.id_input)

        #PW 입력칸
        pw_layout = QHBoxLayout()
        pw_layout.addWidget(QLabel("비밀번호: "))
        self.pw_input = QLineEdit()
        self.pw_input.setEchoMode(QLineEdit.Password) #비밀번호가 화면에 가려지게 만듬
        self.pw_input.setPlaceholderText("1234")
        pw_layout.addWidget(self.pw_input)

        #로그인 버튼
        self.login_btn = QPushButton("로그인")
        self.login_btn.clicked.connect(self.check_login)

        layout.addLayout(id_layout)
        layout.addLayout(pw_layout)
        layout.addWidget(self.login_btn)

        self.setLayout(layout)

    def check_login(self):
        user_id = self.id_input.text()
        user_pw = self.pw_input.text()

        #관리자 테스트 계정
        if user_id == "admin" and user_pw == "1234":
            QMessageBox.information(self, "성공", "로그인되었습니다.")
            self.accept()

        else:
            QMessageBox.warning(self, "실패", "아이디 또는 비밀번호가 틀렸습니다.")
