#!/usr/bin/env python3
"""Build the lab manual as a static website with Jupyter Book 2.

Usage (from anywhere):
    python3 tools/site/build.py            # build into _build/html/
    python3 tools/site/build.py --serve    # live preview with auto-reload
    python3 tools/site/build.py --site-url https://example.org

What it does:
    1. Makes sure a project-local virtualenv has the pinned Jupyter Book.
    2. Regenerates the contributor list on credits.md from the git history
       (tools/site/credits.py), so the page keeps itself current.
    3. Runs `jupyter-book build --html --strict` on myst.yml at the repo root,
       and fails on any warning (Jupyter Book itself exits 0 on many).
    4. Adds the not-found page (tools/site/404.html) and a forwarding page at
       each address in REDIRECTS, then fails if any page links to a site path
       that does not exist.
    5. Writes the site's public address into the sitemap, robots.txt, and
       page data. (The theme prerenders pages at a placeholder host,
       http://pre.render, and has no setting for the real one.)

Site settings and the table of contents live in myst.yml, not here.
Only the standard library is used so the script can bootstrap itself.
"""

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
REQUIREMENTS = HERE / "requirements.txt"
OUTPUT = ROOT / "_build" / "html"
# Plain-HTML not-found page; GitHub Pages serves /404.html for missing paths.
NOT_FOUND_PAGE = HERE / "404.html"

DEFAULT_SITE_URL = "https://labmanual.io"
PLACEHOLDER_HOST = "http://pre.render"
# Built files that can contain the placeholder host.
TEXT_SUFFIXES = {".html", ".json", ".xml", ".xsl", ".txt"}

# Addresses the site used to publish, and where each one now lives. GitHub
# Pages serves only static files and cannot send a real "301 Moved
# Permanently", so each old address gets a small page that forwards to the new
# one. Keep an entry here forever once it ships: removing it breaks any link
# or bookmark that still points at the old address.
#
# The protocol pages moved when the site was ported to Jupyter Book 2, which
# turns an underscore in a file name into a hyphen in the URL. The files were
# renamed to match, so that nothing in the repository uses underscores.
REDIRECTS = {
    "protocols/chemical_transformation_of_e_coli": "/protocols/chemical-transformation-of-e-coli/",
    "protocols/golden_gate": "/protocols/golden-gate/",
    "protocols/restriction_digest": "/protocols/restriction-digest/",
    "protocols/t4_ligase": "/protocols/t4-ligase/",
}

