# Gmail to Calendar Automation Agent

A robust Python-based automation tool that monitors your Gmail inbox for specific incoming messages and automatically schedules them in your Google Calendar.

## Overview

This agent simplifies personal information management by reducing manual data entry. It processes unread emails, parses their content, and utilizes the Google Calendar API to ensure your schedule is always up-to-date.

## Key Features

- **Automated Processing:** Scans for unread messages containing specific keywords (e.g., "school", "event").
- **Secure Authentication:** Implements OAuth 2.0 to ensure your account credentials remain secure.
- **Robust Parsing:** Decodes email content to extract relevant information, ignoring non-essential data.
- **Extensible Architecture:** Designed with modular functions, making it easy to adapt or extend.

## Prerequisites

- **Python 3.10** or higher.
- A **Google Cloud Platform** account.
- **pip** (Python package installer).

## Setup Instructions

### 1. Google Cloud Configuration

1. Navigate to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project.
3. Enable the **Gmail API** and **Google Calendar API**.
4. Configure the **OAuth consent screen** as an "External" application.
5. Create **OAuth 2.0 Client ID** credentials (select "Desktop App" as the application type).
6. Download the generated JSON file and save it in the project root as `credentials.json`.

### 2. Installation

Clone the repository and install the required dependencies:

```bash
git clone [https://github.com/your-username/repo-name.git](https://github.com/your-username/repo-name.git)
cd repo-name
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
3. Execution
Run the script. Upon the first execution, a browser window will open to request permission to access your Google account:

Bash
python assistant_email.py
Security Best Practices
Credential Protection: This repository includes a .gitignore file to prevent the inclusion of private files in public version control.

Privacy: credentials.json and token.json contain sensitive access tokens. Never share these files or upload them to a public repository.

License
This project is licensed under the MIT License.

Contributions
Contributions are welcome. Please fork this repository and submit a pull request with any enhancements or bug fixes.
```
