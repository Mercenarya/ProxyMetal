from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
import unittest, time, re
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.proxy import *
import threading
import os, sys


CURRENT = os.path.abspath(os.path.dirname(__file__))
ROOT = os.path.join(CURRENT, '..')
sys.path.append(ROOT)
from utils.profile_regis import generate_profile_data
from utils.profile_regis import remove_profile_data


def temp_func():
    print("This is a temporary function for testing threads.")

def create_thread(target_function, args=()):

    thread = threading.Thread(target=target_function, args=args)
    thread.start()
    if not thread.is_alive():
        print(f"Thread {thread.name} has finished execution.")
        
    return thread

def loops_threads(number, target_function, profile, delay=5):
    
    for _ in range(number):
        specific_args = f"{profile} {_}"
        specific_dir = f"{profile}_{_}_data"
        create_thread(target_function, args=(specific_args, specific_dir))
        time.sleep(delay)
    # chrome_data_dir = os.path.join(ROOT,"chrome_data")
    # remove_profile_data(chrome_data_dir)
    
    
        
        
if __name__ == "__main__":
    # Example usage
    loops_threads(3,generate_profile_data, profile="Profile", delay=1)
    chrome_data_dir = os.path.join(ROOT,"chrome_data")
    # remove_profile_data(chrome_data_dir)
    
        