from selenium import webdriver
import selenium
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
import unittest, time, re,os, sys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.proxy import *
import random

CURRENT = os.path.abspath(os.path.dirname(__file__))
ROOT = os.path.join(CURRENT, '..')
sys.path.append(ROOT)

from utils.browser_spawn import RegProxy, proxy_registration
from utils.proxy_processor import random_proxy_data,generate_proxy_data_directory


def generate_chrome_data(profile_directory:str):
    try:
        
        if os.path.exists(profile_directory):
            print(f"Profile {profile_directory} already exists.")
            return None
        else:
            os.makedirs(profile_directory)
            print(f"Profile {profile_directory} created successfully.")
        return profile_directory
    
    except Exception as error:
        print(f"Error Generating Profile Data: {error}")
        return None



'''Profile Registration Function (chrome)'''
def generate_profile_data(profile_name:str,private_prf:str,proxy_permission:str):
    try:
        option = Options()
        # set directory for profile data
        # option.add_argument(r'--user-data-dir=/Users/kyles/opt/anaconda3/PythonScripts/Chrome')

        # chrome directory for profile data
        # chrome_data_dir = r'C:\Users\Administrator\AppData\Local\Google\Chrome\User Data\Default'
        
        if proxy_permission == 'NO':
            chrome_data_dir = os.path.join(ROOT,"chrome_data")
            completed_directory = os.path.join(chrome_data_dir,private_prf)
            exc_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
            port = random.randint(1000,3000)
            # create profile directory if it doesn't exist
            option.add_argument(f'--user-data-dir={completed_directory}')
            option.add_argument(f'--profile-directory={profile_name}')
            time.sleep(2)
            print(f"generate new chrome data directory ...")
            time.sleep(1)
            print(generate_chrome_data(completed_directory))
            time.sleep(2)
            print(f"Generating Profile Data for {profile_name}...")
            # cease errors during profile generation
            option.add_argument('--no-sandbox')  # Vượt qua hàng rào bảo mật hệ điều hành (Rất cần cho quyền Admin/Linux)
            option.add_argument('--disable-dev-shm-usage')  # Sử dụng bộ nhớ thay vì phân vùng chia sẻ (Tránh tràn bộ nhớ gây crash)
            option.add_argument(f'--remote-debugging-port={port}')  # Chỉ định cổng cố định cho DevTools
            option.add_argument("--disable-blink-features=AutomationControlled")
            option.add_argument("--disable-gpu")
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                # executable_path=exc_path,
                options=option
            )
            driver.get("https://whoer.net/fr")
        
        # nếu như người dùng lựa chọn tích hợp proxy
    
        if proxy_permission == 'YES':
            # đường dẫn tới danh sách proxy
            proxy_directory = os.path.join(ROOT,"proxy_data")
            
            data_proxy_csv = generate_proxy_data_directory(proxy_directory)
            addr,port,username,password = random_proxy_data(data_proxy_csv)
            proxy_data_link = f"{addr}:{port}"
            

            # tiến hành cấu hình profile
            chrome_data_dir = os.path.join(ROOT,"chrome_data")
            completed_directory = os.path.join(chrome_data_dir,private_prf)
            exc_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
            port_random = random.randint(1000,3000)
            # create profile directory if it doesn't exist
            option.add_argument(f'--user-data-dir={completed_directory}')
            option.add_argument(f'--profile-directory={profile_name}')
            option.add_argument(f"--proxy-server={proxy_data_link}")
            time.sleep(2)
            print(f"generate new chrome data directory ...")
            time.sleep(1)
            print(generate_chrome_data(completed_directory))
            time.sleep(2)
            print(f"Generating Profile Data for {profile_name}...")
            # cease errors during profile generation
            option.add_argument('--no-sandbox')  # Vượt qua hàng rào bảo mật hệ điều hành (Rất cần cho quyền Admin/Linux)
            option.add_argument('--disable-dev-shm-usage')  # Sử dụng bộ nhớ thay vì phân vùng chia sẻ (Tránh tràn bộ nhớ gây crash)
            option.add_argument(f'--remote-debugging-port={port_random}')  # Chỉ định cổng cố định cho DevTools
            option.add_argument("--disable-blink-features=AutomationControlled")
            option.add_argument("--disable-gpu")
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                # executable_path=exc_path,
                options=option
            )
            driver.get("https://whoer.net/fr")
        
    except selenium.common.exceptions.NoSuchElementException as error:
        print(f"Error Generating Profile Data (Driver): {error}")
        return None
    except Exception as error:
        print(f"Error Generating Profile Data: {error}")
        return None
    
def remove_profile_data(profile_name:str):
    profile_path = os.path.join(ROOT,"chrome_data",profile_name)
    try:
        if os.path.exists(profile_path):
            os.rmdir(profile_path)
            print(f"Profile {profile_name} removed successfully.")
        else:
            print(f"Profile {profile_name} does not exist.")
    
    except Exception as error:
        print(f"Error Removing Profile Data: {error}")
        return None    

# if __name__ == "__main__":
#     generate_profile_data("Profile 1")