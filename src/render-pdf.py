#!/usr/bin/env python3
"""Print one consolidated HTML page to PDF using Google Chrome or Chromium."""
import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_DIR = ROOT / "outputs" / "consolid_html"
PDF_DIR = ROOT / "outputs" / "consolid_pdf"
VIEWS = {
    "complete": "consolidcomplete",
    "review": "consolidreview",
    "smefeedback": "consolismefeedback",
}


def find_chrome():
    for name in ("chrome", "chrome.exe", "google-chrome", "chromium", "chromium-browser"):
        executable = shutil.which(name)
        if executable:
            return executable

    program_files = (
        os.environ.get("PROGRAMFILES"),
        os.environ.get("PROGRAMFILES(X86)"),
        os.environ.get("LOCALAPPDATA"),
    )
    for base in program_files:
        if base:
            candidate = Path(base) / "Google" / "Chrome" / "Application" / "chrome.exe"
            if candidate.is_file():
                return str(candidate)
    raise FileNotFoundError("Google Chrome or Chromium is required to generate PDFs.")


def render_pdf(view):
    stem = VIEWS[view]
    source = HTML_DIR / f"{stem}.html"
    if not source.is_file():
        raise FileNotFoundError(f"Missing {source}. Run src/render-html.py first.")

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    target = PDF_DIR / f"{stem}.pdf"
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{stem}-", suffix=".pdf", dir=str(PDF_DIR)
    )
    os.close(descriptor)
    temporary_pdf = Path(temporary_name)
    temporary_pdf.unlink()

    try:
        chrome = find_chrome()
        with tempfile.TemporaryDirectory(prefix="release-notes-pdf-") as profile:
            subprocess.run(
                [
                    chrome,
                    "--headless",
                    "--disable-gpu",
                    "--no-pdf-header-footer",
                    f"--user-data-dir={profile}",
                    f"--print-to-pdf={temporary_pdf}",
                    f"{source.resolve().as_uri()}?print=1",
                ],
                check=True,
            )
        if not temporary_pdf.is_file() or temporary_pdf.stat().st_size == 0:
            raise RuntimeError(f"Chrome did not create a PDF for {source}.")
        os.replace(str(temporary_pdf), str(target))
    finally:
        if temporary_pdf.exists():
            temporary_pdf.unlink()

    print(f"Wrote {target}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate one consolidated PDF. Draft PDFs are not produced."
    )
    parser.add_argument("view", choices=VIEWS)
    args = parser.parse_args()
    render_pdf(args.view)


if __name__ == "__main__":
    main()
