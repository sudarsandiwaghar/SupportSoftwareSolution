"""
Automated Verification Suite for Support Software Solutions Public Website.
Tests all routes, status codes, required text, links, and asset serving.
"""

import sys
from pathlib import Path
from app import app, application
from build_static import build_static_site
from data.company import COMPANY
from data.industries import INDUSTRIES, INDUSTRIES_BY_SLUG, TOTAL_VERIFIED_CLIENTS


def run_tests():
    print("=" * 70)
    print("SUPPORT SOFTWARE SOLUTIONS — FLASK WEBSITE TEST SUITE")
    print("=" * 70)

    client = app.test_client()
    passed = 0
    total = 0

    def assert_test(condition, description):
        nonlocal passed, total
        total += 1
        if condition:
            print(f"  [PASS] {description}")
            passed += 1
        else:
            print(f"  [FAIL] {description}")
            raise AssertionError(f"Test failed: {description}")

    # 1. Verification of Data Structures
    print("\n[Phase 1] Verifying Data & Client Counts:")
    assert_test(TOTAL_VERIFIED_CLIENTS == 38, "Total verified clients equals 38")
    assert_test(len(INDUSTRIES) == 7, "Exactly 7 industry categories defined")

    expected_counts = {
        "manufacturing": 20,
        "education": 3,
        "healthcare": 2,
        "commercial": 6,
        "engineering": 4,
        "jewellery": 2,
        "advertising": 1,
    }
    for slug, count in expected_counts.items():
        ind = INDUSTRIES_BY_SLUG[slug]
        assert_test(
            ind["clients_count"] == count and len(ind["clients"]) == count,
            f"Category '{ind['title']}' ({slug}) has exactly {count} client entries",
        )

    # 2. Main Landing Page Route (/)
    print("\n[Phase 2] Verifying Main Landing Page (/):")
    res = client.get("/")
    assert_test(res.status_code == 200, "GET / returns HTTP 200 OK")
    raw_body = res.data.decode("utf-8")
    import html
    body = html.unescape(raw_body)

    assert_test("Support Software Solutions" in body, "Company name present in body")
    assert_test("Incepted in 2002" in body, "Inception year (2002) present")
    assert_test(COMPANY["profile"]["summary"] in body, "Verbatim company profile summary present")
    assert_test(COMPANY["profile"]["history"] in body, "Verbatim company profile history present")
    for para in COMPANY["who_we_are"]:
        assert_test(para in body, f"Who We Are paragraph present: {para[:40]}...")

    # 10 Planned Services
    for srv in COMPANY["planned_services"]:
        assert_test(srv["title"] in body, f"Planned service present: {srv['title']}")

    # 7 Industry Cards
    for ind in INDUSTRIES:
        assert_test(ind["title"] in body, f"Industry card title present: {ind['title']}")
        assert_test(f"/industries/{ind['slug']}/" in body, f"Link to /industries/{ind['slug']}/ present")

    # Verification: Client portfolio and client counts REMOVED from landing page
    assert_test('id="clients"' not in raw_body, "Client portfolio section (#clients) removed from landing page")
    assert_test("Client Records" not in body and "Client Entries" not in body, "No client counts displayed on landing page")
    for ind in INDUSTRIES:
        for cl in ind["clients"]:
            assert_test(cl["name"] not in body, f"Client '{cl['name']}' not present on landing page")

    # Software Integration section
    assert_test(COMPANY["integration_services"]["title"] in body, "Software Integration & Automation section present")
    assert_test("Tally Integration &amp; Data Conversion" in body or "Tally Integration & Data Conversion" in body, "Tally Integration item present")

    # Contact section & Location Map
    assert_test("No. 7/367, 58th Street" in body, "Registered office street present")
    assert_test("SIDCO Nagar, Villivakkam" in body, "Villivakkam location present")
    assert_test("Chennai" in body and "600047" in body, "Chennai 600047 postal code present")
    assert_test("OpenStreetMap" in body, "OpenStreetMap location embed or link present")
    assert_test("info@supportsoftware.co.in" in body, "Official contact email present")
    assert_test("Verified operational mailbox" not in body, "Email is NOT claimed as verified")
    assert_test("Awaiting company confirmation" in body, "Email is labeled as awaiting company confirmation")
    assert_test('href="mailto:info@supportsoftware.co.in"' not in raw_body, "No active mailto: link to unconfirmed email")
    assert_test("Historical lines pending verification" in body, "Phone number labeled as awaiting confirmation (historical lines)")
    assert_test("Submissions are not connected to an automated email service" in body, "Non-transmission form notice explicitly present")

    # Top Navigation with Contact Us
    assert_test('href="/#contact"' in body or 'href="#contact"' in body, "Contact Us link in top navigation")

    # 3. Seven Industry Detail Pages
    print("\n[Phase 3] Verifying 7 Industry Detail Routes:")
    for ind in INDUSTRIES:
        url = f"/industries/{ind['slug']}/"
        res_ind = client.get(url)
        assert_test(res_ind.status_code == 200, f"GET {url} returns HTTP 200 OK")
        ind_body = html.unescape(res_ind.data.decode("utf-8"))

        assert_test(ind["title"] in ind_body, f"Detail page {url} contains title: {ind['title']}")
        assert_test(ind["subtitle"] in ind_body, f"Detail page {url} contains subtitle")
        assert_test(ind["introduction"] in ind_body, f"Detail page {url} contains introduction")

        # Services & solution areas
        for sa in ind["services_areas"]:
            assert_test(sa in ind_body, f"Detail page {url} contains service area: {sa}")

        # Core functional modules
        for mod in ind["core_modules"]:
            assert_test(mod["name"] in ind_body, f"Detail page {url} contains core module: {mod['name']}")

        # Technical capabilities
        for cap in ind["capabilities"]:
            assert_test(cap in ind_body, f"Detail page {url} contains capability")

        # Specific client names
        for cl in ind["clients"]:
            assert_test(cl["name"] in ind_body, f"Detail page {url} contains client: {cl['name']}")

        # Return home link and Inquire About This Solution link
        assert_test("Return to Home" in ind_body, f"Detail page {url} has Return to Home link")
        assert_test("Inquire About This Solution" in ind_body, f"Detail page {url} has 'Inquire About This Solution' button")

        # Explicitly verify no all-domains tab bar, hamburger, or general top navigation on domain pages
        assert_test('class="category-nav-bar"' not in ind_body, f"Detail page {url} does NOT show all-domains tab bar")
        assert_test('id="mobile-toggle"' not in ind_body, f"Detail page {url} does NOT show hamburger button")
        assert_test('class="nav-desktop"' not in ind_body, f"Detail page {url} does NOT show general header navigation links")

        # Verify domain page shows content ONLY for selected domain (no other domains' clients)
        this_client_names = {c["name"] for c in ind["clients"]}
        for other_ind in INDUSTRIES:
            if other_ind["slug"] != ind["slug"]:
                for other_cl in other_ind["clients"]:
                    if other_cl["name"] not in this_client_names:
                        assert_test(
                            other_cl["name"] not in ind_body,
                            f"Detail page {url} does not leak other domain client '{other_cl['name']}' ({other_ind['slug']})",
                        )

    # 4. Redirects and Error Handlers
    print("\n[Phase 4] Verifying Clean URL Redirects and 404 Handler:")
    # Trailing slash redirect
    res_redir = client.get("/industries/manufacturing")
    assert_test(res_redir.status_code == 301, "GET /industries/manufacturing redirects with 301")
    assert_test(res_redir.headers["Location"].endswith("/industries/manufacturing/"), "Redirect target has trailing slash")

    # Contact redirect
    res_contact = client.get("/contact")
    assert_test(res_contact.status_code == 302, "GET /contact redirects to /#contact")

    # 404 Error page
    res_404 = client.get("/non-existent-route")
    assert_test(res_404.status_code == 404, "GET /non-existent-route returns 404")
    assert_test("Page Not Found" in res_404.data.decode("utf-8"), "404 page renders branded template")

    # 5. Static Assets
    print("\n[Phase 5] Verifying Static Assets:")
    res_logo = client.get("/static/images/logo.png")
    assert_test(res_logo.status_code == 200, "Static asset /static/images/logo.png serves 200 OK")
    assert_test(len(res_logo.data) == 20065, "Logo asset has exact verified byte length (20065)")

    res_css = client.get("/static/css/style.css")
    assert_test(res_css.status_code == 200, "Static asset /static/css/style.css serves 200 OK")
    css_text = res_css.data.decode("utf-8")
    assert_test("--brand-navy: #20243A" in css_text, "CSS contains approved Navy brand token")
    assert_test("--brand-gold: #B49A32" in css_text, "CSS contains approved Gold brand token")

    # 6. Minimal Header Verification (No navigation menu, no hamburger, no drawer)
    print("\n[Phase 6] Verifying Minimal Header & Non-Wrapping Rules:")
    import re
    brand_pos = raw_body.find('class="brand-link"')
    contact_btn_pos = raw_body.find('class="btn btn-gold header-contact-btn"')

    assert_test(brand_pos != -1, "Company brand & logo present on left of header")
    assert_test(contact_btn_pos != -1, "Visible Contact Us button present on right of header")
    assert_test(brand_pos < contact_btn_pos, "Header order: Brand (left) < Contact Us (right)")

    # Assert no hamburger menu, drawer, or horizontal top navigation links
    assert_test('id="mobile-toggle"' not in raw_body, "No hamburger button in header")
    assert_test('class="menu-toggle-btn"' not in raw_body, "No menu toggle button in header")
    assert_test('id="header-drawer"' not in raw_body, "No slide-out drawer in DOM")
    assert_test('id="drawer-backdrop"' not in raw_body, "No drawer backdrop in DOM")
    assert_test('class="nav-desktop"' not in raw_body, "No general navigation links in header")

    # CSS Non-wrapping rules
    assert_test(bool(re.search(r'\.header-inner\s*\{[^}]*white-space:\s*nowrap', css_text)), ".header-inner has white-space: nowrap to prevent header wrapping")
    assert_test(bool(re.search(r'\.brand-link\s*\{[^}]*white-space:\s*nowrap', css_text)), ".brand-link has white-space: nowrap to prevent brand wrapping")
    assert_test(bool(re.search(r'\.header-contact-btn\s*\{[^}]*white-space:\s*nowrap', css_text)), ".header-contact-btn has white-space: nowrap")
    assert_test("@media (max-width: 768px)" in css_text, "Responsive tablet/mobile breakpoint defined")
    assert_test("@media (max-width: 480px)" in css_text, "Responsive small phone breakpoint defined")

    # 7. Landing Page Natural Flow & Domain Detail Navigation
    print("\n[Phase 7] Verifying Landing Page Natural Flow & Domain Cards:")
    home_pos = raw_body.find('id="home"')
    profile_pos = raw_body.find('id="profile"')
    who_pos = raw_body.find('id="who-we-are"')
    services_pos = raw_body.find('id="services"')
    industries_pos = raw_body.find('id="industries"')
    clients_pos = raw_body.find('id="clients"')
    contact_pos = raw_body.find('id="contact"')

    assert_test(home_pos != -1, "Hero identity section (#home) present")
    assert_test(profile_pos != -1, "Company profile section (#profile) present")
    assert_test(who_pos != -1, "Who We Are section (#who-we-are) present")
    assert_test(services_pos != -1, "General services section (#services) present")
    assert_test(industries_pos != -1, "Industry & ERP solutions section (#industries) present")
    assert_test(clients_pos == -1, "Client portfolio section (#clients) absent from landing page")
    assert_test(contact_pos != -1, "Contact details section (#contact) present")

    assert_test(
        home_pos < profile_pos < who_pos < services_pos < industries_pos < contact_pos,
        "Landing page natural scroll order: 1. Identity < 2. Profile/Who We Are < 3. General Services < 4. Industry Cards < 5. Contact Us",
    )

    # Verify clicking each industry card opens its own dynamic Flask route directly
    for ind in INDUSTRIES:
        expected_route = f"/industries/{ind['slug']}/"
        assert_test(f'href="{expected_route}"' in raw_body, f"Landing page card links directly to {expected_route}")
        ind_resp = client.get(expected_route)
        assert_test(ind_resp.status_code == 200, f"GET {expected_route} returns HTTP 200 OK")

    # 8. Production Deployment Readiness
    print("\n[Phase 8] Verifying Production Deployment Configuration:")
    assert_test(app.debug is False, "Flask app.debug is disabled (False)")
    assert_test(app.config.get("DEBUG") is False, "Flask app.config['DEBUG'] is False")
    assert_test(application is app, "WSGI application alias points to Flask app")
    with open("app.py", "r", encoding="utf-8") as f_app:
        app_source = f_app.read()
    assert_test("debug=True" not in app_source, "app.py does not hardcode debug=True")
    with open("requirements.txt", "r", encoding="utf-8") as f_req:
        req_text = f_req.read()
    assert_test("Flask" in req_text, "requirements.txt specifies Flask dependency")

    # 9. Static Site Build Verification (GitHub Pages Output)
    print("\n[Phase 9] Verifying Static Site Build Output (docs/):")
    docs_dir = Path(__file__).resolve().parent / "docs"
    build_static_site(docs_dir)

    assert_test((docs_dir / ".nojekyll").exists(), "Static output contains .nojekyll")
    assert_test((docs_dir / "index.html").exists(), "Static output contains index.html")
    assert_test((docs_dir / "404.html").exists(), "Static output contains 404.html")
    assert_test((docs_dir / "static" / "css" / "style.css").exists(), "Static output contains static/css/style.css")
    assert_test((docs_dir / "static" / "images" / "logo.png").exists(), "Static output contains static/images/logo.png")

    static_index = html.unescape((docs_dir / "index.html").read_text(encoding="utf-8"))
    assert_test("Support Software Solutions" in static_index, "Static index.html contains company name")
    assert_test("OpenStreetMap" in static_index, "Static index.html preserves OpenStreetMap embed/link")
    assert_test("Awaiting company confirmation" in static_index, "Static index.html preserves contact confirmation notices")
    assert_test("Submissions are not connected to an automated email service" in static_index, "Static index.html preserves form notice")
    assert_test('href="static/css/style.css"' in static_index, "Static index.html uses relative CSS path")
    assert_test('src="static/images/logo.png"' in static_index, "Static index.html uses relative logo path")
    assert_test('href="/' not in static_index and 'src="/' not in static_index, "Static index.html has no root-absolute internal links")

    for ind in INDUSTRIES:
        slug = ind["slug"]
        ind_file = docs_dir / "industries" / slug / "index.html"
        assert_test(ind_file.exists(), f"Static output contains industries/{slug}/index.html")
        static_ind = html.unescape(ind_file.read_text(encoding="utf-8"))
        assert_test(f'href="industries/{slug}/"' in static_index, f"Static index.html links relatively to industries/{slug}/")
        assert_test('href="../../static/css/style.css"' in static_ind, f"Static industries/{slug}/index.html uses relative CSS path")
        assert_test('href="../../"' in static_ind, f"Static industries/{slug}/index.html links relatively back to home")
        assert_test('href="/' not in static_ind and 'src="/' not in static_ind, f"Static industries/{slug}/index.html has no root-absolute internal links")
        for cl in ind["clients"]:
            assert_test(cl["name"] in static_ind, f"Static industries/{slug}/index.html contains client '{cl['name']}'")

    print("\n" + "=" * 70)
    print(f"ALL {passed}/{total} VERIFICATION CHECKS PASSED SUCCESSFULLY!")
    print("=" * 70)


if __name__ == "__main__":
    try:
        run_tests()
        sys.exit(0)
    except AssertionError as e:
        print(f"\nASSERTION ERROR: {e}")
        sys.exit(1)
