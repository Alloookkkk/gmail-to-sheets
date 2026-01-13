import base64
from bs4 import BeautifulSoup

def parse_email(message):
    headers = message["payload"]["headers"]
    header_dict = {h["name"]: h["value"] for h in headers}

    body = ""

    if "parts" in message["payload"]:
        for part in message["payload"]["parts"]:
            if part["mimeType"] == "text/plain":
                body = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
            elif part["mimeType"] == "text/html":
                html = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
                body = BeautifulSoup(html, "html.parser").get_text()

    return [
        header_dict.get("From", ""),
        header_dict.get("Subject", ""),
        header_dict.get("Date", ""),
        body.strip()
    ]
def extract_email_body(message):
    body = ""

    if "parts" in message["payload"]:
        for part in message["payload"]["parts"]:
            if part["mimeType"] == "text/plain":
                body = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
            elif part["mimeType"] == "text/html":
                html = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
                body = BeautifulSoup(html, "html.parser").get_text()
    else:
        body = base64.urlsafe_b64decode(
            message["payload"]["body"]["data"]
        ).decode("utf-8", errors="ignore")

    return body.strip() 