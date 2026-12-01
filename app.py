"""
Support Software Solutions (SSS) - Official Corporate Website
Lightweight Flask Application using Jinja2 templates and structured Python data.
"""

import os
from flask import Flask, render_template, abort, redirect, url_for
from data.company import COMPANY
from data.industries import INDUSTRIES, INDUSTRIES_BY_SLUG, TOTAL_VERIFIED_CLIENTS

app = Flask(__name__)
app.config["DEBUG"] = False

# Standard WSGI entry point alias for production servers (e.g., PythonAnywhere)
application = app


@app.context_processor
def inject_global_data():
    """Make company data and industry list globally available to all templates."""
    return {
        "company": COMPANY,
        "industries": INDUSTRIES,
        "total_clients": TOTAL_VERIFIED_CLIENTS,
    }


@app.route("/")
def index():
    """Main landing page displaying all core company sections in required hierarchy."""
    return render_template("index.html")


@app.route("/industries/<slug>/")
def industry_detail(slug):
    """Industry detail page generated from a shared template and structured data."""
    industry = INDUSTRIES_BY_SLUG.get(slug)
    if not industry:
        abort(404)
    return render_template("industry_detail.html", industry=industry)


@app.route("/industries/<slug>")
def industry_detail_redirect(slug):
    """Ensure clean URLs with trailing slashes."""
    return redirect(url_for("industry_detail", slug=slug), code=301)


@app.route("/contact")
@app.route("/contact/")
def contact_redirect():
    """Convenience redirect to the contact section on the main landing page."""
    return redirect(url_for("index") + "#contact")


@app.errorhandler(404)
def page_not_found(e):
    """Clean, branded 404 error page."""
    return render_template("404.html"), 404


if __name__ == "__main__":
    debug_enabled = os.environ.get("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    app.run(host="127.0.0.1", port=5000, debug=debug_enabled)

