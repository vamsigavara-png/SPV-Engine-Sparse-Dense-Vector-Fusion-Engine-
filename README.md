# SPV Engine (Sparse + Dense Vector Fusion Engine)

SPV Engine is a Streamlit-hosted document research workspace. It combines sparse keyword retrieval with dense semantic retrieval, then grounds answers in the uploaded sources.

## Features

- Upload PDF, TXT, and Markdown files
- Hybrid search, source citations, and page-level inspection
- A local demo workspace with a built-in SPV guide
- Email OTP sign-in for regular users
- Firebase email/password sign-in for the administrator
- Admin-only audit panel and EmailJS configuration
- Firebase workspace storage and Firestore security rules

## Three-minute demo

The sign-in page offers one demo session per browser profile. It lasts three minutes; refreshing the page resumes the remaining time instead of restarting it. At the end, the demo workspace is cleared and email sign-in is required. The demo stays in browser storage and never receives admin access.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Firebase and hosted setup

The Streamlit entry point reads Firebase web configuration from Streamlit Secrets and passes it into the app. In Firebase Console:

1. Enable Email/Password and Anonymous authentication.
2. Create the administrator user `vamsigavara@gmail.com` with a password.
3. Create the Cloud Firestore database in the region you choose.
4. Publish [firestore.rules](firestore.rules) to Firestore → Rules.

Add the Firebase web configuration to Streamlit Community Cloud → App settings → Secrets:

```toml
[firebase]
apiKey = "YOUR_FIREBASE_WEB_API_KEY"
authDomain = "YOUR_FIREBASE_AUTH_DOMAIN"
projectId = "YOUR_FIREBASE_PROJECT_ID"
appId = "YOUR_FIREBASE_APP_ID"
```

Enter the admin email and Firebase password in SPV Engine. Configure the EmailJS Service ID, Template ID, and Public Key inside **System Audit → Email Delivery Configuration**.

## Privacy and limitations

The demo session uses local browser storage and is not server-enforced; clearing browser storage can start a new demo. Signed-in usage can create login audit records containing email, browser/device details, IP address, and approximate location. Tell users about audit collection before enabling public use.

The Firebase Email/Password account authenticates the administrator. Regular users use the app's email OTP flow. Firestore rules restrict audit-log reads and admin settings to authenticated admin accounts.
