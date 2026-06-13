import random
import os,shutil
import sys
import time
import flet as ft
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

# Import ROOT từ module proxy_processor của bạn
from utils.proxy_processor import ROOT
from utils.profile_regis import remove_profile_data
from utils.threads_process import loops_threads
from utils.profile_regis import generate_profile_data
import asyncio

def refresh_system(page: ft.Page = None):
    page.update()

# kiểm tra, cấu hình đường dẫn và truy cập thông tin
def data_directory_review(page:ft.Page = None):
    '''Kiểm tra và cấu hình đường dẫn dữ liệu cho
    Proxy và Profile'''
    proxy_data_list = os.path.join(ROOT, "proxy_data", "proxy_data.csv")
    chrome_data_profile = os.path.join(ROOT, "chrome_data")
    
    proxy_dir_field = ft.TextField(value=f"{proxy_data_list}")
    chrome_dir_field = ft.TextField(value=f"{chrome_data_profile}")
    
    notification_text = ft.Text(value="", color=ft.Colors.GREEN_600, size=13)
    
    def remove_button_click(e,data:str):
        try:
            if os.path.exists(data):
                if os.path.isfile(data):
                    os.remove(data)
                    notification_text.value = f"✅ Đã xoá file: {data}"
                elif os.path.isdir(data):
                    shutil.rmtree(data)
                    notification_text.value = f"✅ Đã xoá thư mục: {data}"
                else:
                    notification_text.value = f"❌ Không thể xác định loại dữ liệu: {data}"
            else:
                notification_text.value = f"❌ Dữ liệu không tồn tại: {data}"
        except Exception as error:
            notification_text.value = f"❌ Lỗi xoá dữ liệu: {error}"
        notification_text.update()
        
    return ft.Column([
            ft.Text("Đường dẫn dữ liệu proxy"),
            proxy_dir_field,
            ft.Text("Đường dẫn dữ liệu profile"),
            chrome_dir_field,
            notification_text,
            ft.Column([
                ft.ElevatedButton("Xoá dữ liệu Proxy", on_click=lambda e: remove_button_click(e, str(proxy_data_list)), width=200, height=45),
                ft.ElevatedButton("Xoá dữ liệu Profile", on_click=lambda e: remove_button_click(e, str(chrome_data_profile)), width=200, height=45)
            ], spacing=20)
        ],spacing=15,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.START
    )

def proxy_table(page:ft.Page = None):
    '''Hiển thị dữ liệu proxy đã được nhập vào'''
    proxy_data_list = os.path.join(ROOT, "proxy_data", "proxy_data.csv")
     # Cập nhật lại giao diện để hiển thị dữ liệu mới nhất
    
    table = ft.DataTable(
         columns=[
                ft.DataColumn(ft.Text("Address")),
                ft.DataColumn(ft.Text("Port")),
                ft.DataColumn(ft.Text("Username")),
                ft.DataColumn(ft.Text("Password"))
            ],
            rows=[
               
            ]
    )
    
    def update_table(e=None):
        if os.path.exists(proxy_data_list):
            df = pd.read_csv(proxy_data_list)
            data_rows = [
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(str(row['addr']))),
                        ft.DataCell(ft.Text(str(row['port']))),
                        ft.DataCell(ft.Text(str(row['username']))),
                        ft.DataCell(ft.Text(str(row['password'])))
                    ]) for index, row in df.iterrows()
                ]
            table.rows = data_rows
            table.update()
       
        else:
            table.rows = []
            return ft.Text("Chưa có dữ liệu proxy nào được nhập.", color=ft.Colors.GREY_400, size=13)
        if e:
            table.update()
            
    
    rf_btn = ft.ElevatedButton("Làm mới danh sách",on_click=update_table)
    
    return ft.Column(
        [
            rf_btn,
            table
        ],alignment=ft.Alignment.CENTER
    )
    

