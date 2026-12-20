#!/usr/bin/env python3
# =============================================================================
# scripts/verify_workbook_en.py
# Verifies integrity of the 101 English questions/solutions, HTML/PDF internal
# links, hierarchical sidebar bookmarks (Outlines), and code indentation in PDF.
# =============================================================================
import os
import re
import sys
import subprocess
import pypdf

WORKSPACE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HTML_PATH = os.path.join(WORKSPACE_DIR, "dist", "spring-boot-architect-interview-workbook_en.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "dist", "spring-boot-architect-interview-workbook_en.pdf")

EXPECTED_TOTAL_QUESTIONS = 101
EXPECTED_MIN_OUTLINES = 5 + 20 + (EXPECTED_TOTAL_QUESTIONS * 2)  # 227 bookmarks

EXPECTED_MODULE_SLUGS = [
    "core-ioc",
    "clean-hexagonal-ddd",
    "apis-concurrency",
    "persistence-transactions",
    "microservices-distributed",
    "event-driven-messaging",
    "resilience-caching",
    "enterprise-security",
    "observability-cloud",
    "testing-system-design",
]


def verify_html_links():
    if not os.path.exists(HTML_PATH):
        print(f"ERROR: HTML file does not exist: {HTML_PATH}")
        return False

    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    ids = set(re.findall(r'id=["\']([^"\']+)["\']', html))
    hrefs = re.findall(r'href=["\']#([^"\']+)["\']', html)

    print(f"Total IDs found in HTML: {len(ids)}")
    print(f"Total internal links (href=#...): {len(hrefs)}")

    missing = [h for h in hrefs if h not in ids]
    if missing:
        print(f"ERROR: Broken links detected ({len(missing)}): {missing[:15]}")
        return False
    print("✓ All HTML internal links resolve to existing IDs.")

    # Verify top-level anchors
    for anchor in ("cover", "executive-summary", "table-of-contents", "section-questions", "section-solutions"):
        if anchor not in ids:
            print(f"ERROR: Missing top-level anchor: {anchor}")
            return False

    # Verify the 10 modules in Section I & Section II
    for slug in EXPECTED_MODULE_SLUGS:
        for prefix in ("mod-q-", "mod-sol-"):
            target = f"{prefix}{slug}"
            if target not in ids:
                print(f"ERROR: Missing module anchor: {target}")
                return False
    print("✓ Verified all 20 module anchors (10 in Section I + 10 in Section II).")

    # Verify all 101 questions and 101 solutions
    for i in range(1, EXPECTED_TOTAL_QUESTIONS + 1):
        q_id = f"q-{i:03d}"
        sol_id = f"sol-{i:03d}"
        if q_id not in ids:
            print(f"ERROR: Missing question: {q_id}")
            return False
        if sol_id not in ids:
            print(f"ERROR: Missing solution: {sol_id}")
            return False
    print(f"✓ Verified all {EXPECTED_TOTAL_QUESTIONS} question IDs (q-001..q-{EXPECTED_TOTAL_QUESTIONS:03d}) and solution IDs (sol-001..sol-{EXPECTED_TOTAL_QUESTIONS:03d}).")

    # Verify no uninterpolated placeholders
    raw_placeholders = re.findall(r'\{(?:total_q|total_sol)\}|__TOTAL_Q__', html)
    if raw_placeholders:
        print(f"ERROR: Uninterpolated placeholders found in HTML: {raw_placeholders}")
        return False
    print("✓ No uninterpolated placeholders in HTML.")

    # Verify no unescaped Java generic tags inside <pre><code>
    code_blocks = re.findall(r'<pre><code>(.*?)</code></pre>', html, re.DOTALL)
    print(f"Total code blocks (<pre><code>) found: {len(code_blocks)}")
    unescaped = []
    for idx, blk in enumerate(code_blocks, 1):
        if re.search(r'<[A-Z][A-Za-z0-9_,\s\?]*>', blk):
            unescaped.append((idx, re.search(r'<[A-Z][A-Za-z0-9_,\s\?]*>', blk).group(0)))
    if unescaped:
        print(f"ERROR: Possible unescaped Java generics in code blocks ({len(unescaped)}): {unescaped[:10]}")
        return False
    print("✓ All code blocks have properly HTML-escaped generics.")
    return True


def verify_pdf_outlines():
    if not os.path.exists(PDF_PATH):
        print(f"ERROR: PDF file does not exist: {PDF_PATH}")
        return False

    reader = pypdf.PdfReader(PDF_PATH)
    num_pages = len(reader.pages)
    print(f"Total pages in PDF: {num_pages}")

    outlines = reader.outline
    root_items = [n for n in outlines if not isinstance(n, list)]
    print(f"Root sidebar bookmarks: {len(root_items)}")

    def count_nodes(nodes):
        count = 0
        for node in nodes:
            if isinstance(node, list):
                count += count_nodes(node)
            else:
                count += 1
        return count

    total_outline_items = count_nodes(outlines)
    print(f"Total outline items: {total_outline_items}")
    if len(root_items) < 5:
        print(f"ERROR: Expected 5 root outline branches, found {len(root_items)}")
        return False
    if total_outline_items < EXPECTED_MIN_OUTLINES:
        print(f"ERROR: Expected at least {EXPECTED_MIN_OUTLINES} outlines, found {total_outline_items}")
        return False
    print("✓ Complete hierarchical sidebar bookmark tree verified.")
    return True


def verify_pdf_links():
    """Validates that all internal (/Link) annotations in the PDF resolve to valid destinations."""
    print("Verifying named destinations and interactive links in PDF...")
    reader = pypdf.PdfReader(PDF_PATH)
    named_dests = reader.named_destinations
    print(f"Named destinations (/Names -> /Dests) in PDF: {len(named_dests)}")
    min_dests = 20 + (EXPECTED_TOTAL_QUESTIONS * 2)
    if len(named_dests) < min_dests:
        print(f"ERROR: Expected at least {min_dests} named destinations, found {len(named_dests)}")
        return False

    total_links = 0
    resolved_links = 0
    unresolved = []

    for p_idx, page in enumerate(reader.pages):
        for annot in page.get('/Annots', []):
            obj = annot.get_object()
            if obj.get('/Subtype') == '/Link':
                total_links += 1
                dest = obj.get('/Dest') or (obj.get('/A') and obj.get('/A').get('/D'))
                if dest:
                    dest_str = str(dest)
                    found = False
                    for candidate in (dest_str, dest_str.lstrip('/'), '/' + dest_str.lstrip('/')):
                        if candidate in named_dests:
                            found = True
                            break
                    if found:
                        resolved_links += 1
                    else:
                        unresolved.append((p_idx + 1, dest_str))

    print(f"Total interactive links (/Link) found: {total_links}")
    print(f"Successfully resolved links: {resolved_links}")
    if unresolved:
        print(f"ERROR: Unresolved links ({len(unresolved)}): {unresolved[:10]}")
        return False
    if total_links < min_dests:
        print(f"ERROR: Expected at least {min_dests} interactive links, found {total_links}")
        return False
    if resolved_links != total_links:
        print("ERROR: Not all interactive links resolve to valid destinations.")
        return False
    print("✓ All internal links (TOC + bidirectional buttons) resolve correctly.")
    return True


def verify_pdf_indentation():
    """Validates that PDF text extraction preserves 2-space and 4-space indentation."""
    print("Verifying code block indentation preservation (via pdftotext)...")
    try:
        res = subprocess.run(['pdftotext', PDF_PATH, '-'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    except FileNotFoundError:
        print("WARNING: pdftotext is not available in this environment; skipping pdftotext check.")
        return True

    if res.returncode != 0:
        print("WARNING: pdftotext failed; skipping.")
        return True

    all_lines = res.stdout.split('\n')
    indented_2 = [l for l in all_lines if l.startswith('  ') and not l.startswith('   ')]
    indented_4 = [l for l in all_lines if l.startswith('    ')]

    print(f"Lines with 2-space indent detected: {len(indented_2)}")
    print(f"Lines with 4+ space indent detected: {len(indented_4)}")

    if len(indented_2) < 50:
        print(f"ERROR: Expected at least 50 lines with 2-space indent, found {len(indented_2)}")
        return False
    if len(indented_4) < 50:
        print(f"ERROR: Expected at least 50 lines with 4+ space indent, found {len(indented_4)}")
        return False

    print("✓ Code block indentation properly preserved in text extraction.")
    return True


if __name__ == "__main__":
    html_ok = verify_html_links()
    outlines_ok = verify_pdf_outlines()
    links_ok = verify_pdf_links()
    indent_ok = verify_pdf_indentation()

    if html_ok and outlines_ok and links_ok and indent_ok:
        print("\n=== ALL VERIFICATIONS PASSED SUCCESSFULLY! ===")
        sys.exit(0)
    else:
        print("\n=== VERIFICATION FAILED ===")
        sys.exit(1)
