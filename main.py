import sys
from PyQt5.QtWidgets import QApplication
from login_window import LoginWindow
from main_window import MainWindow

if __name__ == '__main__':
    app = QApplication(sys.argv)

    # 1. 로그인 창 띄우기
    login = LoginWindow()
    if login.exec_() == LoginWindow.Accepted:
        # 2. 로그인 성공 시 메인 재고 관리 창 오픈
        main = MainWindow()
        main.show()
        sys.exit(app.exec_())