def create_profile_threads(page:ft.Page = None):
    '''Tạo luồng để khởi chạy nhiều profile cùng lúc'''
    # Ví dụ: Tạo 3 luồng để khởi chạy 3 profile khác nhau
    num = ft.TextField(label="Số lượng Worker")
    prf_name = ft.TextField(label="Tên Profile (ví dụ: john, biker , ...)")
    remove_data = ft.ElevatedButton("Xoá dữ liệu sau khi chạy", on_click=remove_profile_data(os.path.join(ROOT,"chrome_data")), width=250, height=45)
    start_button = ft.ElevatedButton("Bắt đầu tạo Profile", 
        on_click=lambda e: loops_threads(int(num.value),
            generate_profile_data, profile=str(prf_name.value), delay=1),
        width=250, height=45
    )
    status_text = ft.Text()
    
    def proxy_approvement(e=None):
        try:
            if os.path.exists():
                pass
            else:
                status_text.value = "Không tìm thấy đường dẫn danh sách dữ liệu Proxy"
        except Exception as error:
            status_text.value = f"An error occurred: {error}"
    prx_bttn = ft.ElevatedButton("Tích hợp Proxy",on_click=proxy_approvement)
    return ft.Column(
        [
            num,
            prf_name,
            start_button,
            remove_data
        ],
        spacing=15, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

# sử dụng để xoá thông tin profile của chrome, sẽ được tích hợp vào phần tuỳ chọn sau
def remove_profile_data(page: ft.Page = None):
    txt_addr = ft.TextField(label="Xoá profile", hint_text="Ví dụ: Profile 1")
    status_text = ft.Text(value="Chưa có proxy nào được nhập.", color=ft.Colors.GREY_400, size=13)
    def on_remove_click(e):
        try:
            if not txt_addr.value.strip():
                status_text.value = "❌ Vui lòng điền thông tin Profile cần xoá!"
                status_text.color = ft.Colors.RED_500
                status_text.update()
            else:
                status_text.value = "✅ Đang tiến hành xóa Profile..."
                status_text.color = ft.Colors.BLUE_500
                status_text.update()
                txt_addr.value = ''
                txt_addr.update()
                remove_profile_data(txt_addr.value.strip())

        except Exception as error:
            print(f"Error removing profile data: {error}")
        
    return ft.Column([
        ft.Text("Tuỳ chọn", size=18, weight=ft.FontWeight.BOLD),
        txt_addr,
        ft.ElevatedButton("Xoá thông tin",  on_click=on_remove_click, width=200, height=45),
        ft.Container(content=status_text, padding=10, bgcolor=ft.Colors.BLACK26, border_radius=8, width=450)
    ], spacing=15, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


# --- HÀM 1: SỬA LẠI LOGIC PROXY ĐỂ TRẢ VỀ GIAO DIỆN (Giữ nguyên cấu trúc dưới) ---
def save_proxy_data(page: ft.Page = None):
    # Khai báo các ô nhập liệu bên trong hàm
    txt_addr = ft.TextField(label="Proxy Address (IP)", hint_text="Ví dụ: 23.95.159.151")
    txt_port = ft.TextField(label="Proxy Port", hint_text="Ví dụ: 45731")
    txt_user = ft.TextField(label="Proxy Username")
    txt_pwd = ft.TextField(label="Proxy Password", password=True, can_reveal_password=True)
    status_text = ft.Text(value="Chưa có proxy nào được nhập.", color=ft.Colors.GREY_400, size=13)

    # Hàm nội bộ kích hoạt khi bấm nút Lưu
    def on_save_click(e=None):
        try:
            if not txt_addr.value.strip() or not txt_port.value.strip():
                status_text.value = "❌ Vui lòng điền tối thiểu địa chỉ IP và Cổng (Port)!"
                status_text.color = ft.Colors.RED_500
                status_text.update()
                return

            proxy_dir = os.path.normpath(os.path.join(ROOT, "proxy_data"))
            if not os.path.exists(proxy_dir):
                os.mkdir(proxy_dir)
                
            csv_file_path = os.path.join(proxy_dir, "proxy_data.csv")
            
            new_data = {
                "addr": [txt_addr.value.strip()],
                "port": [txt_port.value.strip()],
                "username": [txt_user.value.strip()],
                "password": [txt_pwd.value.strip()]
            }
            df_new = pd.DataFrame(new_data)
            
            if os.path.exists(csv_file_path):
                df_old = pd.read_csv(csv_file_path)
                df_final = pd.concat([df_old, df_new], ignore_index=True)
                df_final.to_csv(csv_file_path, index=False)
            else:
                df_new.to_csv(csv_file_path, index=False)
                
            status_text.value = f"✅ Đã lưu Proxy thành công vào file:\n{csv_file_path}"
            status_text.color = ft.Colors.GREEN_600
            status_text.update()

            # Xóa sạch dữ liệu ô nhập sau khi lưu thành công
            txt_addr.value = ""
            txt_port.value = ""
            txt_user.value = ""
            txt_pwd.value = ""
            txt_addr.update()
            txt_port.update()
            txt_user.update()
            txt_pwd.update()
            
        except Exception as error:
            status_text.value = f"❌ Lỗi ghi dữ liệu Proxy: {error}"
            status_text.color = ft.Colors.RED_500
            status_text.update()

    # Trả về một Column chứa toàn bộ UI để Container nhận diện đúng cấu trúc của bạn
    return ft.Column([
        # ft.Row(
        #     [
        #         ft.IconButton(icon=ft.Icons.REFRESH, icon_color=ft.Colors.PRIMARY, on_click=lambda e: refresh_system(page))
        #     ],alignment=ft.MainAxisAlignment.START
        # ),
        ft.Text("Cấu hình Danh Sách Proxy", size=18, weight=ft.FontWeight.BOLD),
        txt_addr, txt_port, txt_user, txt_pwd,status_text,
        ft.ElevatedButton("Lưu Vào CSV", on_click=on_save_click, width=180, height=45),
        ft.Container(content=status_text, padding=10, bgcolor=ft.Colors.BLACK26, border_radius=8, width=450)
    ], spacing=10, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


# --- HÀM 2: SỬA LẠI LOGIC PROFILE ĐỂ TRẢ VỀ GIAO DIỆN (Giữ nguyên cấu trúc dưới) ---
def launch_chrome_profile(page: ft.Page = None):
    txt_profile_name = ft.TextField(label="Nhập tên Profile Chrome", value="Profile 1", width=300)
    status_text = ft.Text(value="Sẵn sàng", color=ft.Colors.GREY_400, size=13)

    # Hàm nội bộ kích hoạt khi bấm nút Mở Trình Duyệt
    def on_launch_click(e):
        try:
            profile_name = txt_profile_name.value.strip()
            if not profile_name:
                status_text.value = "❌ Vui lòng không bỏ trống tên Profile!"
                status_text.color = ft.Colors.RED_500
                status_text.update()
                return

            status_text.value = f"⏳ Đang khởi tạo dữ liệu cho {profile_name}..."
            status_text.color = ft.Colors.BLUE_500
            status_text.update()

            option = Options()
            option.binary_location = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
            
            chrome_data_dir = os.path.normpath(os.path.join(ROOT, "chrome_data"))
            
            option.add_argument(f'--user-data-dir={chrome_data_dir}')
            option.add_argument(f'--profile-directory={profile_name}')
            option.add_argument('--no-sandbox')  
            option.add_argument('--disable-dev-shm-usage')  
            option.add_argument('--remote-debugging-port=9222')  
            option.add_argument("--disable-blink-features=AutomationControlled")
            
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=option
            )
            
            status_text.value = f"🚀 Đang chạy {profile_name}. Trình duyệt đang mở..."
            status_text.color = ft.Colors.GREEN_600
            status_text.update()
            
            driver.get("https://whoer.net/fr")
            
        except Exception as error:
            status_text.value = f"❌ Lỗi khởi chạy Profile: {error}"
            status_text.color = ft.Colors.RED_500
            status_text.update()

    # Trả về một Column chứa toàn bộ UI để Container nhận diện đúng cấu trúc của bạn
    return ft.Column([
        ft.Text("Quản lý Profile Chrome", size=18, weight=ft.FontWeight.BOLD),
        txt_profile_name,
        ft.ElevatedButton("Mở Trình Duyệt",  on_click=on_launch_click, width=200, height=45),
        ft.Container(content=status_text, padding=10, bgcolor=ft.Colors.BLACK26, border_radius=8, width=450)
    ], spacing=15, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


# =========================================================================
#  GIỮ NGUYÊN XI TOÀN BỘ CẤU TRÚC PHÍA DƯỚI ĐÚNG NHƯ BẠN YÊU CẦU
# =========================================================================
def main(page: ft.Page):
    async def handle_move_to_random(e: ft.Event[ft.FloatingActionButton]):
        # random index, excluding the current one
        i = random.choice([i for i in range(tabs.length) if i != tabs.selected_index])

        await tabs.move_to(
            index=i,
            animation_curve=ft.AnimationCurve.FAST_OUT_SLOWIN,
            animation_duration=ft.Duration(seconds=3),
        )

    page.theme_mode = ft.ThemeMode.LIGHT

    tabs = ft.Tabs(
        length=6,
        selected_index=1,
        expand=True,
        content=ft.Column(
            expand=True,
            controls=[
                ft.TabBar(
                    tab_alignment=ft.TabAlignment.CENTER,
                    tabs=[
                        
                        ft.Tab(label=ft.Text("Quản lí Profile")),
                        ft.Tab(label=ft.Text("Profile Worker")),
                        ft.Tab(label=ft.Text("Cấu hình Proxy")),
                        ft.Tab(label=ft.Text("Dữ liệu Proxy")),
                        ft.Tab(label=ft.Text("Tuỳ chọn")),
                        ft.Tab(label=ft.Text("Thông tin dữ liệu"))
                    ],
                ),
                ft.TabBarView(
                    expand=True,
                    controls=[
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=launch_chrome_profile(), # Thêm cặp ngoặc () để hàm khởi tạo UI gọn gàng
                        ),
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=create_profile_threads() # Thêm cặp ngoặc () để hàm khởi tạo UI gọn gàng
                        ),
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=save_proxy_data(), # Thêm cặp ngoặc () để hàm khởi tạo UI gọn gàng
                        ),
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=proxy_table() # Thêm cặp ngoặc () để hàm khởi tạo UI gọn gàng
                        ),
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=remove_profile_data() # Thêm cặp ngoặc () để hàm kh
                        ),
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=data_directory_review() # Thêm cặp ngoặc () để hàm khởi tạo UI gọn gàng
                        )
                        
                    ],
                ),
            ],
        ),
    )
    page.title = "Proxy Metal - Quản lý Profile và Proxy"
    page.width = 100
    page.height = 200
    
    page.add(ft.SafeArea(expand=True, content=tabs))
    page.update()

if __name__ == "__main__":
    ft.app(target=main) # Chuyển thành ft.app để tương thích tốt nhất với Flet mới