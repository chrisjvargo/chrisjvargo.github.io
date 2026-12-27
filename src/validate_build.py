#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

class HeadScanner(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.meta: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        data: dict[str, str] = {}
        for k, v in attrs:
            if k is None:
                continue
            data[k.lower()] = v or ""
        if tag == "meta":
            self.meta.append(data)
        elif tag == "link":
            self.links.append(data)


def meta_values(scanner: HeadScanner, name: str) -> list[str]:
    out: list[str] = []
    needle = name.lower()
    for tag in scanner.meta:
        if tag.get("name", "").lower() == needle:
            value = tag.get("content", "").strip()
            if value:
                out.append(value)
    return out


def canonical_links(scanner: HeadScanner) -> list[str]:
    out: list[str] = []
    for tag in scanner.links:
        rel = tag.get("rel", "").lower().split()
        if "canonical" in rel:
            href = tag.get("href", "").strip()
            if href:
                out.append(href)
    return out


def load_manifest(path: Path) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    records = payload.get("records")
    if not isinstance(records, list):
        raise ValueError("publications_manifest.json missing records list")
    return records


def validate_home_page(dist: Path) -> list[str]:
    errors: list[str] = []
    home = dist / "index.html"
    if not home.exists():
        return ["home: missing index.html"]
    html_text = home.read_text(encoding="utf-8", errors="ignore")
    required = [
        "Current Research",
        "How AI and digital platforms shape attention, advertising, and public life.",
        "Gambling advertising, gambling discourse, and media effects",
        "/assets/education/unc-mark.png",
        "/assets/education/alabama-mark.png",
        "/assets/education/penn-state-mark.png",
        "Selected Publications",
        "★ NEW PREPRINT ★",
        "The Gambling Advertising Observatory",
        "LLM exposure and funnel erosion in consumer journeys",
        "ELM, Disrupted: Large Language Models That Recognize Advertising Evidence Without Using It",
        "The agenda-setting power of fake news",
    ]
    for phrase in required:
        if phrase not in html_text:
            errors.append(f"home: missing required homepage phrase {phrase!r}")
    forbidden = [
        "Portfolio Links",
        "Quick Links",
        "4,499 citations",
        "h-index 26",
        "126,582 Coursera",
        "AI Technical Enablement Proof",
        "Selected Professional Work",
        "Google Cloud AI work",
        "SBIGlobal / Google Cloud FSR",
        "Read the clean, final preprint",
        "Read the preprint →",
        'href="/service/"',
        "/coursera-digital-advertising.md",
        "/coursera-text-marketing-analytics.md",
        "/expert-witness/",
        "/expert-witness.md",
        "/briefs/",
        "modern-regression-analysis-in-r",
    ]
    for phrase in forbidden:
        if phrase in html_text:
            errors.append(f"home: forbidden stale homepage phrase is present {phrase!r}")
    if html_text.find("<h2>Profile</h2>") > html_text.find("Current Research"):
        errors.append("home: Profile must appear before Current Research")
    return errors


def validate_teaching_page(dist: Path) -> list[str]:
    errors: list[str] = []
    teaching_index = dist / "teaching" / "index.html"
    if not teaching_index.exists():
        return ["teaching: missing /teaching/ index.html"]
    html_text = teaching_index.read_text(encoding="utf-8", errors="ignore")
    for required in [
        'href="https://www.coursera.org/specializations/digital-advertising-strategy"',
        'href="https://www.coursera.org/learn/introduction-to-digital-advertising"',
        'href="https://www.coursera.org/learn/search-and-display-advertising"',
        'href="https://www.coursera.org/learn/social-media-advertising"',
        'href="https://www.coursera.org/learn/programmatic-advertising"',
        'href="https://www.coursera.org/specializations/text-marketing-analytics"',
        'href="https://www.coursera.org/learn/supervised-text-classification-for-marketing-analytics"',
        'href="https://www.coursera.org/learn/unsupervised-text-classification-for-marketing-analytics"',
        'href="https://www.coursera.org/learn/network-analysis-for-marketing-analytics"',
        'href="https://doi.org/10.4324/9781003514237"',
        'href="https://chrisjvargo.com/tiktok-ads-studio/"',
        'href="https://chrisjvargo.com/brandzooka-ctv-lab/"',
    ]:
        if required not in html_text:
            errors.append(f"teaching: missing clickable link {required!r}")
    for forbidden in ["(https://www.coursera.org/", "(https://chrisjvargo.com/", ".md\"", "modern-regression-analysis-in-r"]:
        if forbidden in html_text:
            errors.append(f"teaching: forbidden raw URL, excluded course, or .md link present {forbidden!r}")
    if html_text.count("Introduction to Digital Advertising") != 1:
        errors.append("teaching: duplicate course listing detected for Introduction to Digital Advertising")
    return errors


def validate_robots_txt(dist: Path) -> list[str]:
    errors: list[str] = []
    robots_path = dist / "robots.txt"
    if not robots_path.exists():
        return ["robots: missing robots.txt"]
    txt = robots_path.read_text(encoding="utf-8", errors="ignore")
    for required in [
        "User-agent: Googlebot",
        "User-agent: Bingbot",
        "User-agent: OAI-SearchBot",
        "User-agent: ChatGPT-User",
        "User-agent: GPTBot",
        "User-agent: PerplexityBot",
        "User-agent: Claude-SearchBot",
        "User-agent: ClaudeBot",
        "User-agent: Google-Extended",
        "User-agent: CCBot\nAllow: /\nDisallow: /kidadlens/",
    ]:
        if required not in txt:
            errors.append(f"robots: missing expected directive {required!r}")
    for rel in [
        "about/index.html",
        "llms-full.txt",
        ".well-known/ai.txt",
        "ai/summary.json",
        "ai/faq.json",
        "ai/service.json",
    ]:
        if not (dist / rel).exists():
            errors.append(f"ai-discovery: missing {rel}")
    return errors


def validate_legal_shadow_hub(dist: Path, site_url: str) -> list[str]:
    """Verify smart-shadow /expert-witness/ & /briefs/ pages: zero homepage leak, zero embargo leak, full AEO/SEO."""
    from legal_hub import FORBIDDEN_EMBARGO_TERMS, LEGAL_HUB_MD_PATH, LEGAL_HUB_PATH, METHODOLOGY_BRIEFS

    errors: list[str] = []
    base = site_url.rstrip("/")
    cv_html = (dist / "cv" / "index.html").read_text(encoding="utf-8", errors="ignore")
    if 'href="/expert-witness/"' not in cv_html:
        errors.append("legal_hub: missing quiet contextual link to /expert-witness/ on /cv/")

    sitemap_txt = (dist / "sitemap.xml").read_text(encoding="utf-8", errors="ignore")
    llms_txt = (dist / "llms.txt").read_text(encoding="utf-8", errors="ignore")

    check_files: list[tuple[str, Path, bool]] = [
        (LEGAL_HUB_PATH, dist / "expert-witness" / "index.html", True),
        (LEGAL_HUB_MD_PATH, dist / "expert-witness.md", False),
    ]
    for b in METHODOLOGY_BRIEFS:
        check_files.append((b["path"], dist / "briefs" / b["slug"] / "index.html", True))
        check_files.append((b["md_path"], dist / "briefs" / f"{b['slug']}.md", False))

    for rel_url, path, is_html in check_files:
        if not path.exists():
            errors.append(f"legal_hub: missing {path}")
            continue
        txt = path.read_text(encoding="utf-8", errors="ignore")
        low = txt.lower()
        for bad in FORBIDDEN_EMBARGO_TERMS:
            if bad in low:
                errors.append(f"legal_hub: forbidden/embargoed term {bad!r} found in {rel_url}")
        abs_u = f"{base}{rel_url}"
        if abs_u not in sitemap_txt:
            errors.append(f"legal_hub: missing {abs_u} in sitemap.xml")
        if abs_u not in llms_txt:
            errors.append(f"legal_hub: missing {abs_u} in llms.txt")
        if is_html:
            if f'href="{abs_u}"' not in txt:
                errors.append(f"legal_hub: missing canonical link {abs_u} in {rel_url}")
            if "application/ld+json" not in txt:
                errors.append(f"legal_hub: missing JSON-LD in {rel_url}")
    return errors


def validate_cv_page(dist: Path) -> list[str]:
    errors: list[str] = []
    cv_index = dist / "cv" / "index.html"
    cv_pdf = dist / "assets" / "cv.pdf"
    if not cv_index.exists():
        return ["cv: missing /cv/ index.html"]
    html_text = cv_index.read_text(encoding="utf-8", errors="ignore")
    if not cv_pdf.exists():
        errors.append("cv: missing downloadable PDF at /assets/cv.pdf")
    if "Pandoc HTML conversion is not available" in html_text:
        errors.append("cv: Pandoc conversion fallback is visible despite generated HTML being expected")
    for phrase in ["Curriculum Vitae", "id=\"education\"", "Master of Arts, Advertising &amp;"]:
        if phrase not in html_text:
            errors.append(f"cv: missing expected HTML CV phrase {phrase!r}")
    return errors


def validate_kidadlens_pages(dist: Path, site_url: str) -> list[str]:
    errors: list[str] = []
    base = site_url.rstrip("/")

    for icon_name in ["kidadlens-icon-120.png", "kidadlens-icon-512.png"]:
        if not (dist / "assets" / icon_name).exists():
            errors.append(f"kidadlens: missing icon asset /assets/{icon_name}")

    expected_pages = {
        "kidadlens": (
            dist / "kidadlens.html",
            f"{base}/kidadlens",
            [
                "<h1>KidAdLens</h1>",
                f'href="{base}/privacy"',
                f'href="{base}/tos"',
                "/assets/kidadlens-icon-120.png",
                "https://www.googleapis.com/auth/colaboratory",
                "Google API Services User Data Policy",
                "christopherjvargo@gmail.com",
            ],
        ),
        "privacy": (
            dist / "privacy.html",
            f"{base}/privacy",
            [
                "<h1>Privacy Policy</h1>",
                "KidAdLens",
                f'href="{base}/kidadlens"',
                "https://www.googleapis.com/auth/colaboratory",
                "Google API Services User Data Policy",
                "Limited Use",
                "https://myaccount.google.com/permissions",
                "christopherjvargo@gmail.com",
            ],
        ),
        "tos": (
            dist / "tos.html",
            f"{base}/tos",
            [
                "<h1>Terms of Service</h1>",
                "KidAdLens",
                f'href="{base}/kidadlens"',
                f'href="{base}/privacy"',
                "christopherjvargo@gmail.com",
            ],
        ),
    }

    rendered_bodies: dict[str, str] = {}
    for name, (html_path, expected_canonical, phrases) in expected_pages.items():
        if not html_path.exists():
            errors.append(f"kidadlens: missing {html_path.name}")
            continue
        html_text = html_path.read_text(encoding="utf-8", errors="ignore")
        rendered_bodies[name] = html_text
        scanner = HeadScanner()
        scanner.feed(html_text)
        canon = canonical_links(scanner)
        if not canon or canon[0] != expected_canonical:
            errors.append(
                f"kidadlens/{name}: canonical mismatch (found {canon!r}, expected {expected_canonical!r})"
            )
        robots_tags = meta_values(scanner, "robots")
        if any("noindex" in tag.lower() for tag in robots_tags):
            errors.append(f"kidadlens/{name}: robots meta contains noindex")
        for phrase in phrases:
            if phrase not in html_text:
                errors.append(f"kidadlens/{name}: missing required phrase {phrase!r}")

    if "kidadlens" in rendered_bodies and "privacy" in rendered_bodies:
        if rendered_bodies["kidadlens"] == rendered_bodies["privacy"]:
            errors.append("kidadlens: privacy page content is identical to home page")

    return errors


def validate_record(dist: Path, record: dict, site_url: str) -> list[str]:
    errors: list[str] = []
    slug = record.get("slug", "<unknown>")

    record_path = str(record.get("record_path") or "").lstrip("/")
    html_path = dist / record_path
    if not html_path.exists():
        return [f"{slug}: missing record HTML at {record_path}"]

    html_text = html_path.read_text(encoding="utf-8", errors="ignore")
    scanner = HeadScanner()
    scanner.feed(html_text)

    if not (record.get("abstract") or "").strip() and not bool(record.get("no_abstract_ok")):
        errors.append(f"{slug}: missing abstract and no_abstract_ok=false")

    if not meta_values(scanner, "citation_title"):
        errors.append(f"{slug}: missing citation_title meta tag")
    if not meta_values(scanner, "citation_author"):
        errors.append(f"{slug}: missing citation_author meta tag")
    if not meta_values(scanner, "citation_publication_date"):
        errors.append(f"{slug}: missing citation_publication_date meta tag")

    canon = canonical_links(scanner)
    if not canon:
        errors.append(f"{slug}: missing canonical link")
    else:
        expected_canonical = str(record.get("canonical_url") or "").strip()
        if expected_canonical and canon[0] != expected_canonical:
            errors.append(
                f"{slug}: canonical mismatch (found {canon[0]!r}, expected {expected_canonical!r})"
            )

    robots_tags = meta_values(scanner, "robots")
    if any("noindex" in tag.lower() for tag in robots_tags):
        errors.append(f"{slug}: robots meta contains noindex")

    if bool(record.get("has_local_pdf")):
        pdf_tags = meta_values(scanner, "citation_pdf_url")
        if not pdf_tags:
            errors.append(f"{slug}: has local PDF but missing citation_pdf_url")
        else:
            pdf_url = pdf_tags[0]
            expected_pdf_url = str(record.get("expected_citation_pdf_url") or "").strip()
            expected_relative = str(record.get("expected_pdf_relative") or "").strip()
            parsed = urlparse(pdf_url)
            same_dir_prefix = "/" + str(record.get("detail_url", "")).strip("/") + "/"

            if not parsed.path.lower().endswith(".pdf"):
                errors.append(f"{slug}: citation_pdf_url does not end with .pdf ({pdf_url})")
            if same_dir_prefix != "//" and not parsed.path.startswith(same_dir_prefix):
                errors.append(
                    f"{slug}: citation_pdf_url not under record directory ({pdf_url}, expected prefix {same_dir_prefix})"
                )
            if expected_pdf_url and pdf_url != expected_pdf_url:
                errors.append(
                    f"{slug}: citation_pdf_url mismatch (found {pdf_url!r}, expected {expected_pdf_url!r})"
                )
            if expected_relative and parsed.path != expected_relative:
                errors.append(
                    f"{slug}: citation_pdf_url path mismatch (found {parsed.path!r}, expected {expected_relative!r})"
                )

            local_pdf_path = dist / parsed.path.lstrip("/")
            if not local_pdf_path.exists():
                errors.append(f"{slug}: local PDF missing from build output ({parsed.path})")

    citation_files = record.get("citation_files") or {}
    for kind in ["bib", "ris", "json"]:
        rel = str(citation_files.get(kind) or "").lstrip("/")
        if not rel:
            errors.append(f"{slug}: missing citation file reference ({kind})")
            continue
        path = dist / rel
        if not path.exists():
            errors.append(f"{slug}: missing citation file in output ({rel})")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", type=Path, required=True)
    parser.add_argument("--site-url", default="https://chrisjvargo.com")
    args = parser.parse_args()

    dist = args.dist
    manifest_path = dist / "publications_manifest.json"
    if not manifest_path.exists():
        raise SystemExit(f"Manifest missing: {manifest_path}")

    records = load_manifest(manifest_path)
    site_url = args.site_url.rstrip("/")
    all_errors: list[str] = []
    all_errors.extend(validate_home_page(dist))
    all_errors.extend(validate_teaching_page(dist))
    all_errors.extend(validate_robots_txt(dist))
    all_errors.extend(validate_cv_page(dist))
    all_errors.extend(validate_legal_shadow_hub(dist, site_url))
    all_errors.extend(validate_kidadlens_pages(dist, site_url))
    for record in records:
        all_errors.extend(validate_record(dist, record, site_url))

    if all_errors:
        sys.stderr.write("Build validation failed:\n")
        for err in all_errors:
            sys.stderr.write(f"- {err}\n")
        raise SystemExit(1)

    print(f"Validation passed for {len(records)} publication record pages.")


if __name__ == "__main__":
    main()
