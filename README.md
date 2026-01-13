# Gmail to Google Sheets Automation

**Author:** Alok Yadav

---

## 📖 Project Overview

This project is a Python automation system that reads **unread emails from a Gmail inbox** and logs them into a **Google Sheet**. Each qualifying email is stored as a new row with sender, subject, date, and content.

The system uses **Gmail API** and **Google Sheets API** with **OAuth 2.0 authentication** and ensures:

* No duplicate emails are added
* Only new/unread emails are processed
* Emails are marked as read after processing

---

## 🎯 Objective

To automatically sync unread Gmail emails into Google Sheets with the following columns:

| Column  | Description             |
| ------- | ----------------------- |
| From    | Sender email address    |
| Subject | Email subject           |
| Date    | Date & time received    |
| Content | Email body (plain text) |

---

## 🏗️ High-Level Architecture

```
Gmail Inbox (Unread Emails)
        ↓
Gmail API (OAuth 2.0)
        ↓
Email Parser (From, Subject, Date, Body)
        ↓
Duplicate Check (Message ID State)
        ↓
Google Sheets API → Append Row
```

---

## 📂 Project Structure

```
gmail-to-sheets/
│
├── src/
│   ├── main.py
│   ├── gmail_service.py
│   ├── sheets_service.py
│   ├── email_parser.py
│   └── config.py
│
├── credentials/
│   └── credentials.json   (DO NOT COMMIT)
│
├── proof/
│   ├── inbox.png
│   ├── sheet.png
│   └── oauth.png
│
├── requirements.txt
└── processed_emails.txt
```

---

## ⚙️ Setup Instructions

### 1️⃣ Prerequisites

* Python 3.10+
* Google account

### 2️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd gmail-to-sheets
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Google Cloud Configuration

1. Create a Google Cloud project
2. Enable:

   * Gmail API
   * Google Sheets API
3. Configure OAuth Consent Screen (External)
4. Add your Gmail ID as a **Test User**
5. Create **OAuth Client ID (Desktop App)**
6. Download `credentials.json` and place it in:

```
credentials/credentials.json
```

---

## 🔐 OAuth Flow Used

This project uses **OAuth 2.0 (Installed App flow)**:

1. User runs the script
2. Browser opens for Google login
3. User grants Gmail & Sheets permissions
4. Access token is stored locally and reused

OAuth is required because Gmail API does not allow service accounts for personal inbox access.

---

## 🔁 Duplicate Prevention Logic

* Each Gmail email has a **unique message ID**
* After processing, message IDs are saved in `processed_emails.txt`
* On every run, the script checks this file
* Already processed IDs are skipped

This ensures **no duplicate rows** are ever added.

---

## 💾 State Persistence Method

**State is stored locally in `processed_emails.txt`**.

### Why this approach?

* Lightweight and simple
* No database required
* Gmail message IDs are unique and reliable
* Easy to explain and debug

---

## ▶️ How to Run

Ensure you have unread emails in your Gmail inbox.

```bash
python src/main.py
```

### What happens:

* Unread emails are fetched
* Data is appended to Google Sheets
* Emails are marked as read
* Script exits automatically

Re-running the script will only process **new unread emails**.

---

## 🧪 Proof of Execution

Screenshots included in `/proof` folder:

1. Gmail inbox with unread emails
2. Google Sheet populated by script
3. OAuth consent screen

A short 2–3 minute screen-recorded video explains:

* Project flow
* Gmail → Sheets data movement
* Duplicate prevention
* Re-running behavior

---

## 🚧 Challenges Faced

**Challenge:** Parsing HTML email content correctly.

**Solution:** Used BeautifulSoup to convert HTML emails into clean plain text before saving.

---

## ⚠️ Limitations

* Works only with Gmail
* Requires manual execution
* Large inboxes may need pagination

---

## ⭐ Optional Improvements

* Subject-based filtering (e.g., only invoices)
* Process emails from last 24 hours
* Exclude no-reply emails
* Add email labels column
* Dockerize the project

---

## 🔄 Post-Submission Modification Readiness

The codebase is modular and can easily handle change requests such as:

* Adding new columns
* Filtering emails
* Time-based email processing

---

## ✅ Conclusion

This project demonstrates practical use of Google APIs, OAuth authentication, automation logic, and clean Python structure while ensuring security and data integrity.

---

**Author:** Alok Yadav
