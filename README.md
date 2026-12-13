# Multi-Document Hybrid RAG Research Assistant

A single-page browser prototype for researching across multiple PDF documents. The complete interface and application logic are in [index.html](index.html).

## What is included

- PDF text extraction and page-level source citations
- A sample research workspace and document question-answering flow
- Hybrid retrieval, ranking, source highlighting, and chat history
- Optional Firebase-backed workspace persistence with browser storage fallback
- Optional EmailJS or SMTP-webhook OTP delivery and an administrator panel

The benchmark values and sample corpus displayed in the interface are demonstration content; they are not independently verified results.

## Run it

Serve the repository over HTTP, then open the local page. For example, from the repository root:

```powershell
python -m http.server 8000
```

Open http://localhost:8000. The page loads Tailwind, fonts, PDF.js, EmailJS, Lucide, and Firebase modules from public CDNs, so an internet connection is needed.

GitHub Pages can also serve the root `index.html` as a static demo.

## Configuration

- Firebase configuration is read from the hosting runtime globals `__firebase_config`, `__app_id`, and optionally `__initial_auth_token`. Without Firebase configuration, the app falls back to browser local storage.
- OTP email delivery needs EmailJS service/template/public-key settings or a configured SMTP webhook.
- The Gemini API key in the source is blank. Grounded Gemini responses will not work until a backend is configured. Do not put a private API key in this public HTML; proxy model requests through a server you control.

## Demo and privacy limitations

This is a front-end prototype, not production authentication. The source currently contains hard-coded demo sign-in shortcuts and client-side OTP verification; neither is secure access control. Admin roles and database access must be enforced by trusted server-side code and Firestore security rules before using real accounts or documents.

When Firebase is configured, the page writes uploaded-document/chat workspace data to Firestore and creates login audit records. The audit path also calls ipapi.co to obtain an IP address and approximate location, then records those details with the account email/name and browser/device summary. Users should be clearly informed before this is enabled; remove or replace this collection with an explicit, appropriate consent flow before public or real-user use.

Use only synthetic or public sample documents in this demo.