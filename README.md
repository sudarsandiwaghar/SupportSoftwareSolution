# Support Software Solutions (SSS) — Corporate Website

Official public company website for **Support Software Solutions (SSS)**, incepted in 2002 in Chennai, Tamil Nadu.

This is a lightweight Python Flask website using Jinja2 templates and structured Python content data.

---

## 1. Technology Architecture

- **Backend / Web Framework**: Python 3 (`Flask>=3.0.0,<4.0.0`, `Jinja2`)
- **Frontend / Styling**: Semantic HTML5, CSS3, Google Fonts (`Playfair Display` & `Inter` with system fallbacks), OpenStreetMap location embed
- **Database / CMS**: None required (public website driven by structured Python data files)
- **External Dependencies**: Zero database dependencies, zero React/Node.js build steps

---

## 2. Project Structure

```text
SSS Website/
├── app.py                   # Core Flask application, WSGI `application` alias, production-safe config
├── build_static.py          # Static HTML/asset generator for GitHub Pages (`docs/`)
├── requirements.txt         # Minimal Python dependencies (Flask)
├── test_website.py          # Automated verification suite (Flask + static build)
├── README.md                # Project documentation and deployment guide
├── .gitignore               # Clean git ignore configuration
├── docs/                    # Generated static site for GitHub Pages (index.html, industries/, static/, 404.html)
├── data/                    # Structured Python content files
│   ├── __init__.py          # Data package exports
│   ├── company.py           # Company profile, Who We Are, 10 planned services, contact info
│   └── industries.py        # 7 industry sectors, draft modules, and 38 verified client entries
├── static/
│   ├── css/
│   │   └── style.css        # Approved brand stylesheet (Navy, Gold, Warm White)
│   └── images/
│       └── logo.png         # Verified official SSS logo asset (20,065 bytes)
└── templates/
    ├── base.html            # Minimal header (brand left, Contact Us right) and corporate footer
    ├── index.html           # Landing page (Hero, Profile, Who We Are, Services, 7 Domain Cards, Contact & Map)
    ├── industry_detail.html # Reusable template for the 7 industry detail pages & sector clients
    └── 404.html             # Branded 404 page
```

---

## 3. Local Setup & Execution

### Prerequisites
- Python 3.10+ (tested locally on Python 3.11)

### Setup & Run

1. **Create and activate a virtual environment**:
   ```powershell
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run locally (production-safe mode, debug OFF by default)**:
   ```bash
   python app.py
   ```
   The site will be available at: **`http://127.0.0.1:5000/`**

   *(Optional local development debugging only)*:
   ```powershell
   $env:FLASK_DEBUG="true"; python app.py
   ```

---

## 4. Routes & Pages

| Route | View | Description |
| :--- | :--- | :--- |
| `/` | `index()` | Landing page: Company Profile, Who We Are, 10 Planned Services, Integrations, 7 Industry Cards, Contact Details & Registered Office Map |
| `/industries/manufacturing/` | `industry_detail('manufacturing')` | Industrial Manufacturing & Metals (20 clients) |
| `/industries/education/` | `industry_detail('education')` | Education & Institution Management (3 clients) |
| `/industries/healthcare/` | `industry_detail('healthcare')` | Healthcare & Hospital Management (2 clients) |
| `/industries/commercial/` | `industry_detail('commercial')` | Commercial Business & Accounting (6 clients) |
| `/industries/engineering/` | `industry_detail('engineering')` | Engineering & Technical Solutions (4 clients) |
| `/industries/jewellery/` | `industry_detail('jewellery')` | Jewellery & Gold Loan Management (2 clients) |
| `/industries/advertising/` | `industry_detail('advertising')` | Advertising & Media Management (1 client) |
| `/contact` | `contact_redirect()` | Redirects to `/#contact` on the landing page |

---

## 5. Automated Verification

Run the test suite:
```bash
python test_website.py
```
This verifies:
- All 38 client names and exact counts across the 7 industry pages (with no client list leaked onto `/` or across unrelated industry pages)
- Verbatim company profile, Who We Are copy, and all 10 planned services
- Landing page location map and contact confirmation notices
- Clean URL redirects (`/industries/<slug>` &rarr; `301` to `/industries/<slug>/`) and `404` page
- Static asset integrity (`logo.png` and `style.css` brand tokens)
- Production configuration (`app.debug` and `app.config["DEBUG"]` set to `False`, `application` WSGI alias exposed)
- Static site build integrity in `docs/` (relative links, all 7 industry pages, `404.html`, CSS, and logo)

