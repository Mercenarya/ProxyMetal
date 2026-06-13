import pandas as pd
import time
import numpy as np
import os,sys
import random

CURRENT = os.path.abspath(os.path.dirname(__file__))
ROOT = os.path.join(CURRENT, '..')
sys.path.append(ROOT)

# review directory structure for proxy data
def generate_proxy_data_directory(proxy_directory:str):
    try:
        
        if os.path.exists(proxy_directory):
            print(f"Proxy {proxy_directory} already exists.")
            result_data = os.path.join(proxy_directory,"proxy_data.csv")
            return result_data
        
        else:
            os.mkdir(proxy_directory)
            print(f"Proxy {proxy_directory} created successfully.")
            time.sleep(1)
            with open(os.path.join(proxy_directory,"proxy_data.csv"), 'w') as file:
                file.write("addr,port,username,password\n")
                print(f"Proxy Data CSV created successfully at {proxy_directory}.")
                time.sleep(1)
        result_data = os.path.join(proxy_directory,"proxy_data.csv")
        return result_data
    
    except Exception as error:
        print(f"Error Generating Proxy Data: {error}")
        return None
    
    
# tính năng - lấy dữ liệu proxy ngẫu nhiên
def random_proxy_data(filename:str):
    try:
        if os.path.exists(filename):
            df = pd.read_csv(filename)
            random_data = df.sample()
            addr = random_data.iloc[0]
            port = random_data.iloc[0]
            username = random_data.iloc[0]
            password = random_data.iloc[0]
            return addr,port,username,password
        else:
            return f'Không tìm thấy đường đẫn dữ liệu danh sách Proxy'
        
    except Exception as error:
        return {
            'error':str(error)
        }


# set up proxy data list
def input_proxy(proxy_directory:str):
    try:
        number  = int(input("Enter the number of proxies you want to input: "))
        proxy_data_list = []
        for i in range(number):
            print(f"Input Proxy {i+1}:")
            addr = input("Enter Proxy Address: ")
            port = input("Enter Proxy Port: ")
            username = input("Enter Proxy Username: ")
            password = input("Enter Proxy Password: ")
            
            proxy_data = {
                "addr": addr,
                "port": port,
                "username": username,
                "password": password
            }
            
            proxy_data_list.append(proxy_data)
        
        frame = {
            "addr": [x.get('addr') for x in proxy_data_list],
            "port": [x.get('port') for x in proxy_data_list],
            "username": [x.get('username') for x in proxy_data_list],
            "password": [x.get('password') for x in proxy_data_list]
        }
        df = pd.DataFrame(frame)    
        df.to_csv(proxy_directory, index=False)
        return f'{number} Proxies Inputted Successfully at {proxy_directory}.'
        
    except Exception as error:
        print(f"Error Inputting Proxy Data: {error}")
        # return None
    
if __name__ == "__main__":
    proxy_directory = os.path.join(ROOT,"proxy_data")
    data_csv = generate_proxy_data_directory(proxy_directory)
    addr,port,username,password = random_proxy_data(data_csv)
    print({
        "addr":addr,
        "port":port,
        "username":username,
        "password":password
    })
#     print(data_csv)
#     time.sleep(2)
#     print(input_proxy(data_csv))
