import csv
import json
import os

from dotenv import load_dotenv
from openpyxl import load_workbook
from playwright.sync_api import Page, expect
import pytest

# 1)reading data from json file
def test_jsonHandling():
    with open("testData\\creds.json") as data:
        creds=json.load(data)
        print(creds)
        print(creds["username"])
        print(creds["password"])

# 2)reading data from csv file
def test_csvHandling():
    with open("testData\\TestData.csv") as data:
        data1=csv.DictReader(data)
        # print(data1)
        l1=[]
        for i in data1:
            l1.append(i)
        print(l1)
        print(l1[1]["username"])
        print(l1[1]["passwod"])

# 3)reading data from excel file
def test_readExcelData():
    workbook=load_workbook("testData\\Data.xlsx")
    sheet=workbook["Sheet1"]
    l1=[]
    for i in sheet.iter_rows(min_row=2,values_only=True):
        l1.append(i)
    print(l1)
# updating/adding/deleting data of excel:
# @pytest.mark.dh
def test_updateExcelData():
    workbook=load_workbook("testData\\Data.xlsx")
    sheet=workbook["Sheet1"]
    # updating cell in excel 
    sheet["A3"]="testuser2"
    # adding rows
    sheet.append(["user4","pwd4"])
    # delete rows
    sheet.delete_rows(3,1)
    # saving excel
    workbook.save("testData\\Data.xlsx")
    # print(sheet["A3"].value)

# 4)reading data from command line
# @pytest.mark.dh
def test_cl():
    # initially cred1_username value is null
    # set cred1_username variable value using command line - set cred1_username="user1"
    # now will get the value
    print(os.getenv("cred1_username"))
    print(os.getenv("cred1_pwd"))

# 5)reading data from .env file
@pytest.mark.dh
def test_readDotEnvFile():
    # every time changing the env file name  based on environment 
    # load_dotenv(".env.satge")
    # load_dotenv(".env.test")

    # create env variable and set it using command line with out updating file
    # name based on environment
    # set env=.env.stage&&pytest -m dh -s
    load_dotenv(os.getenv("env")) 
    print(os.getenv("usrname"))
    print(os.getenv("pwd"))