# A forwarding page. The canonical link points search engines at the new
# address; the refresh moves the reader there at once, and the link is there
# for anyone whose browser does not act on it.
REDIRECT_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved &middot; The Lab Manual</title>
<link rel="canonical" href="{site_url}{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body>
<p>This page moved to <a href="{target}">{site_url}{target}</a>.</p>
</body>
</html>
"""


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def normalize_site_url(value):
    """Validate an http(s) URL; return it without a trailing slash."""
    parts = urlsplit(value)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        fail("--site-url must be an http(s) URL such as https://labmanual.io (got %r)." % value)
    return value.rstrip("/")


def venv_bin(venv, name):
    sub = "Scripts" if os.name == "nt" else "bin"
    return venv / sub / (name + (".exe" if os.name == "nt" else ""))


def ensure_venv(venv):
    """Create the venv and install pinned requirements when they changed."""
    if sys.version_info < (3, 9):
        fail("Python 3.9 or newer is required (found %s)." % sys.version.split()[0])

    wanted = hashlib.sha256(REQUIREMENTS.read_bytes()).hexdigest()
    stamp = venv / ".requirements.sha256"
    py = venv_bin(venv, "python")

    if not (py.exists() and stamp.exists() and stamp.read_text().strip() == wanted):
        hint = (
            "Install manually with:\n"
            "  python3 -m venv %s\n"
            "  %s -m pip install -r %s" % (venv, py, REQUIREMENTS)
        )
        try:
            if not py.exists():
                print("Creating virtualenv at %s" % venv)
                subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
            print("Installing pinned requirements")
            subprocess.run(
                [str(py), "-m", "pip", "install", "-q", "-r", str(REQUIREMENTS)],
                check=True,
            )
        except (subprocess.CalledProcessError, OSError) as exc:
            fail("could not set up the build tooling (%s).\n%s" % (exc, hint))
        stamp.write_text(wanted + "\n")

    jb = venv_bin(venv, "jupyter-book")
    if not jb.exists():
        fail("jupyter-book is missing from %s; delete that folder and rerun." % venv)
    return jb


def check_node():
    if shutil.which("node") is None:
        fail(
            "Node.js was not found. Jupyter Book needs it to build the site.\n"
            "Install a current LTS release from https://nodejs.org (or `brew install node`)."
        )


def run_build(command):
    """Run the build, echoing its output; return (exit code, warning lines).

    Jupyter Book exits 0 even with --strict when a cross-reference (such as
    an unknown glossary term) does not resolve, so warnings are collected
    here and treated as errors.
    """
    proc = subprocess.Popen(
        command,
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    problems = []
    for line in proc.stdout:
        sys.stdout.write(line)
        stripped = line.strip()
        # Top-level warnings start with the emoji; the end-of-build summary
        # repeats them indented under "- ", so skip those duplicates.
        if stripped.startswith(("⚠", "⛔")):
            problems.append(stripped)
    return proc.wait(), problems


# href/src values in built pages that point inside the site.
INTERNAL_LINK = re.compile(r'(?:href|src)="(/[^"#?]*)')


def check_internal_links():
    """Fail if a built page links to a site path that does not exist.

    Jupyter Book passes a Markdown link to a missing page through unchanged
    (e.g. href="/units/nope.md") without a warning, so check the output.
    """
    broken = set()
    for page in [*OUTPUT.rglob("index.html"), OUTPUT / "404.html"]:
        text = page.read_text(encoding="utf-8", errors="ignore")
        for target in INTERNAL_LINK.findall(text):
            if target.startswith("//"):
                continue  # protocol-relative external URL
            rel = unquote(target).strip("/")
            if not rel:
                continue
            candidate = OUTPUT / rel
            if not (candidate.is_file() or (candidate / "index.html").is_file()):
                broken.add("%s -> %s" % (page.relative_to(OUTPUT).as_posix(), target))
    if broken:
        fail("links to pages or files that do not exist:\n  " + "\n  ".join(sorted(broken)))


def write_redirects(site_url):
    """Add a forwarding page at each address the site used to publish.

    Runs before check_internal_links, so that a redirect aimed at a page that
    no longer exists fails the build instead of sending readers to a dead end.
    """
    for old, target in sorted(REDIRECTS.items()):
        destination = OUTPUT / old
        if (destination / "index.html").is_file():
            fail(
                "a real page is published at /%s/, so it cannot also be a "
                "redirect; remove it from REDIRECTS in %s."
                % (old, Path(__file__).name)
            )
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "index.html").write_text(
            REDIRECT_TEMPLATE.format(site_url=site_url, target=target),
            encoding="utf-8",
        )
    return len(REDIRECTS)


def set_site_url(site_url):
    """Replace the theme's placeholder host with the public address."""
    changed = 0
    for path in OUTPUT.rglob("*"):
        if path.suffix not in TEXT_SUFFIXES or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="surrogateescape")
        if PLACEHOLDER_HOST in text:
            path.write_text(
                text.replace(PLACEHOLDER_HOST, site_url),
                encoding="utf-8",
                errors="surrogateescape",
            )
            changed += 1
    if not (OUTPUT / "sitemap.xml").is_file():
        fail("expected %s after the build" % (OUTPUT / "sitemap.xml"))
    return changed


def update_credits():
    """Rewrite the contributor list on credits.md from the git history.

    Runs before the build so the published page is current, and before the
    preview server too, so what you see locally is what ships. The script
    leaves the file alone in a shallow clone, where the history is truncated.
    """
    script = HERE / "credits.py"
    result = subprocess.run([sys.executable, str(script), "--quiet"], cwd=ROOT)
    if result.returncode != 0:
        fail("%s failed (see output above)." % script.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--serve",
        action="store_true",
        help="start a live preview server instead of a static build",
    )
    parser.add_argument(
        "--site-url",
        default=DEFAULT_SITE_URL,
        help="public address of the site (default: %(default)s)",
    )
    parser.add_argument(
        "--venv", type=Path, default=ROOT / ".venv", help="virtualenv location"
    )
    args = parser.parse_args()

    site_url = normalize_site_url(args.site_url)
    jb = ensure_venv(args.venv)
    check_node()

    update_credits()

    if args.serve:
        print("Starting preview server (Ctrl+C to stop)", flush=True)
        try:
            subprocess.run([str(jb), "start"], cwd=ROOT)
        except KeyboardInterrupt:
            pass
        return

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    print("Building site for %s" % site_url, flush=True)
    # --ci keeps Jupyter Book from prompting or starting a server.
    returncode, problems = run_build([str(jb), "build", "--html", "--strict", "--ci"])
    if returncode != 0:
        fail("jupyter-book build failed (see output above).")
    if problems:
        fail(
            "the build reported %d warning(s); fix them before publishing:\n  %s"
            % (len(problems), "\n  ".join(problems))
        )
    shutil.copyfile(NOT_FOUND_PAGE, OUTPUT / "404.html")
    redirects = write_redirects(site_url)
    check_internal_links()
    set_site_url(site_url)
    print("Site written to %s (%d redirect(s))" % (OUTPUT, redirects))


if __name__ == "__main__":
    main()
