from gmail_service import get_gmail_service
from email_parser import parse_email
from sheets_service import append_to_sheet
from config import SCOPES, SPREADSHEET_ID, SHEET_NAME, STATE_FILE

# Get Gmail service
gmail_service = get_gmail_service(SCOPES)

# Load processed email IDs
processed_ids = set()
try:
    with open(STATE_FILE, "r") as f:
        processed_ids = set(f.read().splitlines())
except FileNotFoundError:
    pass

# Fetch unread emails
results = gmail_service.users().messages().list(
    userId="me",
    labelIds=["INBOX", "UNREAD"]
).execute()

messages = results.get("messages", [])

for msg in messages:
    if msg["id"] in processed_ids:
        continue

    message = gmail_service.users().messages().get(
        userId="me",
        id=msg["id"],
        format="full"
    ).execute()

    row = parse_email(message)

    append_to_sheet(
        gmail_service._http.credentials,
        SPREADSHEET_ID,
        SHEET_NAME,
        row
    )

    # Mark email as read
    gmail_service.users().messages().modify(
        userId="me",
        id=msg["id"],
        body={"removeLabelIds": ["UNREAD"]}
    ).execute()

    processed_ids.add(msg["id"])

# Save state
with open(STATE_FILE, "w") as f:
    f.write("\n".join(processed_ids))
