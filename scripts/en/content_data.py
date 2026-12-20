# =============================================================================
# scripts/en/content_data.py
# Metadata, Interview Methodology Guide, and unification of the 10 Modules
# (101 Questions + 101 Solutions for Spring Boot Software Architect)
# =============================================================================
from modules_core_arch import MODULES_CORE_ARCH
from modules_web_data import MODULES_WEB_DATA
from modules_distributed import MODULES_DISTRIBUTED
from modules_resilience_sec import MODULES_RESILIENCE_SEC
from modules_cloud_cases import MODULES_CLOUD_CASES

METADATA = {
    "badge": "Spring Boot · Software Architect Interview Prep",
    "title": "Technical Interview Guide: Spring Boot for Software Architects",
    "title_part1": "101 Technical Interview Questions:",
    "title_part2": "Spring Boot Architect",
    "subtitle": "Bank of 101 Real-World Scenarios, Design Patterns, Distributed Architecture, Spring AI & Solutions with Spring Boot 3.x & Java 21+",
    "description": (
        "Intensive preparation manual for Software Architect technical interviews "
        "in the Spring Boot ecosystem. Combines internal framework fundamentals, "
        "Hexagonal/DDD/Modulith architecture, modern concurrency with Virtual Threads, "
        "advanced persistence, microservices, Event-Driven Architecture, resilience, "
        "enterprise security, cloud-native operations, enterprise Spring AI/RAG integration, "
        "and end-to-end System Design case studies, with bidirectional cross-navigation "
        "and hierarchical sidebar bookmarks."
    ),
    "stack": "Spring Boot 3.3+ · Spring Framework 6 · Spring AI · Java 21 LTS",
    "author": "Software Architecture Interview Workbook",
    "date": "2026"
}

