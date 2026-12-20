![Principal Image](./dist/linkedin-cover.png)

# Technical Interview Guide: Spring Boot for Software Architects (101 Questions & Solutions)

A4 PDF technical workbook designed to prepare for **Software Architect** technical interviews focused on **Spring Boot 3.x and Java 21+**, available in both **English** and **Spanish**.

## Generated Artifacts (`dist/`)

- **English PDF (with clickable internal TOC and 227 sidebar bookmarks)**: `dist/spring-boot-architect-interview-workbook_en.pdf`
- **English HTML5 source**: `dist/spring-boot-architect-interview-workbook_en.html`
- **Spanish PDF (with clickable internal TOC and 227 sidebar bookmarks)**: `dist/spring-boot-architect-interview-workbook.pdf`
- **Spanish HTML5 source**: `dist/spring-boot-architect-interview-workbook.html`
- **LinkedIn Cover Image (English)**: `dist/linkedin-cover.png`

## Document Structure (10 Modules · 101 Questions + 101 Solutions)

| Module | Topic Area | Range | Source File (EN / ES) |
| :---: | :--- | :---: | :--- |
| **01** | Spring Core, IoC & Internal Patterns | `Q01–Q10` | `scripts/en/modules_core_arch.py` / `scripts/modules_core_arch.py` |
| **02** | Clean Architecture, Hexagonal, DDD & Modulith | `Q11–Q20` | `scripts/en/modules_core_arch.py` / `scripts/modules_core_arch.py` |
| **03** | APIs, Spring MVC vs. WebFlux & Modern Concurrency | `Q21–Q30` | `scripts/en/modules_web_data.py` / `scripts/modules_web_data.py` |
| **04** | Persistence, Transactions & Data Consistency | `Q31–Q40` | `scripts/en/modules_web_data.py` / `scripts/modules_web_data.py` |
| **05** | Microservices & Distributed Systems Patterns | `Q41–Q50` | `scripts/en/modules_distributed.py` / `scripts/modules_distributed.py` |
| **06** | Event-Driven Architecture & Messaging (Kafka / RabbitMQ) | `Q51–Q60` | `scripts/en/modules_distributed.py` / `scripts/modules_distributed.py` |
| **07** | Resilience, Scalability & Caching Strategies | `Q61–Q70` | `scripts/en/modules_resilience_sec.py` / `scripts/modules_resilience_sec.py` |
| **08** | Enterprise Security (Spring Security 6, OAuth2/OIDC) | `Q71–Q80` | `scripts/en/modules_resilience_sec.py` / `scripts/modules_resilience_sec.py` |
| **09** | Observability, Operability & Cloud-Native / Kubernetes | `Q81–Q90` | `scripts/en/modules_cloud_cases.py` / `scripts/modules_cloud_cases.py` |
| **10** | Strategic Testing, Governance, Spring AI & System Design Case Studies | `Q91–Q101` | `scripts/en/modules_cloud_cases.py` / `scripts/modules_cloud_cases.py` |

## Key PDF Features

- **Interactive Internal Table of Contents (TOC)**: two-column layout with clickable links to every module in Section I (Questions) and Section II (Solutions), plus a `↑ TOC` button in every module header.
- **External Sidebar Bookmarks (Document Outlines)**: 227 hierarchical bookmarks injected via `pypdf` (`Section -> Module -> Question/Solution`) with the viewer configured to open with `/UseOutlines`.
- **Bidirectional Cross-Navigation**: each question includes a direct link to its solution (`View Architectural Solution →`), and each solution includes a return button (`← Question`).
- **Preserved Code Indentation on Copy**: ISO 32000-1 (`/ActualText`) semantic markup injected into code blocks to preserve Java/YAML/ASCII indentation when copying or extracting text.

## How to Regenerate and Verify the PDFs

### Requirements
- Python 3 with `pypdf` installed
- Google Chrome or Chromium (for headless `--print-to-pdf` rendering)
- `pdftotext` (`poppler-utils`, optional for verifying indentation extraction)

### Commands

```bash
# 1. Generate the English HTML and compile the PDF (in dist/)
python3 scripts/generate_html_pdf_en.py

# 2. Verify English integrity (101/101 Q&A, HTML/PDF links, 227 bookmarks, indentation)
python3 scripts/verify_workbook_en.py

# 3. Generate the Spanish HTML and compile the PDF (in dist/)
python3 scripts/generate_html_pdf.py

# 4. Verify Spanish integrity
python3 scripts/verify_workbook.py
```
