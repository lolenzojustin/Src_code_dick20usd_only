import sys
import os
from datetime import datetime
import json
from dotenv import load_dotenv, set_key
import requests
import time
from PyQt5 import QtWidgets, QtGui, QtCore
from PyQt5.QtCore import Qt, QThread, pyqtSignal
import random
import uuid
import string
import zohoapi
import re
HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_Code20usdDick_history.txt")

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class Ui_Widget(object):
    def setupUi(self, Widget):
        Widget.setObjectName("Widget")
        Widget.resize(950, 831)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("C:\\Users\\PC\\Desktop\\Src_dick_code20usd\\../Ảnh spam/Hình AI/147874621_1863838487113526_8355355532589835978_n.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Widget.setWindowIcon(icon)
        self.centralwidget = QtWidgets.QWidget(Widget)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setSpacing(7)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")
        self.horizontalLayout_2.addWidget(self.pushButton_2)
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setMinimumSize(QtCore.QSize(0, 25))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.pushButton.setFont(font)
        self.pushButton.setContextMenuPolicy(QtCore.Qt.NoContextMenu)
        self.pushButton.setStyleSheet("background-color: #f1c40f; /* Màu vàng Gold */\n"
"color: black;              /* Chữ màu đen để tương phản tốt với nền vàng */\n"
"border-radius: 5px;        /* Bo góc */\n"
"border: 1px solid #f39c12; /* Viền màu vàng đậm hơn */\n"
"font-weight: bold;         /* Chữ đậm */")
        self.pushButton.setObjectName("pushButton")
        self.horizontalLayout_2.addWidget(self.pushButton)
        self.verticalLayout_2.addLayout(self.horizontalLayout_2)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(9)
        font.setBold(True)
        font.setItalic(False)
        font.setStrikeOut(False)
        font.setKerning(False)
        self.lineEdit_2.setFont(font)
        self.lineEdit_2.setAlignment(QtCore.Qt.AlignCenter)
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.horizontalLayout.addWidget(self.lineEdit_2)
        self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_4.setObjectName("lineEdit_4")
        self.horizontalLayout.addWidget(self.lineEdit_4)
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(8)
        font.setBold(True)
        self.lineEdit_3.setFont(font)
        self.lineEdit_3.setAlignment(QtCore.Qt.AlignCenter)
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.horizontalLayout.addWidget(self.lineEdit_3)
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setText("")
        self.lineEdit.setObjectName("lineEdit")
        self.horizontalLayout.addWidget(self.lineEdit)
        self.horizontalLayout.setStretch(0, 2)
        self.horizontalLayout.setStretch(1, 3)
        self.horizontalLayout.setStretch(2, 2)
        self.horizontalLayout.setStretch(3, 3)
        self.verticalLayout_2.addLayout(self.horizontalLayout)
        self.horizontalLayout_7 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.lineEdit_5 = QtWidgets.QLineEdit(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(9)
        font.setBold(True)
        self.lineEdit_5.setFont(font)
        self.lineEdit_5.setStyleSheet("background-color: #cccccc;\n"
"color: black;\n"
"")
        self.lineEdit_5.setAlignment(QtCore.Qt.AlignCenter)
        self.lineEdit_5.setObjectName("lineEdit_5")
        self.horizontalLayout_7.addWidget(self.lineEdit_5)
        self.lineEdit_7 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_7.setStyleSheet("background-color: #cccccc;\n"
"color: black;\n"
"")
        self.lineEdit_7.setObjectName("lineEdit_7")
        self.horizontalLayout_7.addWidget(self.lineEdit_7)
        self.lineEdit_8 = QtWidgets.QLineEdit(self.centralwidget)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(8)
        font.setBold(True)
        self.lineEdit_8.setFont(font)
        self.lineEdit_8.setStyleSheet("background-color: #999999;\n"
"color: black;")
        self.lineEdit_8.setAlignment(QtCore.Qt.AlignCenter)
        self.lineEdit_8.setObjectName("lineEdit_8")
        self.horizontalLayout_7.addWidget(self.lineEdit_8)
        self.lineEdit_6 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_6.setStyleSheet("background-color: #999999;\n"
"color: black;")
        self.lineEdit_6.setObjectName("lineEdit_6")
        self.horizontalLayout_7.addWidget(self.lineEdit_6)
        self.horizontalLayout_7.setStretch(0, 2)
        self.horizontalLayout_7.setStretch(1, 3)
        self.horizontalLayout_7.setStretch(2, 2)
        self.horizontalLayout_7.setStretch(3, 3)
        self.verticalLayout_2.addLayout(self.horizontalLayout_7)
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setSpacing(7)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton_3.sizePolicy().hasHeightForWidth())
        self.pushButton_3.setSizePolicy(sizePolicy)
        self.pushButton_3.setMinimumSize(QtCore.QSize(0, 28))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.pushButton_3.setFont(font)
        self.pushButton_3.setStyleSheet("background-color: #2ecc71; /* Màu xanh lá cây */\n"
"color: white;              /* Chữ màu trắng cho dễ đọc */\n"
"border-radius: 5px;        /* Bo góc cho giống các nút phía trên */\n"
"border: 1px solid #27ae60; /* Viền màu xanh đậm hơn một chút */\n"
"font-weight: bold;         /* Chữ đậm */")
        self.pushButton_3.setObjectName("pushButton_3")
        self.horizontalLayout_4.addWidget(self.pushButton_3)
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setMinimumSize(QtCore.QSize(0, 28))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.pushButton_4.setFont(font)
        self.pushButton_4.setStyleSheet("background-color: #e74c3c; /* Màu đỏ đậm vừa phải */\n"
"color: white;              /* Chữ màu trắng */\n"
"border-radius: 5px;        /* Bo góc giống các nút trên */\n"
"border: 1px solid #c0392b; /* Viền màu đỏ sẫm hơn */\n"
"font-weight: bold;         /* Chữ đậm */")
        self.pushButton_4.setObjectName("pushButton_4")
        self.horizontalLayout_4.addWidget(self.pushButton_4)
        self.verticalLayout_2.addLayout(self.horizontalLayout_4)
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.txt_log = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_log.setMinimumSize(QtCore.QSize(0, 260))
        font = QtGui.QFont()
        font.setFamily("Consolas")
        font.setPointSize(10)
        self.txt_log.setFont(font)
        self.txt_log.setContextMenuPolicy(QtCore.Qt.CustomContextMenu)
        self.txt_log.setReadOnly(True)
        self.txt_log.setObjectName("txt_log")
        self.horizontalLayout_5.addWidget(self.txt_log)
        self.verticalLayout_2.addLayout(self.horizontalLayout_5)
        self.verticalLayout.addLayout(self.verticalLayout_2)
        Widget.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(Widget)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 950, 26))
        self.menubar.setObjectName("menubar")
        Widget.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(Widget)
        self.statusbar.setObjectName("statusbar")
        Widget.setStatusBar(self.statusbar)

        self.retranslateUi(Widget)
        QtCore.QMetaObject.connectSlotsByName(Widget)

    def retranslateUi(self, Widget):
        _translate = QtCore.QCoreApplication.translate
        Widget.setWindowTitle(_translate("Widget", "Tool lấy code 20$ Dicksportgood"))
        self.pushButton_2.setStyleSheet(_translate("Widget", "QPushButton {\n"
"    background-color: #1e90ff;\n"
"    color: white;\n"
"    border-radius: 6px;\n"
"    padding: 6px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #187bcd;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #145ea8;\n"
"}\n"
""))
        self.pushButton_2.setText(_translate("Widget", "Bắt đầu lấy code"))
        self.pushButton.setText(_translate("Widget", "Mở lịch sử file lấy code"))
        self.lineEdit_2.setStyleSheet(_translate("Widget", "background-color: #cccccc;\n"
"color: black;\n"
""))
        self.lineEdit_2.setText(_translate("Widget", "Key_CapTra ->>>"))
        self.lineEdit_4.setStyleSheet(_translate("Widget", "background-color: #cccccc;\n"
"color: black;\n"
""))
        self.lineEdit_4.setText(_translate("Widget", "Không cần"))
        self.lineEdit_3.setStyleSheet(_translate("Widget", "background-color: #999999;\n"
"color: black;\n"
""))
        self.lineEdit_3.setText(_translate("Widget", "Đường dẫn file proxy ->>>"))
        self.lineEdit.setStyleSheet(_translate("Widget", "background-color: #999999;\n"
"color: black;\n"
""))
        self.lineEdit_5.setText(_translate("Widget", "Phiên Bản ->>>"))
        self.lineEdit_7.setText(_translate("Widget", "số 1"))
        self.lineEdit_8.setText(_translate("Widget", "Đường dẫn file domain ->>"))
        self.pushButton_3.setText(_translate("Widget", "TIẾP TỤC"))
        self.pushButton_4.setText(_translate("Widget", "DỪNG LẠI"))
        self.txt_log.setStyleSheet(_translate("Widget", "QTextEdit {\n"
"    color: lime;\n"
"    background-color: black;\n"
"    font-family: Consolas;\n"
"    font-size: 10pt;\n"
"}\n"
""))
        self.txt_log.setHtml(_translate("Widget", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:\'Consolas\'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">XEM TIẾN TRÌNH, THÔNG BÁO TẠI ĐÂY !</p></body></html>"))



class MultiThread(QThread):
    result = pyqtSignal(str)
    log = pyqtSignal(str)
    task_completed = pyqtSignal() # Tín hiệu báo đã hoàn thành nhiệm vụ

    def __init__(self, path=None, proxy=None, access_token=None):
        super().__init__()
        self.path = path
        self.proxy = proxy
        self.access_token = access_token
        self.apiZoho = None   
        
    def startCheckBalance(self):
        try:
            # ... (Giữ nguyên đoạn code xử lý Proxy -> Gửi Request Spam) ...
            # ... (Copy lại đoạn đầu của bạn vào đây) ...
            ip, port, username, password = self.proxy.split(":")
            proxy_dict = {"http": f"http://{username}:{password}@{ip}:{port}", "https": f"http://{username}:{password}@{ip}:{port}"}
            visitorId = str(uuid.uuid4())
            self.log.emit("🔄 Đang chạy luồng mới...")
            V_Chrome = random.choice(["140", "141", "142", "143"])
            char_set = string.ascii_lowercase + string.digits 
            random_prefix = ''.join(random.choices(char_set, k=12))
            email_random = f"{random_prefix}@aieduvn.com"
            list_prefixes = ["(971) 471", "(503) 261", "(781) 526", "(206) 253"]
            full_phone = f"{random.choice(list_prefixes)}-{''.join(random.choices(string.digits, k=4))}"
            url = "https://api.attentivemobile.com/1/subscribers"
            payload = json.dumps({
                "phone": full_phone, "visitorId": visitorId.replace("-", ""), "companyExternalId": "Nqw",
                "mobile": False, "email": email_random, "creativeId": "1277090", "metadata": {}, "externalUserIDs": None
            })
            headers = {
                'content-type': 'application/json', 'origin': 'https://creatives.attn.tv',
                'user-agent': f'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{V_Chrome}.0.0.0 Safari/537.36'
            }
            self.log.emit(f"🚀 Đang đi lấy code với mã {random_prefix}")
            try:
                response = requests.post(url, headers=headers, data=payload, proxies=proxy_dict, timeout=30)
            except Exception as e:
                self.log.emit(f"❌ Lỗi request spam: {e}")
                return # Sẽ nhảy xuống finally để phát tín hiệu
            
            # --- XỬ LÝ KẾT QUẢ ---
            if response.status_code == 204:
                self.log.emit(f"✅ Spam thành công! Đợi 25s check mail...")
                time.sleep(25)

                self.apiZoho = zohoapi.ZohoMailAPI()
                print("client_id là:", self.apiZoho.client_id)
                print("client_secret là:", self.apiZoho.client_secret)
                print("refresh_token là:", self.apiZoho.refresh_token)
                print("account_id là:", self.apiZoho.account_id)
                if not self.apiZoho.refresh_access_token():
                      self.log.emit("❌ Lỗi Token Zoho.")
                      return

                email_list = self.apiZoho.step2_get_emails(email_random)
                if email_list == "TOKEN_EXPIRED":
                    self.apiZoho.refresh_access_token()
                    email_list = self.apiZoho.step2_get_emails(email_random)
                
                if not email_list:
                    self.log.emit("⚠️ Chưa thấy mail, chờ thêm 10s...")
                    time.sleep(10)
                    email_list = self.apiZoho.step2_get_emails(email_random)

                if not email_list:
                    self.log.emit("❌ Không tìm thấy email nào.")
                    return

                for email_random in email_list:
                    if not isinstance(email_random, dict): 
                        continue
                    subject = email_random.get("subject", "")
                    if "welcome to the team" in subject.lower():
                        print(f"\n--- PHÁT HIỆN EMAIL CODE 20USD DICKS: '{subject}' ---")
                        
                        # Lấy messageId (định danh duy nhất của thư) để đọc nội dung
                        message_id = email_random.get("messageId")
                        print(f"    => Message ID: {message_id}")
                        # Gọi Bước 3: Tải nội dung HTML chi tiết của email_random này
                        full_content = self.apiZoho.step3_get_full_content(message_id)
                        print("  full_content là 1 html dài: ")
                        if full_content:
                            # Gọi Bước 4: Tìm mã coupon 12 ký tự trong nội dung vừa tải
                            code = self.apiZoho.step4_code_dick20usd(full_content)
                            
                            if code:
                                timestamp = time.strftime('%H:%M:%S')
                                print(f"[{timestamp}] KẾT QUẢ CUỐI CÙNG: {code}")
                                
                                # --- ĐOẠN CODE THÊM VÀO ĐỂ LƯU FILE ---
                                try:
                                    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
                                        f.write(f"{code}\n") # Ghi code và xuống dòng
                                    self.log.emit(f"💾 Đã lưu code vào lịch sử: {code}")
                                    print(f" Đã lưu code vào lịch sử: {code} ")
                                except Exception as e:
                                    self.log.emit(f"❌ Lỗi khi lưu file: {e}")
                                # ---------------------------------------
                                # Trả về mã và dừng vòng lặp
                                return code
                        else:
                            print("    => Lỗi: Không tải được nội dung chi tiết của email_random này.")
            else:
                self.log.emit(f"❌ Lỗi Spam API: {response.status_code}")

        except Exception as e:
            self.log.emit(f"<span style='color: red;'>⚠️ Lỗi hệ thống: {str(e)}</span>")
        finally:
            # --- QUAN TRỌNG: Luôn chạy dòng này dù thành công hay lỗi ---
            self.task_completed.emit()

    def run(self):
        self.startCheckBalance()
class Manager(QtWidgets.QMainWindow, Ui_Widget):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.checked_status = []
        
        # --- Cấu hình Timer ---
        self.auto_timer = QtCore.QTimer()
        self.auto_timer.setSingleShot(True)
        self.auto_timer.timeout.connect(self.run_check_balance)
        
        # --- KẾT NỐI CÁC NÚT BẤM ---
        self.pushButton_2.clicked.connect(self.start_auto_check)   # Nút Bắt đầu
        self.pushButton.clicked.connect(self.open_history_code)    # Nút Lịch sử
        self.pushButton_4.clicked.connect(self.stop_process)       # Nút DỪNG LẠI (New)
        self.pushButton_3.clicked.connect(self.continue_process)   # Nút TIẾP TỤC (New)
        
        self.log("✅ UI sẵn sàng")
        
        # --- Cấu hình file config ---
        self.lineEdit.textChanged.connect(lambda: self.updateConfig("lineEdit"))
        self.lineEdit_6.textChanged.connect(lambda: self.updateConfig("lineEdit_6"))
        self.env_file = "config.env"
        load_dotenv(self.env_file, encoding='utf-8')
        
        if os.getenv("filedomain"):
            self.lineEdit_6.setText(os.getenv("filedomain"))
        if os.getenv("fileproxy"):
            self.lineEdit.setText(os.getenv("fileproxy"))
        
        # Biến kiểm soát trạng thái chạy tự động
        self.is_running_auto = False
        self.check_thread = None # Để quản lý luồng hiện tại

    def updateConfig(self, text):
        if text == "lineEdit":
            set_key(self.env_file, "fileproxy", self.lineEdit.text())
        if text == "lineEdit_6":
            set_key(self.env_file, "filedomain", self.lineEdit_6.text())

    # --- CHỨC NĂNG 1: BẮT ĐẦU ---
    def start_auto_check(self):
        if not self.is_running_auto:
            self.is_running_auto = True
            self.pushButton_2.setText("Đang chạy tự động...")
            self.pushButton_2.setStyleSheet("background-color: red; color: white; font-weight: bold;")
            self.pushButton_2.setEnabled(False) # Khóa nút bắt đầu khi đang chạy
            self.run_check_balance()

    # --- CHỨC NĂNG 2: DỪNG LẠI ---
    def stop_process(self):
        """Hàm xử lý khi bấm nút DỪNG LẠI"""
        if self.is_running_auto:
            self.is_running_auto = False
            self.auto_timer.stop() # Quan trọng: Ngừng bộ đếm nếu đang trong thời gian nghỉ 5s
            self.log("🛑 Đã nhận lệnh DỪNG! Tool sẽ dừng sau khi luồng hiện tại xong (hoặc dừng ngay nếu đang nghỉ).")
            
            # Reset giao diện nút Bắt đầu
            self.pushButton_2.setText("Bắt đầu lấy code")
            self.pushButton_2.setEnabled(True)
            self.pushButton_2.setStyleSheet("background-color: #1e90ff; color: white; border-radius: 6px; padding: 6px; font-weight: bold;")
        else:
            self.log("⚠️ Tool đang không chạy.")

    # --- CHỨC NĂNG 3: TIẾP TỤC ---
    def continue_process(self):
        """Hàm xử lý khi bấm nút TIẾP TỤC"""
        if not self.is_running_auto:
            self.is_running_auto = True
            self.log("▶️ Đang TIẾP TỤC chạy...")
            
            # Cập nhật lại giao diện như lúc bắt đầu
            self.pushButton_2.setText("Đang chạy tự động...")
            self.pushButton_2.setStyleSheet("background-color: red; color: white; font-weight: bold;")
            self.pushButton_2.setEnabled(False)
            
            self.run_check_balance()
        else:
            self.log("⚠️ Tool vẫn đang chạy, không cần bấm tiếp tục.")

    def log(self, msg):
        self.txt_log.append(f"[{datetime.now():%H:%M:%S}] {msg}")

    def on_thread_finished(self):
        """Hàm này được gọi khi luồng chạy xong"""
        # Kiểm tra biến cờ, nếu vẫn là True thì chạy tiếp
        if self.is_running_auto:
            self.log("⏳ Nghỉ 5 giây trước khi chạy luồng tiếp theo...")
            self.auto_timer.start(5000) # Đợi 5s rồi gọi lại run_check_balance
        else:
            self.log("✅ Tool đã dừng hẳn.")

    def run_check_balance(self):
        # Nếu đã bấm dừng thì không chạy hàm này nữa
        if not self.is_running_auto:
            return

        input_fileproxy = self.lineEdit.text().strip()
        proxy_file = input_fileproxy
        
        if not os.path.exists(proxy_file):
            self.log(f"❌ Không thấy file {proxy_file}")
            self.stop_process() # Gọi hàm dừng
            return
            
        try:
            with open(proxy_file, "r", encoding="utf-8") as f:
                list_proxy = [l.strip() for l in f if l.strip()]
            if not list_proxy: 
                self.log("❌ File proxy rỗng")
                self.stop_process()
                return
            proxy_manager = random.choice(list_proxy)
        except Exception as e:
            self.log(f"❌ Lỗi file proxy: {e}")
            self.stop_process()
            return
        
        self.check_thread = MultiThread("Lay_code", proxy=proxy_manager)
        self.check_thread.log.connect(self.log)
        self.check_thread.task_completed.connect(self.on_thread_finished)
        self.check_thread.start()

    def open_history_code(self):
        if os.path.exists(HISTORY_FILE):
            os.startfile(HISTORY_FILE)
            self.log(f"📂 Đã mở file lịch sử: {os.path.basename(HISTORY_FILE)}")
        else:
            self.log("⚠️ File lịch sử chưa tồn tại.")
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    w = Manager()
    w.show()
    sys.exit(app.exec_())