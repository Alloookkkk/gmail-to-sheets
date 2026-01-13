from googleapiclient.discovery import build

def append_to_sheet(credentials, spreadsheet_id, sheet_name, row):
    service = build("sheets", "v4", credentials=credentials)

    service.spreadsheets().values().append(
        spreadsheetId=spreadsheet_id,
        range=sheet_name,
        valueInputOption="RAW",
        body={"values": [row]}
    ).execute()
    print("Row appended to sheet.") 