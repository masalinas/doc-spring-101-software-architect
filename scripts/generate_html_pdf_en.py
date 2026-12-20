#!/usr/bin/env python3
# =============================================================================
# scripts/generate_html_pdf_en.py
# English Generator for the Spring Boot Software Architect Technical Interview Guide
# Compiles HTML5 to A4 PDF with clickable internal TOC, hierarchical sidebar
# bookmarks (Document Outlines), and preserved code indentation via pypdf.
# =============================================================================
import os
import re
import sys
import shutil
import subprocess

WORKSPACE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIST_DIR = os.path.join(WORKSPACE_DIR, "dist")
HTML_PATH = os.path.join(DIST_DIR, "spring-boot-architect-interview-workbook_en.html")
PDF_PATH = os.path.join(DIST_DIR, "spring-boot-architect-interview-workbook_en.pdf")


CSS_STYLES = r"""
@page {
  size: A4 portrait;
  margin: 18mm 14mm 18mm 14mm;
  @bottom-right {
    content: "Page " counter(page);
    font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    font-size: 8pt;
    color: #64748b;
  }
  @bottom-left {
    content: "Spring Boot Software Architect — __TOTAL_Q__ Interview Questions & Solutions";
    font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    font-size: 8pt;
    color: #64748b;
  }
}

@page :first {
  @bottom-left { content: none; }
  @bottom-right { content: none; }
}

* {
  box-sizing: border-box;
}

body {
  font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-size: 9.2pt;
  line-height: 1.52;
  color: #1e293b;
  background-color: #ffffff;
  margin: 0;
  padding: 0;
}

/* Cover */
.cover {
  page-break-after: always;
  break-after: page;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 88vh;
  padding: 36px 20px;
}

.badge-spring {
  display: inline-block;
  align-self: flex-start;
  background-color: #dcfce7;
  color: #15803d;
  font-weight: 700;
  font-size: 8.5pt;
  padding: 6px 14px;
  border-radius: 9999px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 24px;
  border: 1px solid #bbf7d0;
}

.cover h1 {
  font-size: 26pt;
  font-weight: 800;
  line-height: 1.15;
  color: #0f172a;
  margin: 0 0 16px 0;
}

.cover h1 span {
  color: #15803d; /* Spring Emerald */
}

.cover .subtitle {
  font-size: 13pt;
  font-weight: 400;
  color: #475569;
  margin-bottom: 28px;
  line-height: 1.45;
}

.cover-accent-bar {
  width: 72px;
  height: 4px;
  background: linear-gradient(90deg, #15803d 0%, #6db33f 100%);
  border-radius: 2px;
  margin-bottom: 24px;
}

.cover-meta {
  border-top: 2px solid #e2e8f0;
  padding-top: 20px;
  margin-top: 28px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.meta-item {
  font-size: 9pt;
}

.meta-label {
  color: #64748b;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 7.5pt;
  letter-spacing: 0.05em;
}

.meta-val {
  color: #0f172a;
  font-weight: 600;
  margin-top: 3px;
}

/* Headers and Banners */
.section-banner {
  background: linear-gradient(135deg, #0f172a 0%, #14532d 100%);
  color: #ffffff;
  padding: 16px 20px;
  border-radius: 8px;
  margin-top: 20px;
  margin-bottom: 18px;
  page-break-before: always;
  break-before: page;
  page-break-inside: avoid !important;
  break-inside: avoid !important;
  page-break-after: avoid !important;
  break-after: avoid !important;
}

.section-banner-first {
  page-break-before: auto !important;
  break-before: auto !important;
  margin-top: 6px;
}

.section-banner h2 {
  color: #ffffff;
  border: none;
  padding: 0;
  margin: 0;
  font-size: 15.5pt;
  font-weight: 700;
  page-break-inside: avoid;
  break-inside: avoid;
}

.section-banner p {
  color: #bbf7d0;
  margin: 5px 0 0 0;
  font-size: 8.5pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.module-header {
  border-bottom: 2px solid #15803d;
  padding-bottom: 6px;
  margin-top: 22px;
  margin-bottom: 14px;
  page-break-after: avoid;
  break-after: avoid;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
}

.module-header h3 {
  font-size: 12.5pt;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}

.module-tag {
  font-family: "Menlo", "DejaVu Sans Mono", Consolas, Monaco, "Courier New", monospace;
  font-size: 7.5pt;
  background-color: #f0fdf4;
  color: #15803d;
  padding: 3px 8px;
  border-radius: 4px;
  border: 1px solid #bbf7d0;
  white-space: nowrap;
}

/* Question Cards */
.card-question {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-left: 3px solid #15803d;
  border-radius: 8px;
  padding: 14px 16px;
  margin-bottom: 16px;
  page-break-inside: avoid;
  break-inside: avoid;
}

/* Solution Cards (allow natural page flow when exceeding 1 page) */
.card-solution {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 14px 16px;
  margin-bottom: 18px;
  page-break-inside: auto;
  break-inside: auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  margin-bottom: 10px;
  border-bottom: 1px solid #e2e8f0;
  padding-bottom: 8px;
  page-break-inside: avoid;
  break-inside: avoid;
  page-break-after: avoid;
  break-after: avoid;
}

.card-title {
  font-size: 10.2pt;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.level-badge {
  font-size: 7.2pt;
  font-weight: 700;
  text-transform: uppercase;
  padding: 3px 8px;
  border-radius: 9999px;
  letter-spacing: 0.04em;
  white-space: nowrap;
}

.level-senior {
  background-color: #dbeafe;
  color: #1d4ed8;
}

.level-architect {
  background-color: #fef3c7;
  color: #b45309;
}

.level-staff {
  background-color: #fee2e2;
  color: #b91c1c;
}

/* Links and Cross-Navigation */
.btn-nav {
  display: inline-block;
  background-color: #15803d;
  color: #ffffff !important;
  text-decoration: none;
  font-weight: 600;
  font-size: 7.8pt;
  padding: 5px 11px;
  border-radius: 4px;
  margin-top: 8px;
}

.btn-nav-return {
  background-color: #475569;
  margin-top: 0;
}

.btn-nav-toc {
  background-color: #0f172a;
  margin-top: 0;
  margin-left: 6px;
}

/* Lists and paragraphs inside cards */
.card-question p,
.card-solution p {
  margin: 0 0 7px 0;
}

.card-question ul,
.card-solution ul,
.card-solution ol {
  margin: 4px 0 9px 0;
  padding-left: 18px;
}

.card-question li,
.card-solution li {
  margin-bottom: 3px;
}

/* Code Blocks */
pre {
  background-color: #0f172a;
  color: #f8fafc;
  font-family: "Menlo", "DejaVu Sans Mono", Consolas, Monaco, "Courier New", monospace;
  font-size: 7.6pt;
  line-height: 1.42;
  padding: 10px 12px;
  border-radius: 6px;
  border-left: 4px solid #6db33f;
  margin-top: 6px;
  margin-bottom: 10px;
  white-space: pre-wrap !important;
  word-break: break-word !important;
  overflow-wrap: anywhere !important;
  overflow: visible !important;
  overflow-x: visible !important;
  font-variant-ligatures: none !important;
  font-feature-settings: "liga" 0, "calt" 0 !important;
  page-break-inside: avoid;
  break-inside: avoid;
  tab-size: 2;
  -moz-tab-size: 2;
}

code {
  font-family: "Menlo", "DejaVu Sans Mono", Consolas, Monaco, "Courier New", monospace;
  font-size: 8.2pt;
  background-color: #f1f5f9;
  color: #0f172a;
  padding: 1.5px 4px;
  border-radius: 3px;
  font-variant-ligatures: none !important;
  font-feature-settings: "liga" 0, "calt" 0 !important;
}

pre code {
  background-color: transparent;
  color: inherit;
  padding: 0;
  font-size: inherit;
}

/* Callouts */
.callout {
  padding: 9px 13px;
  border-radius: 6px;
  margin-top: 8px;
  margin-bottom: 10px;
  font-size: 8.4pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.callout-title {
  font-weight: 700;
  margin-bottom: 3px;
  text-transform: uppercase;
  font-size: 7.3pt;
  letter-spacing: 0.05em;
}

.callout-tip {
  background-color: #ecfdf5;
  border-left: 4px solid #10b981;
  color: #065f46;
}

.callout-tip .callout-title {
  color: #047857;
}

.callout-warning {
  background-color: #fffbeb;
  border-left: 4px solid #f59e0b;
  color: #92400e;
}

.callout-warning .callout-title {
  color: #b45309;
}

.callout-info {
  background-color: #eff6ff;
  border-left: 4px solid #3b82f6;
  color: #1e40af;
}

.callout-info .callout-title {
  color: #1d4ed8;
}

/* Tables */
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 6px;
  margin-bottom: 10px;
  font-size: 8.2pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

th, td {
  border: 1px solid #cbd5e1;
  padding: 5px 8px;
  text-align: left;
  vertical-align: top;
}

th {
  background-color: #f1f5f9;
  color: #0f172a;
  font-weight: 600;
}

/* Table of Contents (TOC) */
.toc-section {
  page-break-before: always;
  break-before: page;
}

.toc-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14px;
  margin-top: 12px;
}

.toc-card {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 12px 14px;
  page-break-inside: avoid;
  break-inside: avoid;
}

.toc-card h4 {
  margin: 0 0 8px 0;
  font-size: 9.5pt;
  color: #0f172a;
  border-bottom: 2px solid #15803d;
  padding-bottom: 4px;
}

.toc-list {
  list-style-type: none;
  padding-left: 0;
  margin: 0;
  font-size: 8.3pt;
}

.toc-list li {
  margin-bottom: 5px;
  line-height: 1.38;
}

.toc-list a {
  color: #15803d;
  font-weight: 600;
  text-decoration: none;
}

.toc-list .toc-range {
  color: #64748b;
  font-family: "Menlo", "DejaVu Sans Mono", Consolas, Monaco, "Courier New", monospace;
  font-size: 7.4pt;
}

.toc-quick-grid {
  margin-top: 14px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}

.toc-quick-box {
  background-color: #f0fdf4;
  border: 1px solid #bbf7d0;
  border-radius: 6px;
  padding: 10px 12px;
  font-size: 8.2pt;
}

.toc-quick-box a {
  color: #14532d;
  font-weight: 700;
  text-decoration: none;
}

.module-section-break {
  page-break-before: always;
  break-before: page;
}
"""


