import os
import json
import gspread
import pandas as pd
from oauth2client.service_account import ServiceAccountCredentials

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

# Works both locally and on HuggingFace
if "GOOGLE_CREDENTIALS" in os.environ:
    creds_dict = json.loads(os.environ["GOOGLE_CREDENTIALS"])
    creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
else:
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json",
        scope
    )

client = gspread.authorize(creds)

SPREADSHEET_NAME = "Skylark Operations DB"


def get_sheet(tab_name):
    sheet = client.open(SPREADSHEET_NAME).worksheet(tab_name)
    data = sheet.get_all_records()
    return pd.DataFrame(data)


def update_cell(tab_name, row, col, value):
    sheet = client.open(SPREADSHEET_NAME).worksheet(tab_name)
    sheet.update_cell(row, col, value)
