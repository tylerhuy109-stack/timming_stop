import random, time

from PyQt6.QtWidgets import QApplication, QLCDNumber, QMainWindow, QMessageBox, QWidget, QPushButton, QLineEdit, QLabel
from PyQt6.QtCore import QTimer
from PyQt6 import uic
import sys 
import json
class Account:
    def __init__(self, username, password):
        self.username = username
        self.password = password

def load_accounts():
    with open("@.json", "r", encoding="utf-8") as f:
        account_data = json.load(f)
    if isinstance(account_data, dict):
        return [account_data]
    if not isinstance(account_data, list) or not all(isinstance(account, dict) for account in account_data):
        raise ValueError("Dữ liệu tài khoản trong @.json không hợp lệ")
    return account_data

def save_accounts(accounts):
    with open("@.json", "w", encoding="utf-8") as f:
        json.dump(accounts, f, ensure_ascii=False, indent=4)

class Login(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/login.ui", self)
        self.btnRegister.clicked.connect(self.show_register)
        self.btnLogin.clicked.connect(self.check_login)
        self.msg_box = QMessageBox()
    def check_login(self):
        username = self.txtUsername.text()
        password = self.txtPassword.text()
        accounts = load_accounts()
        if any(username == account["username"] and password == account["password"] for account in accounts):
            main.show()
            self.close()
        else:
            self.msg_box.setText("Vui lòng nhập kiểm tra lại thông tin đăng nhập")
            self.msg_box.setIcon(QMessageBox.Icon.Warning)
            self.msg_box.exec()
    def show_register(self):
        register.show()
        self.close()


class Register(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/register.ui", self)
        self.btnLogin.clicked.connect(self.show_login)
        self.btnRegister.clicked.connect(self.check_register)
        self.msg_box = QMessageBox()
    def show_login(self):
        login.show()
        self.close()
    def luu_dang_ky(self):
        account = Account(self.txtUsername.text(), self.txtPassword.text())
        accounts = load_accounts()
        accounts.append(account.__dict__)
        save_accounts(accounts)
    def check_register(self):
        username = self.txtUsername.text()
        password = self.txtPassword.text()
        if not username or not password:
            self.msg_box.setText("Vui lòng nhập đầy đủ thông tin đăng ký")
            self.msg_box.setIcon(QMessageBox.Icon.Warning)
            self.msg_box.exec()
            return False
        accounts = load_accounts()
        if any(username == account["username"] for account in accounts):
            self.msg_box.setText("Tên đăng nhập đã tồn tại")
            self.msg_box.setIcon(QMessageBox.Icon.Warning)
            self.msg_box.exec()
            return False
        self.luu_dang_ky()
        return True
        
        

class Main(QMainWindow):
    def __init__(self) :
        super().__init__()
        uic.loadUi("gui/main.ui", self)
        self.btnAcc_info.clicked.connect(self.show_acc_info)
        self.btnLogin.clicked.connect(self.show_login)
        self.btnezgame.clicked.connect(lambda: self.show_game("Easy"))
        self.btnhrdgame.clicked.connect(lambda: self.show_game("Hard"))
        self.btnhelgame.clicked.connect(lambda: self.show_game("Help"))
    def show_acc_info(self):
        acc_info.refresh_accounts()
        acc_info.show()
        self.close()
    def show_game(self, difficulty):
        game.show()
        game.set_difficulty(difficulty)
        game.set_time()
        self.close()
    def show_login(self):
        login.show()
        self.close()

class playGame(QMainWindow,QLCDNumber):
    def __init__(self, Difficulty):
        super().__init__()
        uic.loadUi("gui/game.ui", self)
        self.btnmain.clicked.connect(self.show_main)
        self.btnmain.clicked.connect(self.reset_time)
        self.Difficulty = Difficulty
        self.btnstart.clicked.connect(self.start_time)
        self.btnstop.clicked.connect(self.stop_time)
        self.btnreset.clicked.connect(self.reset_time)
        self.btnmain.clicked.connect(self.set_time)
        self.lcdNumber.setDigitCount(7)

        self.timer = QTimer(self)
        self.timer.setInterval(10)
        self.timer.timeout.connect(self.update_time)

        self.elapsed_time = 0.0
        self.running = False

        self.lcdNumber.display("0.00")

    def start_time(self):
        if not self.running:
            self.running = True
            self.timer.start() 
            
    def stop_time(self):
        if self.running:
            self.running = False
            self.timer.stop()
        displayed_time = float(f"{self.elapsed_time:.2f}")
        difference = abs(self.target - displayed_time)
        self.value.setText(f"Chênh lệch: {difference:.2f} giây")
            
    def reset_time(self):
        self.timer.stop()
        self.running = False
        self.elapsed_time = 0.0
        self.lcdNumber.display("0.00")
        self.set_time()

        
    def set_difficulty(self, Difficulty):
        self.Difficulty = Difficulty
        self.show_dificulty()
    def show_main(self):
        main.show()
        self.close()
    def show_dificulty(self):
        self.dif.setText(self.Difficulty)
    def set_time(self):
        if self.Difficulty == "Easy":
            target = round(random.uniform(1, 5), 0)
        elif self.Difficulty == "Hard":
            target = round(random.uniform(4, 8), 1)
        elif self.Difficulty == "Help":
            target = round(random.uniform(7, 10), 2)
        self.target = target
        self.time.setText(f"Target: {target}")
        self.value.setText("Chênh lệch: --")
    def update_time(self):
        self.elapsed_time += 0.01
        self.lcdNumber.display(f"{self.elapsed_time:.2f}")

class Acc_info(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/acc_info.ui", self)
        self.btnMain.clicked.connect(self.show_main)
        self.btnDelete.clicked.connect(self.delete_selected_account)
        self.refresh_accounts()

    def refresh_accounts(self):
        self.listWidget.clear()
        for account in load_accounts():
            self.listWidget.addItem(f"Username: {account['username']}")

    def delete_selected_account(self):
        selected_index = self.listWidget.currentRow()
        if selected_index < 0:
            QMessageBox.warning(self, "Chưa chọn tài khoản", "Vui lòng chọn tài khoản cần xóa.")
            return

        accounts = load_accounts()
        account = accounts[selected_index]
        result = QMessageBox.question(
            self,
            "Xác nhận xóa",
            f"Bạn có chắc muốn xóa tài khoản '{account['username']}' không?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if result == QMessageBox.StandardButton.Yes:
            accounts.pop(selected_index)
            save_accounts(accounts)
            self.refresh_accounts()

    def show_main(self):
        main.show()
        self.close()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    game = playGame("Easy")
    login = Login()
    login.show()
    register = Register()
    main = Main()
    acc_info = Acc_info()
    app.exec() 

