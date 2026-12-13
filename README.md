# SPV Engine (Sparse + Dense Vector Fusion Engine)

A Streamlit-hosted research assistant prototype that combines sparse lexical search and dense vector retrieval across multiple PDF documents. The complete interface and application logic are in [index.html](index.html); [app.py](app.py) serves that interface through Streamlit.

## What is included

- PDF text extraction and page-level source citations
- A sample research workspace and document question-answering flow
- Hybrid retrieval, ranking, source highlighting, and chat history
- Optional Firebase-backed workspace persistence with browser storage fallback
- Optional EmailJS or SMTP-webhook OTP delivery and an administrator panel

The benchmark values and sample corpus displayed in the interface are demonstration content; they are not independently verified results.

## Run with Streamlit

Install the project requirements and launch the Streamlit entry point:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit embeds the existing `index.html` interface in the app.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create an app from this repository.
3. Select branch `main` and main file path `app.py`.
4. Deploy. Streamlit will provide the hosted `streamlit.app` URL.

## Public demo

The Streamlit page includes an **Open Local Demo** option. It opens the bundled sample workspace without email sign-in or cloud persistence; its demo session is not granted administrator access.

## Configuration

- Firebase configuration is read from the hosting runtime globals `__firebase_config`, `__app_id`, and optionally `__initial_auth_token`. Without Firebase configuration, the app falls back to browser local storage.
- OTP email delivery needs EmailJS service/template/public-key settings or a configured SMTP webhook.
- The Gemini API key in the source is blank. Grounded Gemini responses will not work until a backend is configured. Do not put a private API key in this public HTML; proxy model requests through a server you control.

## Demo and privacy limitations

This is a front-end prototype, not production authentication. The source currently contains hard-coded demo sign-in shortcuts and client-side OTP verification; neither is secure access control. Admin roles and database access must be enforced by trusted server-side code and Firestore security rules before using real accounts or documents.

When Firebase is configured, the page writes uploaded-document/chat workspace data to Firestore and creates login audit records. The audit path also calls ipapi.co to obtain an IP address and approximate location, then records those details with the account email/name and browser/device summary. Users should be clearly informed before this is enabled; remove or replace this collection with an explicit, appropriate consent flow before public or real-user use.

Use only synthetic or public sample documents in this demo.

## Admin access and hosted settings

Only `vamsigavara@gmail.com` is allowlisted for the System Audit panel after email OTP verification. Public demo sign-in and the legacy master-key shortcut are removed. The panel stores and reads login audit records through Firebase Firestore.

Add the following under **Streamlit Community Cloud → App settings → Secrets** to enable OTP delivery and hosted audit storage. Firebase Authentication and Firestore must also be enabled for that Firebase project.

```toml
[firebase]
apiKey = "YOUR_FIREBASE_WEB_API_KEY"
authDomain = "YOUR_FIREBASE_AUTH_DOMAIN"
projectId = "YOUR_FIREBASE_PROJECT_ID"
appId = "YOUR_FIREBASE_APP_ID"

[emailjs]
service_id = "YOUR_EMAILJS_SERVICE_ID"
template_id = "YOUR_EMAILJS_TEMPLATE_ID"
public_key = "YOUR_EMAILJS_PUBLIC_KEY"
```

Without these settings, the app cannot send sign-in codes or persist audit records. Keep private credentials in Streamlit Secrets rather than committing them to GitHub.
