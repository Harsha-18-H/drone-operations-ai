import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Google API scopes
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

# Load credentials
creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials.json",
    scope
)

# Authorize client
client = gspread.authorize(creds)

# IMPORTANT: use the EXACT spreadsheet name
spreadsheet = client.open("Skylark Operations DB")

# Open a worksheet (tab)
sheet = spreadsheet.worksheet("pilot_roster")

# Fetch data
data = sheet.get_all_records()

print("Connection successful!")
print(data)
