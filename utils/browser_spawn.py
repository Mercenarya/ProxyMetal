from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
import unittest, time, re
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.proxy import *

'''proxy class to store proxy information and
return it in a format that can be used by the selenium webdriver'''

class RegProxy:
    def __init__(self,addr,port,username,password):
        self.addr = addr
        self.port = port
        self.username = username
        self.password = password
    
    
    def get_proxy_info(self):
        return f'''
        Proxy Address: {self.addr}\n
        Proxy Port: {self.port}\n
        Proxy Username: {self.username}\n
        Proxy Password: {self.password}\n'''
    
    
    def get_info_dict(self):
        return {
            "proxy":{
                'http': f'http://{self.username}:{self.password}@{self.addr}:{self.port}',
                'https': f'https://{self.username}:{self.password}@{self.addr}:{self.port}'
            }
        }



'''Proxy Registration Function'''
def proxy_registration(data:dict):
    proxy = RegProxy(
        addr=data['addr'],
        port=data['port'],
        username=data['username'],
        password=data['password']
    )
    
    data_link = f"{data['addr']}:{data['port']}"
    
    options = Options()
    # options.add_argument("--headless=new")
    options.add_argument(f"--proxy-server={data_link}")
    
    driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options

    )

    driver.get("https://whoer.net/fr")
    time.sleep(5)
    print(proxy.get_proxy_info())
    driver.quit()
    
# def input_proxy():
#     addr = input("Enter Proxy Address: ")
#     port = input("Enter Proxy Port: ")
#     username = input("Enter Proxy Username: ")
#     password = input("Enter Proxy Password: ")
    
#     proxy_data = {
#         "addr": addr,
#         "port": port,
#         "username": username,
#         "password": password
#     }
    
#     proxy_registration(proxy_data)
#     return 'Proxy Registration Complete!'
    

# if __name__ == "__main__":
#     print(input_proxy())
    