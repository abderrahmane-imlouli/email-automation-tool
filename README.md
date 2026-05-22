## Email Automation Tool

A simple and efficient Python-based email automation system that allows sending bulk emails to multiple recipients using SMTP (Gmail). The tool reads email addresses from a file and sends personalized messages automatically with secure authentication using environment variables.

This project is designed for clubs, small organizations, and developers who need a lightweight email distribution system without using third-party email marketing services.

---

## Key Features

-  Load recipients from a text file
-  Send bulk emails via Gmail SMTP
-  Secure authentication using environment variables (.env)
-  Built-in delay to avoid spam detection
-  Simple and clean Python implementation
-  Easy to customize message content

---

## Use Cases

- announcements
- Event invitations
- Student or member communication
- Small-scale email campaigns
....

---
## Gmail App Password Setup

This project requires a Gmail App Password instead of your regular password.

Google no longer allows direct login using normal passwords for SMTP.

### Steps:

1. Go to Google Account Security:
   https://myaccount.google.com/security

2. Enable **2-Step Verification**

3. Then open:
   https://myaccount.google.com/apppasswords

4. Generate a new App Password:
   - Select App: Mail
   - Select Device: Other (Custom name)
   - Copy the 16-character password

5. Add it to your `.env` file:

EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_16_character_app_password

---

## Important

- Do NOT use your normal Gmail password
- Do NOT share your App Password
- Keep `.env` file private and excluded from GitHub


##  Disclaimer

This tool is for educational purposes only. Users must comply with Gmail's sending policies and avoid spam usage.