---

## 6. Static Site Build for GitHub Pages (`docs/`)

Generate static HTML and assets from the Python/Flask source:
```bash
python build_static.py
```

Preview the generated static output locally:
```bash
python -m http.server 8000 --directory docs
```
Then open **`http://127.0.0.1:8000/`**.

### GitHub Pages Repository Requirement
- **Free GitHub Plan**: Requires a **public** repository to publish via GitHub Pages (supports free custom domains and HTTPS).
- **Private Repository**: Publishing GitHub Pages from a private repository requires **GitHub Pro**, **GitHub Team**, or **GitHub Enterprise**.

---

## 7. Deploying to PythonAnywhere & Connecting `supportsoftwaresolutions.in`

### Plan Requirement
- **Beginner (Free) plan (`$0`)**: Supports hosting only on `<username>.pythonanywhere.com`. It does **not** support custom domains.
- **Developer plan (`$10/month`)** *(or Custom plan starting at `$10/month`)*: Required for hosting 1 web app on a custom domain (`www.supportsoftwaresolutions.in`) with HTTPS.

### Step A: Deploy on PythonAnywhere (Temporary URL First)
1. Upload the project folder (excluding `.venv` and `__pycache__`) to `/home/<username>/sss-website` on PythonAnywhere (via Git clone or Files upload).
2. Open a PythonAnywhere **Bash** console and create a virtualenv matching your web app's Python version (e.g., Python 3.11):
   ```bash
   cd ~/sss-website
   python3.11 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python test_website.py
   ```
3. In the PythonAnywhere **Web** tab, click **Add a new web app**:
   - Choose **Manual configuration** (not "Flask" quickstart, which overwrites `app.py`) and select **Python 3.11**.
   - Under **Virtualenv**, enter `/home/<username>/sss-website/.venv`.
   - Open the **WSGI configuration file** (`/var/www/<username>_pythonanywhere_com_wsgi.py`), replace its contents with:
     ```python
     import sys

     project_home = '/home/<username>/sss-website'
     if project_home not in sys.path:
         sys.path.insert(0, project_home)

     from app import application
     ```
   - Under **Static files**, add:
     - **URL**: `/static/`
     - **Directory**: `/home/<username>/sss-website/static`
4. Click **Reload** and verify all routes and static assets on `https://<username>.pythonanywhere.com/`.

### Step B: Connect GoDaddy Domain (`supportsoftwaresolutions.in`)
1. Upgrade/configure the PythonAnywhere web app domain to `www.supportsoftwaresolutions.in` in the **Web** tab.
2. Copy the exact **CNAME target** shown by PythonAnywhere (format: `webapp-XXXXXX.pythonanywhere.com`).
3. In **GoDaddy DNS Management** for `supportsoftwaresolutions.in` *(leave all existing `MX`, `TXT`, and email-related records untouched, and do not change nameservers)*:
   - Add or update the `www` record:
     - **Type**: `CNAME`
     - **Name**: `www`
     - **Value**: exact `webapp-XXXXXX.pythonanywhere.com` value provided by PythonAnywhere
   - Under GoDaddy **Domain Forwarding** (for the naked/root domain `supportsoftwaresolutions.in`):
     - Forward `supportsoftwaresolutions.in` to `https://www.supportsoftwaresolutions.in` using **Permanent (301)** redirect. *(Note: standard DNS does not support CNAME records on the root domain `@`.)*
4. Wait for DNS propagation, then in the PythonAnywhere **Web** tab enable an **Auto-renewing Let's Encrypt HTTPS certificate** and turn on **Force HTTPS**.

---

## 8. Content Status & Disclaimers

- **Corporate Email (`info@supportsoftware.co.in`)**: Marked as *"Awaiting company confirmation"* without active `mailto:` links.
- **Phone Number**: Marked as *"Awaiting company confirmation (Historical lines pending verification)"*.
- **Contact Form**: Interactive on-page draft inquiry assistant; does not transmit automated emails.
- **Client Records**: All 38 entries appear strictly on their respective domain detail pages (`/industries/<slug>/`). `Medfin Industries` carries a *"Pending Company Confirmation"* badge.
