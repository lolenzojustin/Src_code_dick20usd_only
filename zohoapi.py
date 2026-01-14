import requests
import re
import time
import json
import os
# URL dùng để lấy Token
OAUTH_URL = "https://accounts.zoho.com/"
# URL dùng để thao tác Mail
MAIL_API_URL = "https://mail.zoho.com/api/"

class ZohoMailAPI:
    def __init__(self, config_name='config_zoho.json'):
            self.access_token = None
            
            # --- XỬ LÝ ĐƯỜNG DẪN TỰ ĐỘNG ---
            # 1. Lấy thư mục đang chứa file zohoapi.py
            base_path = os.path.dirname(os.path.abspath(__file__))
            
            # 2. Tạo đường dẫn tuyệt đối đến file config_zoho.json
            self.config_path = os.path.join(base_path, config_name)
            
            # 3. Load cấu hình
            self.config = self._load_config(self.config_path)
            
            # 4. Gán thông số
            self.client_id = self.config.get("client_id")
            self.client_secret = self.config.get("client_secret")
            self.refresh_token = self.config.get("refresh_token")
            self.account_id = self.config.get("account_id")
    def _load_config(self, path):
        """Hàm phụ trợ để đọc file JSON"""
        try:
            if not os.path.exists(path):
                raise FileNotFoundError(f"Không tìm thấy file cấu hình tại: {path}")
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"[-] Lỗi khi đọc file config: {e}")
            return {}
    def refresh_access_token(self):
        """Hàm cấp lại Access Token"""
        url = f"{OAUTH_URL}oauth/v2/token"
        data = {
                    "refresh_token": self.refresh_token,
                    "client_id": self.client_id,
                    "client_secret": self.client_secret,
                    "grant_type": "refresh_token"
                }
        try:
            response = requests.post(url, data=data)
            if response.status_code == 200:
                result = response.json()
                self.access_token = result.get("access_token")
                print("=> Access Token mới đã sẵn sàng.", self.access_token)
                return True
            else:
                print(f"=> Lỗi cấp Token: {response.text}")
                return False
        except Exception as e:
            print(f"=> Lỗi kết nối Token: {e}")
            return False

    def step2_get_emails(self,target_email):
            """BƯỚC 2: Tải danh sách email dựa trên tìm kiếm cụ thể ( ở đây là kiếm theo email)"""
            if not self.access_token:
                print(f"[{time.strftime('%H:%M:%S')}] Lỗi: Chưa có Access Token.")
                return []

            print(f"[{time.strftime('%H:%M:%S')}] Bước 2: Đang tìm kiếm email với tiêu đề 'entire:026c0pxlazje%40aieduvn.com'...")
            
            # Endpoint tìm kiếm của Zoho Mail API
            url = f"https://mail.zoho.com/api/accounts/{self.account_id}/messages/search"
            
            # Cấu hình Header với Access Token đã lấy ở Bước 1
            headers = {
                "Authorization": f"Zoho-oauthtoken {self.access_token}",
                "Accept": "application/json",
                "Content-Type": "application/json"
            }
            
            # Thiết lập tham số truy vấn (Query Parameters)
            # Sử dụng subject: để thu hẹp phạm vi tìm kiếm vào tiêu đề email
            params = {
                # "searchKey": "entire:026c0pxlazje%40aieduvn.com",
                "searchKey": f"entire:{target_email}",
                "start": 1,
                "limit": 20
            }

            try:
                # Thực hiện yêu cầu GET
                response = requests.get(url, headers=headers, params=params)
                
                # Kiểm tra mã trạng thái HTTP
                if response.status_code == 200:
                    data = response.json()
                    emails = data.get("data", [])
                    
                    if not emails:
                        print("    => Kết quả: Không tìm thấy email nào khớp với tìm kiếm.")
                    else:
                        print(f"    => Thành công! Tìm thấy {len(emails)} email phù hợp.")
                        print("    => Danh sách email đã tải về.",emails)
                    return emails
                else:
                    print(f"    => Lỗi API ({response.status_code}): {response.text}")
                    return []
                    
            except Exception as e:
                print(f"    => Lỗi khi kết nối lấy email: {e}")
                return []
    # def step3_get_full_content(self, message_id):
    #     """Bước 3: Lấy nội dung HTML"""
    #     if not self.access_token:
    #         return None

    #     # Endpoint lấy nội dung
    #     url = f"{MAIL_API_URL}accounts/{ACCOUNT_ID}/messages/{message_id}/content"
    #     headers = {
    #         "Authorization": f"Zoho-oauthtoken {self.access_token}"
    #     }
    #     try:
    #         response = requests.get(url, headers=headers)
    #         if response.status_code == 200:
    #             result = response.json()
    #             # Zoho trả về nội dung trong data -> content
    #             return result.get("data", {}).get("content", "")
    #         return None
    #     except:
    #         return None
    def step3_get_full_content(self, message_id):
        """BƯỚC 3: Truy cập hiện thị nội dung gốc (Yêu cầu Message ID)"""
        # In thông báo đang thực hiện đọc nội dung chi tiết của một thư cụ thể
        print(f"[{time.strftime('%H:%M:%S')}] Bước 3: Đang đọc nội dung chi tiết...")
        # In ID thư mục và ID tin nhắn để kiểm tra tính chính xác
        print(f"    => MessageID: {message_id}")
        
        # Đường dẫn API lấy nội dung thư theo cấu trúc tài liệu Zoho yêu cầu
        url = f"{MAIL_API_URL}accounts/{self.account_id}/messages/{message_id}/originalmessage"
        
        # Thiết lập các Headers tiêu chuẩn cho yêu cầu lấy nội dung
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Zoho-oauthtoken {self.access_token}"
        }
        
        try:
            # Gửi yêu cầu GET đến API lấy nội dung thư
            res = requests.get(url, headers=headers).json()
            # Trích xuất chuỗi văn bản HTML/Text của email từ trường data -> content
            content = res.get("data", {}).get("content", "")
            return content
        except Exception as e:
            # In lỗi nếu không thể lấy được nội dung email
            print(f"    => Lỗi khi đọc nội dung email: {e}")
            return ""
    def step4_code_dick20usd(self, text):
            """BƯỚC 4: Tìm mã code trong nội dung email"""
            print(f"[{time.strftime('%H:%M:%S')}] Bước 4: Đang phân tích HTML để tìm code...")

            # Dùng Regex để tìm chuỗi nằm giữa thẻ <b> và </b>
            # [A-Z0-9] nghĩa là chỉ lấy chữ hoa và số
            # {10,20} nghĩa là độ dài mã từ 10 đến 20 ký tự (để bao quát cả mã 12 hay 15 ký tự)
            match = re.search(r"<b>([A-Z0-9]{10,20})</b>", text)

            if match:
                found_code = match.group(1) # Lấy phần nội dung trong ngoặc đơn
                print(f"    => Đã tìm thấy code: {found_code}")
                return found_code
            else:
                print("    => Không tìm thấy code nào trong thẻ <b>.")
                return None        
    
        