SUMMARY_TEXT = """
<div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px 15px; margin-top: 8px; font-size: 8.5pt; line-height: 1.42;">
  <h3 style="color: #0f172a; margin: 0 0 6px 0; font-size: 10.5pt;">How to Get the Most Out of This Workbook</h3>
  <p style="margin: 0 0 6px 0;">
    In a <strong>Software Architect</strong> technical interview focused on Spring Boot, the interviewer rarely looks for memorized annotation definitions. What they evaluate is your <strong>design judgment</strong>: how you navigate trade-offs, which production risks you anticipate, why you choose one pattern over another, and how you prevent tactical shortcuts from degrading system scalability or maintainability.
  </p>
  <p style="margin: 0 0 5px 0;">
    This document separates the <strong>101 Questions (Section I)</strong> from the <strong>101 Solutions (Section II)</strong> with bidirectional clickable buttons so you can practice in <em>mock-interview mode</em>:
  </p>
  <ol style="margin: 0 0 8px 0; padding-left: 18px;">
    <li style="margin-bottom: 2px;"><strong>Deliver your answer out loud (2–3 min):</strong> Lead with your direct recommendation, state assumptions, explain trade-offs (latency, consistency, operational cost), and mention observability/testing.</li>
    <li style="margin-bottom: 2px;"><strong>Compare with Section II:</strong> Click <em>View Architectural Solution &rarr;</em> to review the structured answer, the concise Spring Boot 3.x / Java 21+ example, the <strong>Architect's Trade-off</strong>, and the <strong>Interview Trap</strong>.</li>
    <li style="margin-bottom: 0;"><strong>Prioritize critical areas:</strong> Use the internal Table of Contents (next page) or the <strong>PDF viewer's sidebar bookmarks</strong> to jump directly to any module, question, or solution.</li>
  </ol>

  <h4 style="color: #14532d; margin: 8px 0 4px 0; font-size: 9.2pt;">Curriculum Map of the 10 Modules (101 Questions)</h4>
  <table style="margin: 4px 0 8px 0; font-size: 7.7pt; line-height: 1.32;">
    <thead>
      <tr>
        <th style="width: 7%; padding: 4px 6px;">Mod.</th>
        <th style="width: 33%; padding: 4px 6px;">Topic Area</th>
        <th style="width: 12%; padding: 4px 6px;">Range</th>
        <th style="width: 48%; padding: 4px 6px;">Primary Interview Focus</th>
      </tr>
    </thead>
    <tbody>
      <tr><td style="padding: 3.5px 6px;"><strong>01</strong></td><td style="padding: 3.5px 6px;">Spring Core, IoC & Internal Patterns</td><td style="padding: 3.5px 6px;"><code>Q01–Q10</code></td><td style="padding: 3.5px 6px;">Bean lifecycle, JDK/CGLIB Proxies, AutoConfig, Scopes, GoF, AOP, AOT/GraalVM</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>02</strong></td><td style="padding: 3.5px 6px;">Clean, Hexagonal, DDD & Modulith</td><td style="padding: 3.5px 6px;"><code>Q11–Q20</code></td><td style="padding: 3.5px 6px;">Ports & Adapters, Modular Monolith, Spring Modulith, Aggregates, ACL, Strangler Fig</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>03</strong></td><td style="padding: 3.5px 6px;">APIs, MVC vs. WebFlux & Concurrency</td><td style="padding: 3.5px 6px;"><code>Q21–Q30</code></td><td style="padding: 3.5px 6px;">Tomcat vs Netty, Virtual Threads (Java 21+), RFC 7807, Idempotency, RestClient, Backpressure</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>04</strong></td><td style="padding: 3.5px 6px;">Persistence, Transactions & Data</td><td style="padding: 3.5px 6px;"><code>Q31–Q40</code></td><td style="padding: 3.5px 6px;"><code>@Transactional</code> traps, N+1, OSIV, HikariCP, Locking, Read Replicas, Zero-Downtime Flyway</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>05</strong></td><td style="padding: 3.5px 6px;">Microservices & Distributed Patterns</td><td style="padding: 3.5px 6px;"><code>Q41–Q50</code></td><td style="padding: 3.5px 6px;">Database-per-Service, Saga, Transactional Outbox + CDC, Gateway/BFF, ShedLock, CAP/PACELC</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>06</strong></td><td style="padding: 3.5px 6px;">Event-Driven Architecture (Kafka / RabbitMQ)</td><td style="padding: 3.5px 6px;"><code>Q51–Q60</code></td><td style="padding: 3.5px 6px;">Kafka vs RabbitMQ, Delivery semantics, Ordering, DLT/Non-Blocking Retries, Schema Registry</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>07</strong></td><td style="padding: 3.5px 6px;">Resilience, Scalability & Caching</td><td style="padding: 3.5px 6px;"><code>Q61–Q70</code></td><td style="padding: 3.5px 6px;">Resilience4j (Circuit Breaker, Bulkhead, Retry+Jitter), Timeouts, Redis/Caffeine L1+L2, Stampede</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>08</strong></td><td style="padding: 3.5px 6px;">Enterprise Security (Spring Security 6)</td><td style="padding: 3.5px 6px;"><code>Q71–Q80</code></td><td style="padding: 3.5px 6px;">SecurityFilterChain, OAuth2/JWT vs Opaque, BFF for SPAs, mTLS/M2M, RBAC/ABAC, OWASP API</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>09</strong></td><td style="padding: 3.5px 6px;">Observability, Cloud-Native & K8s</td><td style="padding: 3.5px 6px;"><code>Q81–Q90</code></td><td style="padding: 3.5px 6px;">Micrometer/OpenTelemetry, Tracing, High cardinality, K8s Probes, JVM in containers, SLOs</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>10</strong></td><td style="padding: 3.5px 6px;">Strategic Testing, Spring AI & System Design</td><td style="padding: 3.5px 6px;"><code>Q91–Q101</code></td><td style="padding: 3.5px 6px;">Testcontainers, Contract Testing, ArchUnit, Spring AI/RAG + 6 System Design Case Studies</td></tr>
    </tbody>
  </table>

  <h4 style="color: #14532d; margin: 8px 0 4px 0; font-size: 9.2pt;">Difficulty Levels (Badges)</h4>
  <ul style="margin: 0; padding-left: 18px; font-size: 8.1pt;">
    <li style="margin-bottom: 2px;"><span class="level-badge level-senior">Senior</span> Solid command of Spring Boot fundamentals, common production pitfalls, and clean design practices.</li>
    <li style="margin-bottom: 2px;"><span class="level-badge level-architect">Architect</span> Pattern selection, justification of systemic trade-offs, and design of resilient, secure solutions.</li>
    <li style="margin-bottom: 0;"><span class="level-badge level-staff">Staff / Principal</span> High-impact distributed and organizational decisions (consistency at scale, zero-downtime migrations, and System Design).</li>
  </ul>
</div>
"""

MODULES = (
    MODULES_CORE_ARCH
    + MODULES_WEB_DATA
    + MODULES_DISTRIBUTED
    + MODULES_RESILIENCE_SEC
    + MODULES_CLOUD_CASES
)