def load_content():
    """Dynamically imports structured English content from scripts/en/content_data.py."""
    en_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "en")
    if en_dir not in sys.path:
        sys.path.insert(0, en_dir)
    from content_data import MODULES, SUMMARY_TEXT, METADATA
    return MODULES, SUMMARY_TEXT, METADATA


def generate_html():
    """Generates the complete HTML5 document combining cover, summary, TOC, questions, and solutions."""
    modules, summary_text, metadata = load_content()
    total_q = sum(len(mod["questions"]) for mod in modules)
    total_sol = sum(len(mod["solutions"]) for mod in modules)
    css_rendered = CSS_STYLES.replace("__TOTAL_Q__", str(total_q))
    html_parts = []
    html_parts.append(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{metadata['title']} - {metadata['subtitle']}</title>
  <style>
{css_rendered}
  </style>
</head>
<body>
""")

    # 1. Cover
    html_parts.append(f"""
  <!-- COVER -->
  <div class="cover" id="cover">
    <div class="badge-spring">{metadata['badge']}</div>
    <h1>{metadata['title_part1']} <span>{metadata['title_part2']}</span></h1>
    <div class="cover-accent-bar"></div>
    <div class="subtitle">{metadata['subtitle']}</div>
    <p style="color: #64748b; font-size: 9.8pt; max-width: 650px; line-height: 1.55;">
      {metadata['description']}
    </p>
    <div class="cover-meta">
      <div class="meta-item">
        <div class="meta-label">Training Volume</div>
        <div class="meta-val">{total_q} Questions + {total_sol} Architectural Solutions</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Evaluated Levels</div>
        <div class="meta-val">Senior, Architect &amp; Staff / Principal</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Topic Coverage</div>
        <div class="meta-val">10 Modules (Core, Patterns, Cloud, Security, System Design)</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Reference Stack</div>
        <div class="meta-val">{metadata['stack']}</div>
      </div>
    </div>
  </div>
""")

    # 2. Executive Summary & Methodology
    html_parts.append(f"""
  <!-- EXECUTIVE SUMMARY -->
  <div class="section-container">
    <div class="section-banner section-banner-first" id="executive-summary">
      <h2>1. Executive Summary &amp; Interview Guide</h2>
      <p>How to practice effectively, structure Software Architect answers, and navigate the curriculum map</p>
    </div>
    {summary_text}
  </div>
""")

    # 3. Interactive Table of Contents (TOC)
    html_parts.append(f"""
  <!-- INTERNAL TABLE OF CONTENTS (TOC) -->
  <div class="section-container toc-section">
    <div class="section-banner section-banner-first" id="table-of-contents">
      <h2>2. Table of Contents (TOC)</h2>
      <p>Interactive internal navigation — also available in the PDF viewer's sidebar bookmarks</p>
    </div>
    <div class="toc-quick-grid">
      <div class="toc-quick-box">
        <strong>Quick Access:</strong> <a href="#executive-summary">&larr; Executive Summary</a> &nbsp;|&nbsp; <a href="#section-questions">Section I: Questions &rarr;</a>
      </div>
      <div class="toc-quick-box">
        <strong>Quick Access:</strong> <a href="#section-solutions">Section II: Solutions &rarr;</a>
      </div>
    </div>
    <div class="toc-grid">
      <div class="toc-card">
        <h4>Section I: {total_q} Interview Questions</h4>
        <ul class="toc-list">
""")
    for mod in modules:
        q_start = mod["questions"][0]["short_num"]
        q_end = mod["questions"][-1]["short_num"]
        html_parts.append(
            f'          <li><a href="#mod-q-{mod["id"]}">{mod["num"]}. {mod["name"]}</a> '
            f'<span class="toc-range">({q_start}–{q_end})</span></li>\n'
        )
    html_parts.append("""        </ul>
      </div>
      <div class="toc-card">
        <h4>Section II: Architectural Solutions</h4>
        <ul class="toc-list">
""")
    for mod in modules:
        s_start = mod["solutions"][0]["short_num"]
        s_end = mod["solutions"][-1]["short_num"]
        html_parts.append(
            f'          <li><a href="#mod-sol-{mod["id"]}">{mod["num"]}. Solutions: {mod["name"]}</a> '
            f'<span class="toc-range">({s_start}–{s_end})</span></li>\n'
        )
    html_parts.append(f"""        </ul>
      </div>
    </div>
    <div class="callout callout-info" style="margin-top: 14px;">
      <div class="callout-title">Dual Navigation (Internal TOC + PDF Sidebar Bookmarks)</div>
      Every question card includes a direct button to its solution, and every solution lets you jump back to the original question or this Table of Contents. Additionally, by opening the <strong>bookmarks / outline sidebar</strong> in your PDF viewer (Adobe Acrobat, Chrome, Preview, Edge, Okular, Evince), you can expand the complete tree of all 10 modules and jump straight to any of the {total_q} questions or {total_sol} solutions.
    </div>
  </div>
""")

    # 4. Section I: Interview Questions
    html_parts.append(f"""
  <!-- SECTION I: QUESTIONS -->
  <div class="section-container">
    <div class="section-banner" id="section-questions">
      <h2>3. Section I: {total_q} Technical Interview Questions</h2>
      <p>Real-world scenarios, design dilemmas, and deep-dive questions for Spring Boot Software Architects</p>
    </div>
""")
    for idx, mod in enumerate(modules):
        break_class = "module-section-break" if idx > 0 else ""
        html_parts.append(f"""
    <div class="{break_class}">
      <div class="module-header" id="mod-q-{mod['id']}">
        <h3>Module {mod['num']}. {mod['name']}</h3>
        <div class="header-actions">
          <span class="module-tag">{mod['tag']}</span>
          <a class="btn-nav btn-nav-toc" href="#table-of-contents">&uarr; TOC</a>
        </div>
      </div>
      <p style="font-size: 8.5pt; color: #475569; margin: 0 0 12px 0;">{mod['description']}</p>
""")
        for q in mod["questions"]:
            lvl_class = f"level-{q['level_class']}"
            html_parts.append(f"""
      <div class="card-question" id="{q['id']}">
        <div class="card-header">
          <h4 class="card-title">{q['num']} {q['title']}</h4>
          <span class="level-badge {lvl_class}">{q['level_label']}</span>
        </div>
        <p><strong>Scenario / Question:</strong> {q['scenario']}</p>
        <p><strong>Key points to cover:</strong></p>
        <ul>
""")
            for pt in q["focus_points"]:
                html_parts.append(f"          <li>{pt}</li>\n")
            html_parts.append(f"""        </ul>
        <div class="callout callout-info">
          <div class="callout-title">What the interviewer evaluates</div>
          {q['interviewer_signal']}
        </div>
        <a class="btn-nav" href="#{q['sol_id']}">View Architectural Solution &rarr;</a>
      </div>
""")
        html_parts.append("    </div>\n")
    html_parts.append("  </div>\n")

    # 5. Section II: Architectural Solutions
    html_parts.append("""
  <!-- SECTION II: SOLUTIONS -->
  <div class="section-container">
    <div class="section-banner" id="section-solutions">
      <h2>4. Section II: Architectural Solutions &amp; Examples</h2>
      <p>Structured answers, patterns, trade-offs, concise Spring Boot 3.x / Java 21+ examples, and red flags</p>
    </div>
""")
    for idx, mod in enumerate(modules):
        break_class = "module-section-break" if idx > 0 else ""
        html_parts.append(f"""
    <div class="{break_class}">
      <div class="module-header" id="mod-sol-{mod['id']}">
        <h3>Module {mod['num']}. Solutions: {mod['name']}</h3>
        <div class="header-actions">
          <span class="module-tag">{mod['tag']}</span>
          <a class="btn-nav btn-nav-toc" href="#table-of-contents">&uarr; TOC</a>
        </div>
      </div>
""")
        for sol in mod["solutions"]:
            lvl_class = f"level-{sol['level_class']}"
            html_parts.append(f"""
      <div class="card-solution" id="{sol['id']}">
        <div class="card-header">
          <h4 class="card-title">{sol['num']} Solution: {sol['title']}</h4>
          <div class="header-actions">
            <span class="level-badge {lvl_class}">{sol['level_label']}</span>
            <a class="btn-nav btn-nav-return" href="#{sol['q_id']}">&larr; Question</a>
          </div>
        </div>
        {sol['content_html']}
      </div>
""")
        html_parts.append("    </div>\n")
    html_parts.append("""
  </div>
</body>
</html>
""")
    return "".join(html_parts)


def build_outline_structure(modules):
    """Builds the hierarchical bookmark tree for the PDF sidebar."""
    total_q = sum(len(mod["questions"]) for mod in modules)
    outlines = [
        {"title": "1. Cover & Metadata", "id": "cover"},
        {"title": "2. Executive Summary & Interview Guide", "id": "executive-summary"},
        {"title": "3. Table of Contents (TOC)", "id": "table-of-contents"},
        {
            "title": f"4. Section I: {total_q} Interview Questions",
            "id": "section-questions",
            "children": []
        },
        {
            "title": "5. Section II: Architectural Solutions",
            "id": "section-solutions",
            "children": []
        }
    ]

    for mod in modules:
        mod_q_node = {
            "title": f"Module {mod['num']}. {mod['name']}",
            "id": f"mod-q-{mod['id']}",
            "children": []
        }
        for q in mod["questions"]:
            mod_q_node["children"].append({
                "title": f"{q['short_num']}. {q['title']} [{q['level_label']}]",
                "id": q["id"]
            })
        outlines[3]["children"].append(mod_q_node)

        mod_sol_node = {
            "title": f"Module {mod['num']}. Solutions: {mod['name']}",
            "id": f"mod-sol-{mod['id']}",
            "children": []
        }
        for sol in mod["solutions"]:
            mod_sol_node["children"].append({
                "title": f"{sol['short_num']}. {sol['title']}",
                "id": sol["id"]
            })
        outlines[4]["children"].append(mod_sol_node)

    return outlines


def parse_cmap(cmap_str):
    mapping = {}
    for line in cmap_str.split('\n'):
        line = line.strip()
        m = re.match(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', line)
        if m:
            src = int(m.group(1), 16)
            dst_hex = m.group(2)
            chars = []
            for j in range(0, len(dst_hex), 4):
                chunk = dst_hex[j:j+4]
                if chunk:
                    chars.append(chr(int(chunk, 16)))
            mapping[src] = ''.join(chars)
        m2 = re.match(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', line)
        if m2:
            s, e, d = int(m2.group(1), 16), int(m2.group(2), 16), int(m2.group(3), 16)
            for code in range(s, e + 1):
                mapping[code] = chr(d + (code - s))
    return mapping


def decode_bt_block(block, cmaps, default_font=None):
    cur_font = default_font
    chars = []
    tokens = re.split(r'(\s+)', block)
    i = 0
    while i < len(tokens):
        tok = tokens[i].strip()
        if re.match(r'^/F\d+$', tok):
            if i + 4 < len(tokens) and tokens[i+4].strip() == 'Tf':
                cur_font = tok
        m = re.match(r'^<([0-9A-Fa-f]+)>$', tok)
        if m and i + 2 < len(tokens) and tokens[i+2].strip() == 'Tj':
            cmap = cmaps.get(cur_font, {})
            chars.append(cmap.get(int(m.group(1), 16), ''))
        i += 1
    return ''.join(chars)


def inject_actualtext_indentation(reader):
    """
    Injects ISO 32000-1 (/ActualText) semantic markup on monospaced code blocks
    directly on reader page objects before writer.append(reader), preserving named
    destinations (/Names -> /Dests) and internal links.
    """
    modified_pages = 0
    total_wrapped = 0

    for page in reader.pages:
        try:
            contents = page.get('/Contents')
            if not contents:
                continue
            contents_obj = contents.get_object()
            data = contents_obj.get_data().decode('latin1')
        except Exception:
            continue

        fonts = page.get('/Resources', {}).get('/Font', {})
        cmaps = {}
        mono_fonts = set()

        for fname, fobj in fonts.items():
            fobj = fobj.get_object()
            if '/ToUnicode' in fobj:
                cmaps[fname] = parse_cmap(fobj['/ToUnicode'].get_data().decode('latin1'))
            widths = fobj.get('/Widths')
            if widths:
                non_zero = set([round(float(w), 1) for w in widths if float(w) > 0])
                if len(non_zero) == 1:
                    mono_fonts.add(fname)
            base_font = str(fobj.get('/BaseFont', ''))
            if any(k in base_font for k in ('Mono', 'Courier', 'Menlo', 'Monaco', 'Consolas')):
                mono_fonts.add(fname)

        if not mono_fonts:
            continue

        bt_blocks = list(re.finditer(r'BT\s*(.*?)\s*ET', data, re.DOTALL))
        code_xs = []
        for m in bt_blocks:
            b = m.group(0)
            fm = re.search(r'(/F\d+)\s+([\d\.]+)\s+Tf', b)
            if fm and fm.group(1) in mono_fonts and float(fm.group(2)) <= 10.5:
                tm_match = re.search(r'1\s+0\s+0\s+-1\s+([\d\.]+)\s+([\d\.]+)\s+Tm', b)
                if tm_match:
                    code_xs.append(float(tm_match.group(1)))

        if not code_xs:
            continue

        pre_xs = [x for x in code_xs if x >= 30.0]
        base_x = min(pre_xs) if pre_xs else min(code_xs)
        char_w = 6.1015625
        for fname in mono_fonts:
            fobj = fonts[fname].get_object()
            widths = fobj.get('/Widths')
            if widths:
                for w in widths:
                    if float(w) > 0:
                        char_w = (float(w) * 10.13) / 1000.0
                        break
                break

        new_data = data
        page_wrapped = 0
        for m in reversed(bt_blocks):
            block = m.group(0)
            f_match = re.search(r'(/F\d+)\s+([\d\.]+)\s+Tf', block)
            if not f_match or f_match.group(1) not in mono_fonts or float(f_match.group(2)) > 10.5:
                continue
            tm_match = re.search(r'1\s+0\s+0\s+-1\s+([\d\.]+)\s+([\d\.]+)\s+Tm', block)
            if not tm_match:
                continue
            x = float(tm_match.group(1))
            txt = decode_bt_block(block, cmaps, default_font=f_match.group(1))
            if not txt.strip():
                continue
            leading_from_txt = len(txt) - len(txt.lstrip(' '))
            leading_from_x = int(round((x - base_x) / char_w)) if x > base_x else 0
            num_spaces = max(leading_from_txt, leading_from_x)
            if num_spaces > 0:
                actual_line = (' ' * num_spaces) + txt.lstrip(' ')
                hex_content = 'FEFF' + actual_line.encode('utf-16-be').hex().upper()
                wrapped = f'/Span <</ActualText <{hex_content}>>> BDC\n{block}\nEMC'
                new_data = new_data[:m.start()] + wrapped + new_data[m.end():]
                page_wrapped += 1

        if page_wrapped > 0:
            contents_obj.set_data(new_data.encode('latin1'))
            modified_pages += 1
            total_wrapped += page_wrapped

    print(f"Injected /ActualText semantic markup on {modified_pages} pages ({total_wrapped} indented lines preserved).")


def add_pdf_bookmarks(pdf_path, modules):
    """Injects the sidebar bookmark tree (Document Outlines) and /ActualText using pypdf."""
    try:
        import pypdf
    except ImportError:
        print("Error: 'pypdf' is not available. Cannot inject bookmarks.")
        return False

    print("Processing PDF with pypdf (/ActualText injection & sidebar bookmarks)...")
    reader = pypdf.PdfReader(pdf_path)
    inject_actualtext_indentation(reader)

    writer = pypdf.PdfWriter(clone_from=reader)
    writer.page_mode = "/UseOutlines"

    def get_page(target_id):
        if not target_id:
            return None
        for key in (target_id, "/" + target_id):
            if key in reader.named_destinations:
                return reader.get_destination_page_number(reader.named_destinations[key])
        return None

    outlines = build_outline_structure(modules)
    outlines[0]["page"] = 0
    outlines[1]["page"] = get_page("executive-summary") or 1
    outlines[2]["page"] = get_page("table-of-contents") or 2
    outlines[3]["page"] = get_page("section-questions") or get_page(f"mod-q-{modules[0]['id']}") or 3
    outlines[4]["page"] = get_page("section-solutions") or get_page(f"mod-sol-{modules[0]['id']}") or 30

    added_count = 0

    def add_items(items, parent=None):
        nonlocal added_count
        for item in items:
            p_num = item.get("page")
            if p_num is None and "id" in item:
                p_num = get_page(item["id"])
            if p_num is not None:
                node = writer.add_outline_item(title=item["title"], page_number=p_num, parent=parent)
                added_count += 1
                if "children" in item:
                    add_items(item["children"], parent=node)

    add_items(outlines)
    print(f"Total sidebar bookmarks added: {added_count}")

    temp_path = pdf_path + ".tmp"
    with open(temp_path, "wb") as f:
        writer.write(f)
    os.replace(temp_path, pdf_path)
    return True


def compile_pdf():
    """Generates HTML and compiles to PDF via Chrome Headless + pypdf."""
    modules, _, _ = load_content()
    os.makedirs(DIST_DIR, exist_ok=True)
    html_content = generate_html()
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML generated successfully at: {HTML_PATH} ({len(html_content):,} chars)")

    chrome_candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/opt/google/chrome/google-chrome",
        "/usr/bin/google-chrome-stable",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser"
    ]
    chrome_bin = None
    for cand in chrome_candidates:
        if os.path.exists(cand):
            chrome_bin = cand
            break
        found = shutil.which(cand)
        if found:
            chrome_bin = found
            break

    if not chrome_bin:
        chrome_bin = "google-chrome-stable"

    cmd = [
        chrome_bin,
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--enable-local-file-accesses",
        "--user-data-dir=/tmp/chrome-user-data-spring-architect-en",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_PATH}",
        f"file://{HTML_PATH}"
    ]
    print(f"Compiling PDF with {chrome_bin} to: {PDF_PATH}...")
    if os.path.exists(PDF_PATH):
        os.remove(PDF_PATH)

    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode == 0 and os.path.exists(PDF_PATH):
        ok = add_pdf_bookmarks(PDF_PATH, modules)
        if not ok:
            return False
        size_kb = os.path.getsize(PDF_PATH) / 1024
        print(f"Success! PDF generated with internal TOC and sidebar bookmarks: {PDF_PATH} ({size_kb:.1f} KB)")
        return True
    else:
        print("Error generating PDF:")
        print(res.stderr)
        return False


if __name__ == "__main__":
    success = compile_pdf()
    sys.exit(0 if success else 1)
