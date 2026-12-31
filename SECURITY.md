# Security Policy

## Scope & Secrets Handling
- **No private keys in repository:** Never commit `.env` files, personal Gemini/OpenAI API keys, Firebase Admin service-account credentials, or OAuth client secrets.
- **Public Firebase Client Config:** The Firebase `apiKey` inside `build_app.py` is a standard public Web Client identifier; data access is restricted by Firebase Auth and `deskready-site/firestore.rules`.
- **BYOK Storage:** Optional AI keys entered by users are saved strictly in their local browser `localStorage` (`l1-academy-notes-gemini-key` / `l1-academy-ai-config`).

## Reporting a Vulnerability
If you discover a security vulnerability (such as an XSS issue in note sanitization or a Firestore rule bypass), please avoid opening a public issue with exploit details. Instead, contact the maintainer directly via GitHub or email at `hussainmustafa2001@gmail.com`.
