# =============================================================================
# scripts/en/modules_web_data.py
# Modules 3 and 4: APIs, Modern Concurrency (Q21-Q30) and Persistence,
# Transactions & Data Consistency (Q31-Q40) for Spring Boot Architect.
# =============================================================================

MODULE_APIS_CONCURRENCY = {
    "id": "apis-concurrency",
    "num": "3",
    "name": "APIs, Spring MVC vs. WebFlux & Modern Concurrency",
    "tag": "Q21–Q30 · APIs & Virtual Threads",
    "description": (
        "Designing resilient HTTP/REST contracts, safe API evolution, and selecting the right "
        "execution model in Spring Boot 3.3+. Contrasts Spring MVC, reactive WebFlux, and Java 21+ "
        "Virtual Threads alongside idempotency, streaming, pagination, and controlled asynchrony patterns."
    ),
    "questions": [
        {
            "id": "q-021",
            "sol_id": "sol-021",
            "num": "Q21 (3.1):",
            "short_num": "Q21",
            "title": "Spring MVC (Tomcat) vs. Spring WebFlux (Netty Event Loop)",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A team proposes migrating all microservices of a digital bank from Spring MVC to "
                "Spring WebFlux to handle peaks of 15,000 requests/second, even though 80% of them "
                "query Oracle via JPA/JDBC and call legacy blocking libraries. As a Software Architect, "
                "how do you evaluate this proposal, what architectural risks do you identify, and in "
                "what real-world cases would you actually justify WebFlux?"
            ),
            "focus_points": [
                "Structural difference between Tomcat's thread-per-request model and Netty's non-blocking Event Loop.",
                "Impact of blocking calls (JDBC, synchronous SDKs) on Event Loop threads and proper use of Schedulers.boundedElastic().",
                "Objective criteria for adopting WebFlux (API Gateways, high fan-out BFFs, SSE/WebSockets) over MVC."
            ],
            "interviewer_signal": (
                "Evaluates whether you debunk the 'reactive is always faster' myth, understand Little's Law, "
                "and protect the team from accidental complexity in debugging and blocking stacks."
            ),
        },
        {
            "id": "q-022",
            "sol_id": "sol-022",
            "num": "Q22 (3.2):",
            "short_num": "Q22",
            "title": "Virtual Threads (Java 21+) in Spring Boot 3.2+: Pinning & Sizing",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "You enabled spring.threads.virtual.enabled=true in a Spring Boot 3.3 microservice on "
                "Java 21 serving high-concurrency I/O-bound workloads. After deploying under load, you "
                "observe P99 latency spikes, saturated carrier threads, and collapse of the PostgreSQL "
                "connection pool. How do you diagnose and resolve these issues?"
            ),
            "focus_points": [
                "When Virtual Threads replace WebFlux for I/O-bound workloads while keeping imperative code.",
                "Causes of carrier thread pinning (synchronized blocks with internal I/O, JNI) and mitigation with ReentrantLock and -Djdk.tracePinnedThreads.",
                "Why high ingress concurrency requires explicit concurrency control (Semaphore / Bulkhead) toward bounded downstream resources."
            ],
            "interviewer_signal": (
                "Looks for real production mastery of Project Loom: understanding that Virtual Threads "
                "increase I/O throughput—not CPU or database capacity—and knowing how to hunt down pinning."
            ),
        },
        {
            "id": "q-023",
            "sol_id": "sol-023",
            "num": "Q23 (3.3):",
            "short_num": "Q23",
            "title": "Enterprise Global Error Handling with @RestControllerAdvice & RFC 7807",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Your 25 microservices return inconsistent error formats: some expose Hibernate stack "
                "traces, others return HTTP 200 with an error=true field, and others drop the traceId. "
                "Design a corporate error-handling standard using @RestControllerAdvice and "
                "ProblemDetail (RFC 7807 / RFC 9457) in Spring Boot 3."
            ),
            "focus_points": [
                "ProblemDetail structure (type, title, status, detail, instance) and extension properties (errorCode, traceId, fieldErrors).",
                "Enabling spring.mvc.problemdetails.enabled=true and extending ResponseEntityExceptionHandler.",
                "Clean mapping of domain exceptions to semantic HTTP status codes (400, 409, 422, 503) without leaking internal details."
            ],
            "interviewer_signal": (
                "Values API contract governance, secure-by-default design (no internal leakage), and "
                "idiomatic use of Spring Framework 6's native capabilities."
            ),
        },
        {
            "id": "q-024",
            "sol_id": "sol-024",
            "num": "Q24 (3.4):",
            "short_num": "Q24",
            "title": "REST API Versioning, Deprecation & Expand & Contract Evolution",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A public invoicing API consumed by mobile apps (which take months to update) and B2B "
                "partners needs to restructure its address object and split a monetary field into amount "
                "and currency. What versioning strategy and deprecation policy would you design to "
                "prevent breaking changes?"
            ),
            "focus_points": [
                "Architectural comparison: URI versioning (/v1/), Custom Header, and Media Type / Content Negotiation (Accept).",
                "Applying the Expand & Contract pattern for additive changes without proliferating major versions.",
                "Lifecycle governance: Deprecation and Sunset headers (RFC 8594), per-consumer telemetry, and retirement windows."
            ],
            "interviewer_signal": (
                "Measures pragmatic judgment: a strong architect avoids unnecessary versioning through "
                "backward-compatible evolution and only bumps major versions for unavoidable breaking changes."
            ),
        },
        {
            "id": "q-025",
            "sol_id": "sol-025",
            "num": "Q25 (3.5):",
            "short_num": "Q25",
            "title": "Designing Idempotent Endpoints with Idempotency-Key for Critical Operations",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "In a Spring Boot payment service, network timeouts on mobile clients trigger automatic "
                "retries of POST /v1/payments, resulting in duplicate charges. Design a robust "
                "Idempotency-Key mechanism that withstands simultaneous concurrent requests and partial "
                "failures."
            ),
            "focus_points": [
                "Atomic key storage (DB PK/Unique constraint or distributed lock) scoped to tenant/user and a payload hash.",
                "State management (IN_PROGRESS, COMPLETED, FAILED): returning 409/425 on concurrent in-flight requests and 422 if the payload changes for the same key.",
                "Transactional persistence of the serialized response, TTL policy, and atomicity alongside the business side effect."
            ],
            "interviewer_signal": (
                "Evaluates distributed systems thinking: distinguishing a naive cache from an atomic "
                "state machine resilient to race conditions and retries with mismatched payloads."
            ),
        },
        {
            "id": "q-026",
            "sol_id": "sol-026",
            "num": "Q26 (3.6):",
            "short_num": "Q26",
            "title": "Modern HTTP Clients: RestClient vs. WebClient vs. @HttpExchange",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "You are defining the base microservice archetype in Spring Boot 3.3 with Java 21. "
                "Several teams still use RestTemplate without configured timeouts, others bring WebClient "
                "with .block() into MVC services, and some request OpenFeign. Which HTTP client do you "
                "standardize on, and what mandatory network configuration do you enforce?"
            ),
            "focus_points": [
                "Technical comparison between RestClient (fluent synchronous), WebClient (reactive), and declarative @HttpExchange interfaces.",
                "Replacing RestTemplate and OpenFeign with HTTP Interfaces backed by RestClient or WebClient.",
                "Mandatory configuration of connectTimeout, readTimeout, HTTP connection pooling (Apache HttpClient 5 / Jetty / Reactor Netty), and observability propagation."
            ],
            "interviewer_signal": (
                "Checks up-to-date Spring Boot 3.2+ knowledge and operational discipline: no HTTP client "
                "should ever reach production with infinite timeouts or unbounded connection pools."
            ),
        },
        {
            "id": "q-027",
            "sol_id": "sol-027",
            "num": "Q27 (3.7):",
            "short_num": "Q27",
            "title": "Backpressure in WebFlux & High-Volume Streaming Without OOM",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A reporting service must export up to 2 million financial transactions in NDJSON/CSV "
                "format to clients on slow network connections. The current implementation loads a List "
                "into memory and triggers OutOfMemoryError under concurrency. How do you design safe "
                "streaming in both WebFlux and Spring MVC?"
            ),
            "focus_points": [
                "Backpressure mechanics in Reactive Streams (downstream request(n)) and safe operators (limitRate, onBackpressureBuffer/Drop).",
                "End-to-end streaming from the database (R2DBC or JDBC cursor with fetchSize) through Flux/SSE or StreamingResponseBody in MVC.",
                "Write timeout control, client disconnect detection, and preventing cursor leaks."
            ],
            "interviewer_signal": (
                "Verifies whether you understand that streaming requires the entire pipeline "
                "(DB &rarr; service &rarr; network) to operate in streaming mode, not just changing the controller return type."
            ),
        },
        {
            "id": "q-028",
            "sol_id": "sol-028",
            "num": "Q28 (3.8):",
            "short_num": "Q28",
            "title": "Pagination at Scale: Offset Pagination vs. Keyset/Cursor Pagination",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A GET /v1/orders endpoint uses Spring Data Pageable (OFFSET/LIMIT) over a table with "
                "80 million rows. Consumers traversing deep pages experience 12-second latencies and "
                "duplicate or skipped records as new orders arrive. How do you redesign pagination, and "
                "what trade-offs do you negotiate with product?"
            ),
            "focus_points": [
                "Why OFFSET N scans and discards N rows (O(N)) and why full COUNT(*) penalizes performance on massive tables.",
                "Designing Keyset/Cursor Pagination with deterministic ordering (created_at, id), a composite index, and an opaque Base64 cursor.",
                "Using Slice&lt;T&gt; vs. Page&lt;T&gt; in Spring Data and the trade-off of losing direct jumps to arbitrary page numbers."
            ],
            "interviewer_signal": (
                "Evaluates the connection between API design and SQL engine performance, plus the ability "
                "to negotiate UX trade-offs (infinite scroll / next page) with stakeholders."
            ),
        },
        {
            "id": "q-029",
            "sol_id": "sol-029",
            "num": "Q29 (3.9):",
            "short_num": "Q29",
            "title": "Protocol Selection: REST/JSON vs. gRPC vs. GraphQL in Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "You are architecting an e-commerce platform consisting of mobile apps, a web portal "
                "rich in aggregated views, external B2B integrations, and an internal mesh of 18 "
                "latency-sensitive Spring Boot microservices. How would you assign REST, gRPC, and "
                "GraphQL to each boundary, and what operational risks would you mitigate?"
            ),
            "focus_points": [
                "Selection criteria: latency/binary serialization (Protobuf over HTTP/2), strict contracts, HTTP caching, and query flexibility.",
                "Hybrid architecture: REST for public APIs, GraphQL (Spring for GraphQL) in the BFF with DataLoader against N+1, and gRPC for internal East-West traffic.",
                "Operational challenges: L7 load balancing for gRPC/HTTP2, query depth/complexity limits in GraphQL, and schema governance."
            ],
            "interviewer_signal": (
                "Looks for contextual judgment and architectural maturity: avoiding hype-driven single-protocol "
                "choices and anticipating infrastructure and observability implications."
            ),
        },
        {
            "id": "q-030",
            "sol_id": "sol-030",
            "num": "Q30 (3.10):",
            "short_num": "Q30",
            "title": "Production Asynchrony with @Async: Executors, Context & Exceptions",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A microservice uses @EnableAsync and @Async to send background notifications and audit "
                "records. In production you observe unbounded thread creation, missing traceId and "
                "authenticated user in logs, and silent failures nobody monitors. How do you harden "
                "this asynchronous architecture?"
            ),
            "focus_points": [
                "Why SimpleAsyncTaskExecutor is dangerous and how to configure a bounded ThreadPoolTaskExecutor (or Virtual Threads) with an explicit rejection policy.",
                "Context propagation (MDC, SecurityContext, Micrometer Observation) via TaskDecorator.",
                "Error handling in void methods with AsyncUncaughtExceptionHandler vs. CompletableFuture, and the limits of @Async compared to persistent queues."
            ],
            "interviewer_signal": (
                "Distinguishes knowing how to slap @Async on a method from operating asynchronous execution "
                "in production with traceability, backpressure, and real delivery guarantees."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-021",
            "q_id": "q-021",
            "num": "S21 (3.1):",
            "short_num": "S21",
            "title": "Spring MVC (Tomcat) vs. Spring WebFlux (Netty Event Loop)",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> I would reject a wholesale migration to Spring WebFlux as long as 80% of dependencies remain blocking (Oracle/JPA/JDBC). WebFlux does not make a single request faster; it optimizes memory footprint and concurrency through non-blocking I/O over a small pool of <strong>Event Loop</strong> threads (typically 1 per CPU core). If a Netty thread blocks waiting on a JDBC query, it stalls hundreds of concurrent requests and triggers a catastrophic drop in throughput.</p>
<table>
  <thead>
    <tr><th>Dimension</th><th>Spring MVC (Tomcat)</th><th>Spring WebFlux (Netty)</th></tr>
  </thead>
  <tbody>
    <tr><td>Threading model</td><td>Thread-per-request (~200 OS thread pool or Virtual Threads)</td><td>Non-blocking Event Loop (~N threads = CPU cores)</td></tr>
    <tr><td>Data stack</td><td>JPA/Hibernate, JDBC, synchronous clients</td><td>Requires a 100% reactive stack (R2DBC, Mongo Reactive, WebClient)</td></tr>
    <tr><td>Operational complexity</td><td>Low; clear stack traces, standard debugging</td><td>High; Project Reactor learning curve, reactive context, complex tracing</td></tr>
    <tr><td>Optimal use case</td><td>CRUD/DDD microservices backed by relational DBs</td><td>API Gateways (Spring Cloud Gateway), fan-out BFFs, SSE/streaming</td></tr>
  </tbody>
</table>
<p>If a reactive component must unavoidably invoke blocking code, it must be explicitly isolated onto <code>Schedulers.boundedElastic()</code>, with <strong>BlockHound</strong> enabled in integration tests to catch accidental blocking calls on <code>non-blocking</code> threads.</p>
<pre><code>// Defensive isolation when WebFlux must call a blocking library
public Mono&lt;AccountBalance&gt; fetchLegacyBalance(String accountId) {
  return Mono.fromCallable(() -&gt; legacyOracleDao.findBalance(accountId))
      .subscribeOn(Schedulers.boundedElastic())
      .timeout(Duration.ofSeconds(2))
      .onErrorResume(TimeoutException.class,
          ex -&gt; Mono.error(new UpstreamTimeoutException(accountId, ex)));
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>With Java 21+ and Virtual Threads, Spring MVC handles the vast majority of I/O-bound workloads at a fraction of WebFlux's cognitive overhead. Reserve WebFlux for edge infrastructure (Gateways), high-fan-out aggregators, or streaming pipelines needing native backpressure.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Claiming that "WebFlux lowers database latency" or wrapping JPA repositories with <code>Mono.just(repo.findAll())</code> — that executes the blocking query eagerly on the calling Event Loop thread.</div>
""",
        },
        {
            "id": "sol-022",
            "q_id": "q-022",
            "num": "S22 (3.2):",
            "short_num": "S22",
            "title": "Virtual Threads (Java 21+) in Spring Boot 3.2+: Pinning & Sizing",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Virtual Threads (Project Loom) let you scale heavily I/O-bound Spring MVC applications while keeping imperative code, replacing WebFlux whenever advanced reactive composition or stream backpressure is not required. However, removing Tomcat's platform-thread cap immediately shifts the bottleneck to two fronts: <strong>carrier thread pinning</strong> and <strong>downstream resource saturation</strong> (HikariCP, external APIs).</p>
<ul>
  <li><strong>Diagnosing Pinning (Java 21–23):</strong> When a Virtual Thread performs blocking I/O inside a <code>synchronized</code> block or a JNI call, it remains <em>pinned</em> to its ForkJoinPool <em>carrier thread</em>. Detect this in staging with <code>-Djdk.tracePinnedThreads=short</code> and JFR <code>jdk.VirtualThreadPinned</code> events. Mitigate by replacing <code>synchronized</code> with <code>ReentrantLock</code> and upgrading legacy JDBC drivers/libraries (in Java 24, JEP 491 resolves most monitor pinning).</li>
  <li><strong>Protecting PostgreSQL &amp; downstream services:</strong> Never "pool" Virtual Threads; instead, cap concurrency toward finite resources using a <code>Semaphore</code> (or Resilience4j Bulkhead) so thousands of virtual threads do not pile up waiting on HikariCP connections.</li>
  <li><strong>Watch out for <code>ThreadLocal</code>:</strong> Heavy objects stored in <code>ThreadLocal</code> multiply across thousands of virtual threads; migrate to <code>ScopedValue</code> where possible.</li>
</ul>
<pre><code>// Replacing synchronized with ReentrantLock + Semaphore as a bulkhead
public class PaymentGatewayClient {
  private final ReentrantLock lock = new ReentrantLock();
  private final Semaphore concurrencyLimit = new Semaphore(64);

  public Receipt charge(ChargeCmd cmd) throws InterruptedException {
    concurrencyLimit.acquire();
    try {
      lock.lock();
      try {
        return restClient.post().uri("/charges").body(cmd)
            .retrieve().body(Receipt.class);
      } finally {
        lock.unlock();
      }
    } finally {
      concurrencyLimit.release();
    }
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Enabling <code>spring.threads.virtual.enabled=true</code> delivers high ROI for I/O-bound imperative services, but demands load testing with JFR to audit pinning, <code>ThreadLocal</code> memory growth, and connection limits to databases and external APIs.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Claiming that Virtual Threads speed up CPU-bound workloads (cryptography, compression) or creating a <code>FixedThreadPool</code> of Virtual Threads: virtual threads must never be pooled, and CPU-bound throughput remains bounded by physical cores.</div>
""",
        },
        {
            "id": "sol-023",
            "q_id": "q-023",
            "num": "S23 (3.3):",
            "short_num": "S23",
            "title": "Enterprise Global Error Handling with @RestControllerAdvice & RFC 7807",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In Spring Boot 3 / Spring Framework 6, the standard error contract should follow <strong>RFC 7807 (updated by RFC 9457)</strong> via the native <code>ProblemDetail</code> class with MIME type <code>application/problem+json</code>. This unifies the client experience, eliminates ad-hoc error shapes, and centralizes observability through a shared corporate starter containing a base <code>@RestControllerAdvice</code>.</p>
<ul>
  <li><strong>Baseline configuration:</strong> Enable <code>spring.mvc.problemdetails.enabled=true</code> (or <code>spring.webflux.problemdetails.enabled=true</code>) and extend <code>ResponseEntityExceptionHandler</code> so framework errors (malformed JSON, unsupported HTTP methods, Bean Validation failures) are handled automatically.</li>
  <li><strong>Domain taxonomy:</strong> Define a domain exception hierarchy carrying a stable error code (<code>errorCode</code>) mapped to semantic HTTP status codes (<code>400</code> syntax, <code>422</code> business rule/validation, <code>409</code> state/concurrency conflict, <code>503</code> downstream outage).</li>
  <li><strong>Security &amp; traceability:</strong> For unhandled exceptions (<code>500</code>), log the full stack trace with <code>traceId</code>, but return a generic message to the caller without leaking SQL, table names, or Java class names.</li>
</ul>
<pre><code>@RestControllerAdvice
public class GlobalExceptionHandler extends ResponseEntityExceptionHandler {

  @ExceptionHandler(InsufficientFundsException.class)
  ProblemDetail handleBusiness(InsufficientFundsException ex,
                               HttpServletRequest req) {
    ProblemDetail pd = ProblemDetail.forStatusAndDetail(
        HttpStatus.UNPROCESSABLE_ENTITY, ex.getPublicMessage());
    pd.setType(URI.create("https://api.bank.io/errors/insufficient-funds"));
    pd.setTitle("Insufficient funds");
    pd.setInstance(URI.create(req.getRequestURI()));
    pd.setProperty("errorCode", "PAY-422-01");
    pd.setProperty("traceId", MDC.get("traceId"));
    pd.setProperty("timestamp", Instant.now());
    return pd;
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Including a stable <code>errorCode</code> and structured <code>fieldErrors</code> as <code>ProblemDetail</code> extensions lets frontend clients localize messages without coupling to free-text <code>detail</code> strings, while staying strictly compliant with RFC 9457.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Returning <code>ex.getMessage()</code> directly in a catch-all <code>Exception.class</code> handler or returning HTTP 200 with error payloads: it breaks caches, API Gateway HTTP metrics, circuit breakers, and opens information-disclosure vulnerabilities (OWASP API3/API8).</div>
""",
        },
        {
            "id": "sol-024",
            "q_id": "q-024",
            "num": "S24 (3.4):",
            "short_num": "S24",
            "title": "REST API Versioning, Deprecation & Expand & Contract Evolution",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The best versioning strategy is to <strong>minimize major versions</strong> through backward-compatible evolution (<strong>Expand &amp; Contract</strong>). For the address restructure and monetary field split, first add the new optional fields (<code>money: {amount, currency}</code> and <code>structuredAddress</code>) while continuing to populate the legacy fields in parallel; only promote a new major version (<code>v2</code>) when an unavoidable semantic breaking change occurs.</p>
<table>
  <thead>
    <tr><th>Strategy</th><th>Pros</th><th>Cons</th></tr>
  </thead>
  <tbody>
    <tr><td>URI (<code>/v1/invoices</code>)</td><td>Explicit, CDN-cacheable, easy to route and debug</td><td>Changes the resource URI; temptation to duplicate controllers</td></tr>
    <tr><td>Header (<code>API-Version: 2</code>)</td><td>Clean URIs, granular per-endpoint versioning</td><td>Requires <code>Vary</code> header tuning on caches; less visible in browsers</td></tr>
    <tr><td>Media Type (<code>Accept: application/vnd.acme.v2+json</code>)</td><td>True to REST (representation negotiation)</td><td>Higher friction for B2B clients, gateways, and OpenAPI tooling</td></tr>
  </tbody>
</table>
<p>For public APIs serving mobile apps and B2B partners, <strong>major-version URI versioning</strong> (<code>/v1/</code>) paired with versionless additive evolution is the most pragmatic standard. Retiring <code>v1</code> is governed via standard <strong>RFC 8594</strong> headers (<code>Deprecation</code>, <code>Sunset</code>, <code>Link</code>) and per-<code>client_id</code> telemetry.</p>
<pre><code>@GetMapping("/v1/invoices/{id}")
public ResponseEntity&lt;InvoiceV1Dto&gt; getInvoiceV1(@PathVariable String id) {
  InvoiceV1Dto body = invoiceFacade.findAsV1(id);
  return ResponseEntity.ok()
      .header("Deprecation", "true")
      .header("Sunset", "Wed, 31 Dec 2026 23:59:59 GMT")
      .header("Link",
          "&lt;https://api.acme.io/v2/invoices&gt;; rel=\"successor-version\"")
      .body(body);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Maintain a single domain model and a single application layer; confine versioning to ingress/egress adapters and DTOs (Anti-Corruption Layer) and cap active versions to at most two simultaneously (N and N-1) under a contractual support policy.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Embedding minor/patch versions in URLs (<code>/v1.3.2/</code>) or cloning the entire service and repository layers per version: it balloons technical debt and causes silent divergence of business rules across versions.</div>
""",
        },
        {
            "id": "sol-025",
            "q_id": "q-025",
            "num": "S25 (3.5):",
            "short_num": "S25",
            "title": "Designing Idempotent Endpoints with Idempotency-Key for Critical Operations",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Guaranteeing strict idempotency on <code>POST /v1/payments</code> under retries and concurrency requires a <strong>transactional idempotency ledger</strong> backed by a database unique constraint (<code>UNIQUE(tenant_id, idempotency_key)</code>) and an explicit state machine: <code>IN_PROGRESS</code>, <code>COMPLETED</code>, and <code>FAILED</code>.</p>
<ul>
  <li><strong>Step 1 (Atomic reservation):</strong> Upon receiving the client-generated <code>Idempotency-Key</code> (UUIDv4/v7), compute a canonical SHA-256 hash of the payload and execute an <code>INSERT</code> into <code>idempotency_keys</code> in state <code>IN_PROGRESS</code>. On a duplicate-key conflict, read the existing record.</li>
  <li><strong>Step 2 (Collision handling):</strong> If <code>request_hash</code> differs from the original, reject with <code>422 Unprocessable Entity</code> (improper key reuse). If the state is <code>IN_PROGRESS</code>, return <code>409 Conflict</code> with <code>Retry-After</code>. If <code>COMPLETED</code>, replay the exact stored <code>http_status</code> and <code>response_body</code>.</li>
  <li><strong>Step 3 (Atomic completion &amp; recovery):</strong> Commit the payment and the transition to <code>COMPLETED</code> within the same local transaction (or via the Outbox pattern when calling an external gateway). A <code>locked_until</code> timestamp enables recovery of orphaned keys if a pod crashes mid-flight, and a TTL (e.g., 24–72h) purges expired records.</li>
</ul>
<pre><code>@Transactional
public PaymentResponse executeIdempotent(String tenantId, String key,
    PaymentRequest req) {
  String hash = hashService.sha256(req);
  Optional&lt;IdempotencyRecord&gt; existing =
      idempotencyRepo.findByTenantAndKeyForUpdate(tenantId, key);
  if (existing.isPresent()) {
    IdempotencyRecord rec = existing.get();
    if (!rec.requestHash().equals(hash)) {
      throw new IdempotencyPayloadMismatchException(key);
    }
    if (rec.isInProgress()) throw new ConcurrentRequestException(key);
    return rec.deserializeResponse(PaymentResponse.class);
  }
  idempotencyRepo.insertInProgress(tenantId, key, hash);
  PaymentResponse res = paymentCore.process(req);
  idempotencyRepo.markCompleted(tenantId, key, 201, res);
  return res;
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Using PostgreSQL with a <code>UNIQUE</code> constraint inside the same transaction as the financial ledger eliminates the consistency gap of an isolated Redis cache, at the cost of one lightweight extra write on the primary database.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Implementing idempotency with a plain Redis <code>GET</code> followed by <code>SET</code> without atomicity or payload-hash validation: under two simultaneous requests, both pass the check and trigger a double charge.</div>
""",
        },
        {
            "id": "sol-026",
            "q_id": "q-026",
            "num": "S26 (3.6):",
            "short_num": "S26",
            "title": "Modern HTTP Clients: RestClient vs. WebClient vs. @HttpExchange",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In Spring Boot 3.2+ with Java 21 and Spring MVC (especially with Virtual Threads), the recommended standard is <strong><code>RestClient</code></strong> as the fluent synchronous engine paired with <strong>HTTP Interfaces (<code>@HttpExchange</code>)</strong> to declare strongly typed contracts without boilerplate or third-party dependencies like OpenFeign. Reserve <code>WebClient</code> for reactive WebFlux services or asynchronous streaming flows, always avoiding unnecessary <code>WebClient.block()</code> calls in MVC.</p>
<ul>
  <li><strong>Mandatory network configuration:</strong> Never run the default <code>SimpleClientHttpRequestFactory</code> in production without pooling or timeouts. Wire <strong>Apache HttpClient 5</strong> or <strong>JDK HttpClient</strong> with explicit <code>connectTimeout</code> (e.g., 1–2s), <code>readTimeout</code> (e.g., 3–5s), max connections per route, and keep-alive policies.</li>
  <li><strong>Automatic observability:</strong> Always build from the auto-configured <code>RestClient.Builder</code> bean so W3C trace propagation (Micrometer Tracing) and <code>http.client.requests</code> metrics are inherited automatically.</li>
</ul>
<pre><code>@HttpExchange("/v1/customers")
public interface CustomerApi {
  @GetExchange("/{id}")
  CustomerDto findById(@PathVariable String id);
}

@Bean
CustomerApi customerApi(RestClient.Builder builder) {
  var factory = new JdkClientHttpRequestFactory(
      HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(2)).build());
  factory.setReadTimeout(Duration.ofSeconds(4));
  RestClient client = builder.baseUrl("https://customers.internal")
      .requestFactory(factory).build();
  var proxy = HttpServiceProxyFactory.builderFor(
      RestClientAdapter.create(client)).build();
  return proxy.createClient(CustomerApi.class);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div><code>@HttpExchange</code> interfaces deliver OpenFeign's declarative ergonomics natively in Spring Framework 6, are AOT/GraalVM-ready, and decouple the contract from the underlying transport (letting you swap between <code>RestClient</code> and <code>WebClient</code> without touching the interface).</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Instantiating <code>RestClient.create()</code> manually inside a service instead of injecting <code>RestClient.Builder</code>: you lose Micrometer instrumentation, client metrics, distributed tracing, and centralized corporate timeouts.</div>
""",
        },
        {
            "id": "sol-027",
            "q_id": "q-027",
            "num": "S27 (3.7):",
            "short_num": "S27",
            "title": "Backpressure in WebFlux & High-Volume Streaming Without OOM",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Preventing <code>OutOfMemoryError</code> when exporting 2 million rows requires <strong>end-to-end streaming</strong> with constant O(1) memory, from the database cursor all the way to the HTTP socket, enforcing flow control (<em>backpressure</em>) so a slow consumer can never exhaust server heap.</p>
<ul>
  <li><strong>In Spring WebFlux:</strong> Use R2DBC returning a <code>Flux&lt;MovementDto&gt;</code> serialized as <code>application/x-ndjson</code> or <code>text/event-stream</code> (SSE). Reactor applies native <em>backpressure</em> by propagating <code>request(n)</code> signals from Netty's write buffer down to the R2DBC driver; bound prefetching with <code>limitRate(256)</code> and never materialize the stream with <code>collectList()</code>.</li>
  <li><strong>In Spring MVC (with JDBC):</strong> Use <code>StreamingResponseBody</code> paired with <code>JdbcClient</code> / <code>JdbcTemplate</code> in streaming mode (in PostgreSQL this requires <code>autocommit=false</code> and <code>setFetchSize(500)</code> to activate a server-side cursor instead of buffering the entire <code>ResultSet</code> in memory), flushing periodically and handling <code>ClientAbortException</code> cleanly.</li>
</ul>
<pre><code>// WebFlux approach: NDJSON streaming with backpressure and bounded prefetch
@GetMapping(value = "/v1/movements/export",
    produces = MediaType.APPLICATION_NDJSON_VALUE)
public Flux&lt;MovementDto&gt; exportMovements(@RequestParam String accountId) {
  return movementR2dbcRepo.findByAccountId(accountId)
      .limitRate(256)
      .map(MovementDto::from)
      .doOnCancel(() -&gt; log.info("Export cancelled by client"));
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>For multi-minute exports spanning millions of rows, synchronous HTTP streaming ties up long-lived connections and is brittle against network drops; beyond a certain volume threshold, offer an <strong>asynchronous export</strong> (a background job streaming to S3/GCS and returning a resumable presigned URL).</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Using Spring Data JPA's <code>Stream&lt;Entity&gt;</code> without <code>@Transactional(readOnly = true)</code> and periodic <code>entityManager.detach()</code>/<code>clear()</code>: the <em>Persistence Context</em> retains all 2 million entities in the first-level cache and still triggers an <code>OutOfMemoryError</code>.</div>
""",
        },
        {
            "id": "sol-028",
            "q_id": "q-028",
            "num": "S28 (3.8):",
            "short_num": "S28",
            "title": "Pagination at Scale: Offset Pagination vs. Keyset/Cursor Pagination",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r'''
<p><strong>Architectural Answer:</strong> On an 80-million-row table, <code>OFFSET N LIMIT M</code> forces the SQL engine to scan and discard the first <code>N</code> rows on every request (O(N) complexity), degrading deep pages to seconds. Furthermore, <code>Page&lt;T&gt;</code> fires a costly second <code>COUNT(*)</code> query, and concurrent inserts shift the window, causing duplicates or skipped rows. The architectural solution is <strong>Keyset (Cursor) Pagination</strong>.</p>
<ul>
  <li><strong>SQL &amp; index design:</strong> Order by a deterministic unique key such as <code>(created_at DESC, id DESC)</code> backed by a matching composite index. Query using tuple comparison <code>(created_at, id) &lt; (:lastCreatedAt, :lastId)</code> and request <code>limit + 1</code> rows to determine <code>hasNext</code> without running <code>COUNT(*)</code>.</li>
  <li><strong>Clean API contract:</strong> Encode <code>(createdAt, id)</code> inside an opaque Base64URL <code>nextCursor</code> (optionally HMAC-signed) so internal columns are never exposed or tampered with by clients.</li>
  <li><strong>Spring Data 3.1+:</strong> Use <code>ScrollPosition.keyset()</code> with <code>Window&lt;T&gt;</code> or explicit JPQL/native queries; if product still requires bounded offset pagination, switch to <code>Slice&lt;T&gt;</code> (avoids <code>COUNT(*)</code>) and cap the maximum offset (e.g., 10,000).</li>
</ul>
<pre><code>@Query("""
    SELECT o FROM Order o
    WHERE (o.createdAt &lt; :createdAt)
       OR (o.createdAt = :createdAt AND o.id &lt; :id)
    ORDER BY o.createdAt DESC, o.id DESC
    """)
List&lt;Order&gt; findNextPage(@Param("createdAt") Instant createdAt,
                         @Param("id") UUID id,
                         Pageable limitPlusOne);</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Keyset Pagination guarantees constant O(log N) latency and stability under concurrent writes, but sacrifices jumping directly to "page 47" and exact total counts. Negotiate with product to replace numbered paginators with "Next / Previous" or infinite scroll paired with approximate totals if needed.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Ordering solely by <code>created_at</code> without a unique tie-breaker (<code>id</code>): two orders sharing the same timestamp will be permanently skipped or duplicated across page boundaries.</div>
''',
        },
        {
            "id": "sol-029",
            "q_id": "q-029",
            "num": "S29 (3.9):",
            "short_num": "S29",
            "title": "Protocol Selection: REST/JSON vs. gRPC vs. GraphQL in Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In a mature platform, no single protocol wins everywhere; each boundary adopts the protocol aligned with its latency, contract, caching, and client-variability constraints:</p>
<table>
  <thead>
    <tr><th>Boundary</th><th>Protocol</th><th>Architectural Justification</th></tr>
  </thead>
  <tbody>
    <tr><td>Public / B2B APIs</td><td><strong>REST / JSON</strong></td><td>Ubiquity, OpenAPI, native HTTP/CDN caching, and low integration friction.</td></tr>
    <tr><td>Web / Mobile BFF</td><td><strong>GraphQL</strong></td><td>Eliminates over-fetching/under-fetching across rich views aggregating multiple domains.</td></tr>
    <tr><td>Internal East-West traffic</td><td><strong>gRPC (Protobuf/HTTP2)</strong></td><td>Compact binary serialization, low latency, strict contracts, and bidirectional streaming.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>GraphQL risks &amp; mitigations (Spring for GraphQL):</strong> Solve the N+1 problem with <code>@BatchMapping</code> / <code>DataLoader</code>, and protect against DoS attacks by enforcing query depth limits (<code>MaxQueryDepthInstrumentation</code>), complexity budgets, and <em>persisted queries</em>.</li>
  <li><strong>gRPC risks &amp; mitigations:</strong> Because HTTP/2 multiplexes RPCs over a single TCP connection, L4 load balancers fail to distribute traffic evenly; use <strong>L7 load balancing</strong> (Envoy/Istio or gRPC client-side DNS/xDS balancing) and strict Protobuf compatibility governance (never reuse field numbers).</li>
</ul>
<pre><code>// Spring for GraphQL: mitigating N+1 in a BFF with @BatchMapping
@Controller
public class OrderGraphQlController {
  @BatchMapping(typeName = "Order", field = "customer")
  public Map&lt;Order, CustomerDto&gt; customers(List&lt;Order&gt; orders) {
    Set&lt;UUID&gt; ids = orders.stream().map(Order::customerId).collect(toSet());
    Map&lt;UUID, CustomerDto&gt; byId = customerGrpcClient.findBatch(ids);
    return orders.stream().collect(
        toMap(o -&gt; o, o -&gt; byId.get(o.customerId())));
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Running all three protocols increases operational overhead (tooling, mocks, gateways, observability). Start with REST across the board, introduce gRPC only where profiling proves serialization/streaming latency is critical, and restrict GraphQL to the BFF serving heterogeneous clients.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Exposing gRPC directly to external partners or using GraphQL for synchronous backend-to-backend microservice calls: it breaks bounded-context decoupling and complicates standard HTTP caching and rate limiting.</div>
""",
        },
        {
            "id": "sol-030",
            "q_id": "q-030",
            "num": "S30 (3.10):",
            "short_num": "S30",
            "title": "Production Asynchrony with @Async: Executors, Context & Exceptions",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> By default, when no custom <code>TaskExecutor</code> is defined (or multiple exist without declaring a primary via <code>AsyncConfigurer</code>), Spring can fall back to <code>SimpleAsyncTaskExecutor</code>, which spawns a brand-new unbounded thread per task, exhausting memory and CPU. Operating <code>@Async</code> safely in production requires four pillars:</p>
<ul>
  <li><strong>Bounded, named pool:</strong> Configure a dedicated <code>ThreadPoolTaskExecutor</code> (or semaphore-bounded Virtual Threads) with explicit <code>corePoolSize</code>, <code>maxPoolSize</code>, bounded <code>queueCapacity</code>, <code>waitForTasksToCompleteOnShutdown(true)</code>, and an explicit <code>RejectedExecutionHandler</code> (<code>AbortPolicy</code> + alerting, or <code>CallerRunsPolicy</code> for backpressure).</li>
  <li><strong>Context propagation:</strong> Register a <code>TaskDecorator</code> (or Spring 6.1+'s <code>ContextPropagatingTaskDecorator</code> with Micrometer Context Propagation) that captures and restores <code>MDC</code>, <code>SecurityContext</code>, and the <em>Trace Context</em>, always clearing them in a <code>finally</code> block.</li>
  <li><strong>Error handling:</strong> Prefer returning <code>CompletableFuture&lt;T&gt;</code> when callers need to observe failures; for <code>void</code> methods, implement <code>AsyncUncaughtExceptionHandler</code> wired to metrics and alerts.</li>
</ul>
<pre><code>@Configuration @EnableAsync
public class AsyncConfig implements AsyncConfigurer {
  @Bean(name = "auditExecutor")
  public ThreadPoolTaskExecutor auditExecutor() {
    ThreadPoolTaskExecutor ex = new ThreadPoolTaskExecutor();
    ex.setCorePoolSize(4);
    ex.setMaxPoolSize(16);
    ex.setQueueCapacity(200);
    ex.setThreadNamePrefix("audit-async-");
    ex.setTaskDecorator(new ContextPropagatingTaskDecorator());
    ex.setRejectedExecutionHandler(new ThreadPoolExecutor.AbortPolicy());
    ex.setWaitForTasksToCompleteOnShutdown(true);
    ex.initialize();
    return ex;
  }

  @Override
  public AsyncUncaughtExceptionHandler getAsyncUncaughtExceptionHandler() {
    return (err, method, params) -&gt;
        log.error("@Async failure in {}", method.getName(), err);
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div><code>@Async</code> is volatile in memory: if the pod crashes or OOMs, queued tasks are lost. Use it only for best-effort auxiliary work; for notifications or audits requiring <em>at-least-once</em> delivery, persist the event via <strong>Transactional Outbox</strong> and a durable broker (Kafka/RabbitMQ).</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Calling an <code>@Async</code> method from another method in the same class (<em>self-invocation</em>): just like <code>@Transactional</code>, Spring's AOP proxy is bypassed and execution runs completely synchronously on the caller's thread.</div>
""",
        },
    ],
}

MODULE_PERSISTENCE_TRANSACTIONS = {
    "id": "persistence-transactions",
    "num": "4",
    "name": "Persistence, Transactions & Data Consistency",
    "tag": "Q31–Q40 · JPA, SQL & Transactions",
    "description": (
        "Deep mastery of Spring Data JPA, transactional boundaries, HikariCP sizing, and concurrency "
        "control in relational databases. Covers read/write splitting, explicit SQL with JdbcClient/jOOQ, "
        "zero-downtime migrations, and multi-tenancy."
    ),
    "questions": [
        {
            "id": "q-031",
            "sol_id": "sol-031",
            "num": "Q31 (4.1):",
            "short_num": "Q31",
            "title": "Critical @Transactional Pitfalls in Spring Boot",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "In an invoicing service you uncover three production incidents: (1) a checked exception "
                "leaves partial data committed without rollback, (2) a @Transactional method called from "
                "within the same class ignores the transaction, and (3) a latency spike in an external "
                "tax API exhausts all database connections. How do you explain and fix each case?"
            ),
            "focus_points": [
                "Default rollback rule (RuntimeException and Error only) and configuring rollbackFor.",
                "AOP proxy mechanics (JDK/CGLIB): why self-invocation and private methods fail.",
                "Danger of running HTTP/external I/O inside an open transaction and refactoring with TransactionTemplate."
            ],
            "interviewer_signal": (
                "Verifies real mastery of Spring's transactional proxy and architectural discipline to "
                "keep transactions as short and network-free as possible."
            ),
        },
        {
            "id": "q-032",
            "sol_id": "sol-032",
            "num": "Q32 (4.2):",
            "short_num": "Q32",
            "title": "Transaction Propagation, Isolation & Pool Exhaustion with REQUIRES_NEW",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A bank transfer flow runs a primary transaction and invokes an audit service annotated "
                "with @Transactional(propagation = REQUIRES_NEW) so the attempt record persists even if "
                "the transfer rolls back. Under high load, the application hits a connection-pool "
                "deadlock. Why does this happen, and how do you design propagation and isolation properly?"
            ),
            "focus_points": [
                "Semantics and use cases of REQUIRED, REQUIRES_NEW, NESTED (savepoints), and MANDATORY.",
                "Why REQUIRES_NEW holds a second simultaneous physical connection per thread and can cause pool starvation/deadlock.",
                "Choosing isolation levels (READ_COMMITTED, REPEATABLE_READ, SERIALIZABLE) against anomalies (non-repeatable read, phantom, write skew)."
            ],
            "interviewer_signal": (
                "Evaluates whether you understand how Spring logical transactions map to physical "
                "HikariCP connections, and can distinguish real SQL isolation anomalies."
            ),
        },
        {
            "id": "q-033",
            "sol_id": "sol-033",
            "num": "Q33 (4.3):",
            "short_num": "Q33",
            "title": "Architecturally Detecting & Eliminating the N+1 Problem in JPA/Hibernate",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "An endpoint listing 100 orders with their line items and customer details takes 4.5 "
                "seconds and fires over 200 SELECT statements in PostgreSQL. How do you automatically "
                "catch N+1 regressions in CI/CD, and how do you choose between JOIN FETCH, @EntityGraph, "
                "DTO Projections, and @BatchSize depending on the scenario?"
            ),
            "focus_points": [
                "Proactive detection: datasource-proxy / QuickPerf / query-count assertions in tests and Hibernate Statistics.",
                "Limitations of JOIN FETCH with multiple collections (MultipleBagFetchException) and in-memory pagination (HHH90003004).",
                "Choosing between DTO projections, two-step queries (paginated IDs + fetch), and @BatchSize."
            ],
            "interviewer_signal": (
                "Looks for practical knowledge of Hibernate traps (paginated JOIN FETCH, Cartesian "
                "products) and a culture of preventing N+1 regressions in automated test pipelines."
            ),
        },
        {
            "id": "q-034",
            "sol_id": "sol-034",
            "num": "Q34 (4.4):",
            "short_num": "Q34",
            "title": "Open Session in View (OSIV) Anti-Pattern & Clean Lazy Loading Management",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "While auditing production microservices, you notice the startup warning "
                "'spring.jpa.open-in-view is enabled by default'. Developers are afraid to disable it "
                "because LazyInitializationException appears during JSON serialization. Why does an "
                "architect mandate disabling it, and what is the clean refactoring plan?"
            ),
            "focus_points": [
                "What OpenEntityManagerInViewInterceptor does and how it holds DB connections during JSON rendering or subsequent calls.",
                "Performance risks: hidden SQL queries in the web layer, implicit auto-commit, and HikariCP exhaustion.",
                "Clean architectural fix: decoupled DTOs, explicit fetch plans inside the service transaction, and crisp boundaries."
            ],
            "interviewer_signal": (
                "Measures classic Spring Boot architectural judgment: decoupling the persistence model "
                "from the API contract and explicitly controlling connection lifecycles."
            ),
        },
        {
            "id": "q-035",
            "sol_id": "sol-035",
            "num": "Q35 (4.5):",
            "short_num": "Q35",
            "title": "HikariCP Pool Sizing & Critical Pool Metrics in Microservices",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "To fix 'Connection is not available' errors, a team raised HikariCP's maximum-pool-size "
                "to 150 connections per pod across 12 replicas hitting a 16-vCPU PostgreSQL instance. "
                "The result was a complete database outage. Explain why this happened, how you size the "
                "pool properly, and which metrics you monitor."
            ),
            "focus_points": [
                "Sizing principle based on physical DB cores and I/O (HikariCP guideline: (cores * 2) + effective_spindle_count) divided across all replicas.",
                "Context-switching thrashing, lock contention, and per-connection RAM overhead in PostgreSQL (and the role of PgBouncer/RDS Proxy).",
                "Key Micrometer metrics: hikaricp.connections.pending, hikaricp.connections.acquire, active vs. max, plus connectionTimeout and maxLifetime tuning."
            ],
            "interviewer_signal": (
                "Evaluates distributed capacity-planning skills: understanding that the connection budget "
                "is global at the database, not local to a single microservice pod."
            ),
        },
        {
            "id": "q-036",
            "sol_id": "sol-036",
            "num": "Q36 (4.6):",
            "short_num": "Q36",
            "title": "Concurrency Control: Optimistic vs. Pessimistic Locking & SKIP LOCKED",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "You own two critical PostgreSQL flows: (A) concurrent editing of catalog records by "
                "human operators, and (B) flash-sale inventory reservation where 500 users compete for "
                "the last 20 units, plus background workers polling a pending-jobs table. What locking "
                "strategy do you apply in each case?"
            ),
            "focus_points": [
                "Optimistic Locking with @Version: low overhead under low contention, handling OptimisticLockingFailureException, and bounded retries.",
                "Pessimistic Locking (@Lock(PESSIMISTIC_WRITE) / SELECT FOR UPDATE) and conditional atomic updates (UPDATE ... WHERE stock &gt;= :qty) under high contention.",
                "Concurrent SQL queue pattern with SELECT FOR UPDATE SKIP LOCKED to avoid worker-on-worker blocking."
            ],
            "interviewer_signal": (
                "Values precision in choosing between optimistic, pessimistic, and atomic updates based "
                "on contention rate, avoiding deadlocks and retry storms."
            ),
        },
        {
            "id": "q-037",
            "sol_id": "sol-037",
            "num": "Q37 (4.7):",
            "short_num": "Q37",
            "title": "Read/Write Splitting (Read Replicas) & Lightweight CQRS in Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A SaaS platform has a 90% read / 10% write ratio and its primary PostgreSQL instance "
                "sits at 85% CPU. You plan to route reads to Read Replicas via AbstractRoutingDataSource "
                "and @Transactional(readOnly = true), but users complain they do not immediately see "
                "their own changes (replication lag). How do you design this?"
            ),
            "focus_points": [
                "Classic Spring pitfall: requiring LazyConnectionDataSourceProxy to defer connection acquisition until the readOnly context is set.",
                "Mitigating replication lag: Read-Your-Own-Writes (routing to primary right after a write or via LSN token), and keeping critical reads on primary.",
                "Evolving to lightweight CQRS (dedicated read models) when physical replica routing is no longer enough."
            ],
            "interviewer_signal": (
                "Checks real-world experience with AbstractRoutingDataSource (especially the critical "
                "LazyConnectionDataSourceProxy detail) and awareness of eventual consistency on replicas."
            ),
        },
        {
            "id": "q-038",
            "sol_id": "sol-038",
            "num": "Q38 (4.8):",
            "short_num": "Q38",
            "title": "Spring Data JPA vs. JdbcClient / jOOQ: Persistence Selection Criteria",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A financial settlement service must run three workloads: transactional CRUD on complex "
                "aggregates, bulk batch ingestion of 500,000 rows per hour, and analytical queries using "
                "PostgreSQL Window Functions and CTEs. Would you use JPA exclusively or combine it with "
                "JdbcClient / jOOQ? Justify your architectural criteria."
            ),
            "focus_points": [
                "JPA/Hibernate strengths: DDD aggregate management, dirty checking, small transactional graphs, and CRUD productivity.",
                "JPA weaknesses in massive batching (Persistence Context overhead, IDENTITY strategy disabling JDBC batching) and complex analytical SQL.",
                "Advantages of JdbcClient (Spring 6.1+) for lightweight direct SQL and jOOQ for type-safe dynamic queries compiled against the real schema."
            ],
            "interviewer_signal": (
                "Looks for architectural pragmatism: rejecting dogma ('JPA for everything' or 'JPA is "
                "evil') and designing controlled polyglot persistence within the same microservice."
            ),
        },
        {
            "id": "q-039",
            "sol_id": "sol-039",
            "num": "Q39 (4.9):",
            "short_num": "Q39",
            "title": "Zero-Downtime Migrations with Flyway/Liquibase: Expand-Migrate-Contract",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "You need to rename a column, split a field, and add a NOT NULL constraint on a "
                "100-million-row production table with zero downtime during a Kubernetes Rolling Update "
                "(where v1 and v2 pods coexist). How do you design the Flyway/Liquibase migrations and "
                "deployment sequence?"
            ),
            "focus_points": [
                "The phases of Expand-Migrate-Contract (dual-write, bounded batch backfill, read cutover, and deferred cleanup).",
                "Preventing destructive DDL locks in PostgreSQL: CREATE INDEX CONCURRENTLY, lock_timeout, and CHECK (...) NOT VALID + VALIDATE CONSTRAINT.",
                "Why migrations should not run concurrently from multiple pods at startup, but rather in a controlled init/release job."
            ],
            "interviewer_signal": (
                "Evaluates 24/7 production mindset: N/N-1 compatibility between code and schema, "
                "knowledge of real DDL lock modes, and decoupling deployment from migration."
            ),
        },
        {
            "id": "q-040",
            "sol_id": "sol-040",
            "num": "Q40 (4.10):",
            "short_num": "Q40",
            "title": "Multi-Tenancy in Spring Boot: Isolation Strategies & TenantContext",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "You are designing a B2B SaaS platform in Spring Boot hosting 3,000 SMBs and 15 large "
                "enterprise banks with strict regulatory isolation requirements. Which multi-tenancy "
                "architecture (Database-per-tenant, Schema-per-tenant, Discriminator/RLS) do you propose, "
                "and how do you guarantee zero cross-tenant data leaks across threads, caches, and async tasks?"
            ),
            "focus_points": [
                "Model comparison (Database-per-tenant, Schema-per-tenant, Shared Schema + @TenantId / PostgreSQL Row-Level Security) and the hybrid model (pool + silo).",
                "Safe TenantContext propagation from JWT/Header to Hibernate CurrentTenantIdentifierResolver, MDC, caches, and @Async/Kafka.",
                "Defense in depth: mandatory ThreadLocal cleanup in a filter finally block and PostgreSQL RLS to guard even native queries."
            ],
            "interviewer_signal": (
                "Evaluates real-scale SaaS design (operational cost, N-schema migrations, noisy neighbor) "
                "and layered security to prevent cross-tenant data leaks."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-031",
            "q_id": "q-031",
            "num": "S31 (4.1):",
            "short_num": "S31",
            "title": "Critical @Transactional Pitfalls in Spring Boot",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> All three incidents stem from how Spring's <code>@Transactional</code> AOP interceptor works and from poorly drawn transaction boundaries:</p>
<ul>
  <li><strong>1. Checked exceptions without rollback:</strong> For historical EJB/Spring reasons, <code>@Transactional</code> only rolls back on <code>RuntimeException</code> and <code>Error</code>. If code throws a checked <code>Exception</code> (e.g., <code>TaxValidationException</code>), Spring <em>commits</em> prior changes. Fix this by using unchecked domain exceptions or declaring <code>rollbackFor = Exception.class</code> explicitly.</li>
  <li><strong>2. Self-invocation &amp; visibility:</strong> Spring enforces transactions via proxies (CGLIB by default in Boot). Calling <code>this.internalTxMethod()</code> or annotating <code>private</code> methods bypasses the proxy and silently ignores the annotation. The clean fix is extracting the collaborator into another service bean or using <code>TransactionTemplate</code>.</li>
  <li><strong>3. HTTP calls inside an open transaction:</strong> Keeping a transaction open during an external API call pins a HikariCP JDBC connection (and potentially row locks) for the entire network round-trip. Fix this by moving the HTTP call outside the transaction and scoping the DB write tightly with <code>TransactionTemplate</code> (or the Outbox pattern if consistency is required).</li>
</ul>
<pre><code>@Service
public class InvoiceService {
  private final TaxApiClient taxClient;
  private final TransactionTemplate txTemplate;
  private final InvoiceRepository invoiceRepo;

  public Invoice issue(InvoiceCommand cmd) {
    // 1. External call OUTSIDE any DB transaction
    TaxQuote quote = taxClient.calculate(cmd.items());
    // 2. Short transaction strictly scoped to persistence
    return txTemplate.execute(status -&gt; {
      Invoice inv = Invoice.create(cmd, quote);
      return invoiceRepo.save(inv);
    });
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Using programmatic <code>TransactionTemplate</code> in complex orchestrators removes AOP proxy magic, eliminates self-invocation bugs, and makes the exact start and end of JDBC connection retention explicit.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Catching a <code>RuntimeException</code> inside a <code>@Transactional</code> method without rethrowing it (or calling <code>setRollbackOnly()</code>) while assuming a rollback occurred, or trying to patch self-invocation by self-injecting the bean with <code>@Lazy</code> instead of fixing the design.</div>
""",
        },
        {
            "id": "sol-032",
            "q_id": "q-032",
            "num": "S32 (4.2):",
            "short_num": "S32",
            "title": "Transaction Propagation, Isolation & Pool Exhaustion with REQUIRES_NEW",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The pool deadlock happens because <code>Propagation.REQUIRES_NEW</code> <strong>suspends the outer transaction while keeping its JDBC connection pinned</strong> and requests a second physical connection from HikariCP on the same thread. If the pool has size 20 and 20 concurrent requests each acquire their first connection before calling the audit service, all 20 block waiting for a 21st connection that will never be released (<em>pool starvation deadlock</em>).</p>
<table>
  <thead>
    <tr><th>Propagation</th><th>Behavior</th><th>Real-World Use Case</th></tr>
  </thead>
  <tbody>
    <tr><td><code>REQUIRED</code></td><td>Joins the active transaction or starts a new one</td><td>Standard for 95% of business operations</td></tr>
    <tr><td><code>REQUIRES_NEW</code></td><td>Suspends the current tx and opens a new physical connection/tx</td><td>Independent auditing (only with a dedicated pool or outside the tx)</td></tr>
    <tr><td><code>NESTED</code></td><td>Creates a <code>SAVEPOINT</code> on the same connection</td><td>Partial rollback of an optional step without opening a second connection</td></tr>
    <tr><td><code>MANDATORY</code></td><td>Requires an active tx; throws an exception if none exists</td><td>Internal components that must never run in auto-commit mode</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Fixing the audit deadlock:</strong> Move the audit call outside the primary transaction (or route auditing to a separate <code>DataSource</code>/pool, or publish an event handled by <code>@TransactionalEventListener(phase = AFTER_COMPLETION)</code>).</li>
  <li><strong>Isolation levels:</strong> <code>READ_COMMITTED</code> (PostgreSQL default) prevents dirty reads with maximum concurrency; <code>REPEATABLE_READ</code> guarantees a consistent snapshot for reports/calculations (and prevents phantom reads under PostgreSQL MVCC); <code>SERIALIZABLE</code> eliminates <em>write skew</em> at the cost of serialization failures (<code>40001</code>) that require retries.</li>
</ul>
<pre><code>// Safe alternative to REQUIRES_NEW without doubling connections per thread
public TransferReceipt transfer(TransferCmd cmd) {
  try {
    return transferTxService.executeDebitCredit(cmd); // REQUIRED
  } finally {
    // Runs after the primary transaction's connection is released
    auditService.recordAttempt(cmd); // Independent REQUIRED
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>If you genuinely need nested <code>REQUIRES_NEW</code>, you must mathematically guarantee <code>maxPoolSize &gt; maxConcurrentThreads</code> or use a separate connection pool; otherwise, pool deadlock under traffic spikes is guaranteed.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Assuming <code>Propagation.NESTED</code> works out of the box with standard JPA/Hibernate: <code>JpaTransactionManager</code> does not support nested savepoints by default (that is supported by <code>DataSourceTransactionManager</code> / JDBC).</div>
""",
        },
        {
            "id": "sol-033",
            "q_id": "q-033",
            "num": "S33 (4.3):",
            "short_num": "S33",
            "title": "Architecturally Detecting & Eliminating the N+1 Problem in JPA/Hibernate",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The N+1 problem occurs when one query fetches <code>N</code> root entities and traversing <code>LAZY</code> associations (or JPA's default-<code>EAGER</code> <code>@ManyToOne</code> relationships) fires an extra query per row. An architect tackles this on two fronts: <strong>automated detection in CI</strong> and <strong>intentional read-path design</strong>.</p>
<ul>
  <li><strong>Automated detection:</strong> Instrument the <code>DataSource</code> in integration tests using <code>datasource-proxy</code> (e.g., <code>db-util</code> / <code>SQLStatementCountValidator</code>) to assert the exact <code>SELECT</code> count per use case, and alert in staging via <code>hibernate.generate_statistics=true</code>.</li>
  <li><strong>Resolution strategies:</strong>
    <ul>
      <li><strong>DTO Projections (preferred for reads):</strong> Fetch only the needed columns into Java records or interface projections, bypassing the <em>Persistence Context</em> and <em>dirty checking</em>.</li>
      <li><strong><code>@EntityGraph</code> / <code>JOIN FETCH</code>:</strong> Useful when mutating entities with a single child association. <strong>Warning:</strong> never combine collection <code>JOIN FETCH</code> (<code>@OneToMany</code>) with <code>Pageable</code>, as Hibernate loads the entire result set and paginates in memory (<code>HHH90003004</code>); and never fetch two <code>List</code> collections simultaneously (<code>MultipleBagFetchException</code>).</li>
      <li><strong>Two-step query or <code>@BatchSize(size = 50)</code>:</strong> For paginated collections, paginate only the IDs first, then run a <code>JOIN FETCH</code> with <code>WHERE o.id IN (:ids)</code>; or set <code>hibernate.default_batch_fetch_size=50</code> as a safety net.</li>
    </ul>
  </li>
</ul>
<pre><code>public interface OrderRepository extends JpaRepository&lt;Order, UUID&gt; {
  // Step 1: true SQL pagination on IDs only
  @Query("SELECT o.id FROM Order o WHERE o.status = :status")
  Page&lt;UUID&gt; findIdsByStatus(@Param("status") Status status, Pageable page);

  // Step 2: full load in 1 query, avoiding in-memory pagination
  @EntityGraph(attributePaths = {"customer", "items"})
  List&lt;Order&gt; findWithDetailsByIdIn(Collection&lt;UUID&gt; ids);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Always override every <code>@ManyToOne</code> and <code>@OneToOne</code> association to <code>FetchType.LAZY</code> (JPA defaults them to <code>EAGER</code>) and define the fetch graph explicitly per use case to avoid hidden joins and wasted reads.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Proposing <code>FetchType.EAGER</code> to "fix N+1": it worsens the problem in JPQL queries (Hibernate still issues extra selects) and causes massive over-fetching in flows that never touch those associations.</div>
""",
        },
        {
            "id": "sol-034",
            "q_id": "q-034",
            "num": "S34 (4.4):",
            "short_num": "S34",
            "title": "Open Session in View (OSIV) Anti-Pattern & Clean Lazy Loading Management",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In Spring Boot, <code>spring.jpa.open-in-view</code> defaults to <code>true</code> for backward compatibility. This registers <code>OpenEntityManagerInViewInterceptor</code>, which opens an <code>EntityManager</code> at the start of the HTTP request and keeps it alive until Jackson finishes serializing the JSON response. In high-traffic production systems this is a severe anti-pattern that an architect must mandate disabling (<code>open-in-view: false</code>).</p>
<ul>
  <li><strong>Why it hurts production:</strong> (1) Pins the JDBC connection during external service calls or slow client serialization, exhausting HikariCP; (2) fires hidden SQL queries (N+1) in <em>auto-commit</em> mode during JSON serialization outside any transaction; (3) couples the REST API contract directly to the physical JPA entity graph.</li>
  <li><strong>Clean refactoring plan:</strong>
    <ul>
      <li>Never return JPA entities from a <code>@RestController</code>; always map to <strong>immutable DTOs (Java Records)</strong> inside the service's <code>@Transactional(readOnly = true)</code> boundary.</li>
      <li>Use direct repository <strong>DTO Projections</strong> or <code>@EntityGraph</code> / <code>JOIN FETCH</code> to explicitly load only the associations required by that endpoint.</li>
      <li>Migrate incrementally by running integration tests with <code>spring.jpa.open-in-view=false</code> to surface every web-layer lazy-loading dependency before going to production.</li>
    </ul>
  </li>
</ul>
<pre><code># application.yml: mandatory opt-out in production services
spring:
  jpa:
    open-in-view: false

// Service: explicit fetch boundary and DTO mapping inside the tx
@Transactional(readOnly = true)
public OrderSummaryDto getOrderSummary(UUID id) {
  Order order = orderRepo.findWithItemsById(id)
      .orElseThrow(() -&gt; new OrderNotFoundException(id));
  return OrderSummaryDto.from(order);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Disabling OSIV introduces slightly more explicit code to define projections and per-use-case fetch graphs, but in return makes SQL query counts, HikariCP utilization, and independent API contract evolution 100% predictable.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Fixing <code>LazyInitializationException</code> by scattering <code>Hibernate.initialize()</code> everywhere, enabling <code>hibernate.enable_lazy_load_no_trans=true</code> (even worse: opens and closes a temporary connection per getter), or flipping associations to <code>EAGER</code>.</div>
""",
        },
        {
            "id": "sol-035",
            "q_id": "q-035",
            "num": "S35 (4.5):",
            "short_num": "S35",
            "title": "HikariCP Pool Sizing & Critical Pool Metrics in Microservices",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Configuring 150 connections × 12 pods equals <strong>1,800 concurrent connections</strong> against a 16-vCPU PostgreSQL instance. In PostgreSQL, every connection is an OS process (~5–10 MB base RAM plus work memory); when hundreds of queries run concurrently on 16 cores, the server enters <strong>thrashing</strong> due to OS scheduler context switches, <em>LWLock/Spinlock</em> contention, and a sharp throughput collapse (<em>Universal Scalability Law</em>).</p>
<ul>
  <li><strong>Principled sizing:</strong> As a baseline rule (official HikariCP/PostgreSQL guidance), the global optimum of active DB connections is near <code>(DB_cores * 2) + effective_spindle_count</code> (on modern SSDs, roughly 2× to 4× the DB core count—i.e., ~32–64 active concurrent connections on 16 vCPUs).</li>
  <li><strong>Dividing across replicas &amp; external pooling:</strong> With 12 pods, each pod should run a small pool (e.g., <code>maximum-pool-size: 8–12</code>). When scaling across many microservices/replicas (Kubernetes autoscaling or serverless), introduce a transaction-mode external multiplexer such as <strong>PgBouncer</strong> or <strong>AWS RDS Proxy</strong>.</li>
  <li><strong>Essential observability (Micrometer):</strong> Alert on sustained <code>hikaricp.connections.pending &gt; 0</code>, <code>hikaricp.connections.acquire</code> (wait time), <code>hikaricp.connections.usage</code> (slow transactions), and <code>hikaricp.connections.timeout</code>.</li>
</ul>
<pre><code>spring:
  datasource:
    hikari:
      pool-name: orders-hikari-pool
      maximum-pool-size: 10
      minimum-idle: 10              # Fixed pool avoids TCP handshake spikes
      connection-timeout: 3000      # Fail fast (3s) instead of queuing 30s
      max-lifetime: 1500000         # 25m (below firewall/DB idle timeout)
      leak-detection-threshold: 5000 # Log stack trace if held &gt;5s</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>A small pool with an aggressive <code>connection-timeout</code> (2–3s) shields the database and fails fast into upstream circuit breakers; when connections run dry, the root cause is almost always long transactions or missing indexes—not a pool that is too small.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Raising <code>maximum-pool-size</code> as the knee-jerk response to <code>SQLTransientConnectionException</code> without first checking <code>hikaricp.connections.usage</code>, HTTP calls inside <code>@Transactional</code>, or the SQL engine's <code>max_connections</code> ceiling.</div>
""",
        },
        {
            "id": "sol-036",
            "q_id": "q-036",
            "num": "S36 (4.6):",
            "short_num": "S36",
            "title": "Concurrency Control: Optimistic vs. Pessimistic Locking & SKIP LOCKED",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r'''
<p><strong>Architectural Answer:</strong> Selecting the right concurrency mechanism depends directly on the <strong>contention rate on the same row</strong> and the duration of the interaction:</p>
<table>
  <thead>
    <tr><th>Scenario</th><th>Optimal Mechanism</th><th>Architectural Rationale</th></tr>
  </thead>
  <tbody>
    <tr><td>A. Catalog editing by operators</td><td><strong>Optimistic Locking</strong> (<code>@Version</code> + <code>ETag</code>)</td><td>Low contention; avoids holding DB locks during minutes of human think time.</td></tr>
    <tr><td>B. Flash sale (500 users / 20 units)</td><td><strong>Atomic update</strong> or <strong>Pessimistic Write</strong></td><td>High contention; optimistic locking would trigger retry storms and 96% rollbacks.</td></tr>
    <tr><td>C. Workers polling a jobs table</td><td><strong><code>FOR UPDATE SKIP LOCKED</code></strong></td><td>Each worker claims free rows without blocking on other workers.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Flash sale:</strong> The highest-throughput option is a single-statement conditional atomic <code>UPDATE</code> (<code>UPDATE inventory SET qty = qty - :n WHERE sku = :sku AND qty &gt;= :n</code>), asserting that affected rows equal 1. If the calculation requires multi-rule in-memory logic, use <code>@Lock(LockModeType.PESSIMISTIC_WRITE)</code> with a bounded <code>jakarta.persistence.lock.timeout</code> and consistent key ordering to prevent deadlocks.</li>
  <li><strong>Human catalog editing:</strong> Expose <code>@Version</code> via HTTP <code>ETag</code> / <code>If-Match</code> headers; on conflict (<code>ObjectOptimisticLockingFailureException</code>), return <code>409 Conflict</code> or <code>412 Precondition Failed</code>.</li>
</ul>
<pre><code>// 1. Atomic update under high contention (no read-modify-write in JVM)
@Modifying
@Query("""
    UPDATE Inventory i SET i.available = i.available - :qty
    WHERE i.sku = :sku AND i.available &gt;= :qty
    """)
int reserveStock(@Param("sku") String sku, @Param("qty") int qty);

// 2. Concurrent SQL queue for workers using SKIP LOCKED
@Query(value = """
    SELECT * FROM outbox_jobs WHERE status = 'PENDING'
    ORDER BY created_at LIMIT :batch
    FOR UPDATE SKIP LOCKED
    """, nativeQuery = true)
List&lt;OutboxJob&gt; claimBatch(@Param("batch") int batch);</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>A conditional atomic <code>UPDATE</code> avoids the extra lock-acquisition round-trip and sharply shortens lock duration in PostgreSQL compared to <code>SELECT FOR UPDATE</code>, though you must keep JPA's first-level cache in sync (<code>clearAutomatically = true</code>).</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Using <code>@Version</code> with unbounded retries on a hot row under heavy contention, or acquiring pessimistic locks on multiple rows in inconsistent order across transactions—causing cyclic deadlocks in production.</div>
''',
        },
        {
            "id": "sol-037",
            "q_id": "q-037",
            "num": "S37 (4.7):",
            "short_num": "S37",
            "title": "Read/Write Splitting (Read Replicas) & Lightweight CQRS in Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Dynamically routing read-only queries to Read Replicas in Spring Boot combines <code>AbstractRoutingDataSource</code> with <code>TransactionSynchronizationManager.isCurrentTransactionReadOnly()</code>. However, two critical pitfalls separate a tutorial setup from a production-grade design:</p>
<ul>
  <li><strong>1. Mandatory wrapping in <code>LazyConnectionDataSourceProxy</code>:</strong> By default, <code>JpaTransactionManager</code> acquires a connection from the <code>DataSource</code> <em>before</em> binding the <code>readOnly</code> flag to the thread, causing <code>AbstractRoutingDataSource</code> to always route to the primary. <code>LazyConnectionDataSourceProxy</code> defers physical connection acquisition until the first SQL statement executes, once <code>isCurrentTransactionReadOnly()</code> is active.</li>
  <li><strong>2. Mitigating Replication Lag (Read-Your-Own-Writes):</strong> Because replication is typically asynchronous (tens to hundreds of ms), apply three complementary strategies: (a) return the newly created/updated resource in the mutation response so the frontend avoids an immediate re-read; (b) execute strongly consistent reads (e.g., balance right after payment) without <code>readOnly=true</code> or with explicit primary routing; (c) track a per-session write timestamp/LSN (short 2–5s primary-pinning window after a write).</li>
</ul>
<pre><code>public class ReadWriteRoutingDataSource extends AbstractRoutingDataSource {
  @Override
  protected Object determineCurrentLookupKey() {
    boolean readOnly =
        TransactionSynchronizationManager.isCurrentTransactionReadOnly();
    boolean forcePrimary = RoutingContext.isPrimaryForced();
    return (readOnly &amp;&amp; !forcePrimary) ? DbType.REPLICA : DbType.PRIMARY;
  }
}

@Bean @Primary
public DataSource dataSource(DataSource primaryDs, DataSource replicaDs) {
  var routing = new ReadWriteRoutingDataSource();
  routing.setTargetDataSources(
      Map.of(DbType.PRIMARY, primaryDs, DbType.REPLICA, replicaDs));
  routing.setDefaultTargetDataSource(primaryDs);
  routing.afterPropertiesSet();
  return new LazyConnectionDataSourceProxy(routing);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>When read queries require heavy joins or shapes fundamentally different from the transactional schema, physical replica routing is no longer enough: evolve toward <strong>lightweight CQRS</strong> using materialized views or asynchronous read projections fed by CDC (Debezium) or domain events.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Forgetting <code>LazyConnectionDataSourceProxy</code> when configuring <code>AbstractRoutingDataSource</code>, or assuming a read replica is synchronously up to date (zero lag) in financial or immediate-authorization flows.</div>
""",
        },
        {
            "id": "sol-038",
            "q_id": "q-038",
            "num": "S38 (4.8):",
            "short_num": "S38",
            "title": "Spring Data JPA vs. JdbcClient / jOOQ: Persistence Selection Criteria",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r'''
<p><strong>Architectural Answer:</strong> For a settlement service with mixed workloads, the optimal architecture is a <strong>hybrid approach sharing the same <code>DataSource</code> and transaction manager</strong>: use Spring Data JPA for commands on complex aggregates, and explicit SQL (<code>JdbcClient</code> or <strong>jOOQ</strong>) for high-volume ingestion and advanced analytics.</p>
<table>
  <thead>
    <tr><th>Use Case</th><th>Ideal Technology</th><th>Technical Rationale</th></tr>
  </thead>
  <tbody>
    <tr><td>CRUD / DDD Aggregates</td><td><strong>Spring Data JPA</strong></td><td>Dirty checking, relationship management, optimistic locking, and development speed.</td></tr>
    <tr><td>500k rows/h batching</td><td><strong>JDBC Batch / <code>COPY</code></strong></td><td>Avoids Hibernate heap overhead; in JPA, <code>GenerationType.IDENTITY</code> disables JDBC batching.</td></tr>
    <tr><td>Window Functions / CTEs</td><td><strong>jOOQ or <code>JdbcClient</code></strong></td><td>Full control over the SQL execution plan and native PostgreSQL features; jOOQ adds compile-time type safety.</td></tr>
  </tbody>
</table>
<p><strong>Coexistence rule within a single transaction:</strong> Both <code>JdbcClient</code> and jOOQ participate in the Spring-managed transactional connection (<code>TransactionAwareDataSourceProxy</code> / <code>DataSourceUtils</code>). Whenever you mix JPA writes and raw SQL reads inside the same transaction, call <code>entityManager.flush()</code> before the SQL query so you do not read stale data.</p>
<pre><code>// JdbcClient (Spring 6.1+): clean analytical query with a Window Function
public List&lt;DailySettlement&gt; topSettlements(LocalDate date) {
  return jdbcClient.sql("""
      SELECT merchant_id, amount,
             RANK() OVER (PARTITION BY currency ORDER BY amount DESC) AS rnk
      FROM settlements
      WHERE settled_on = :date
      """)
      .param("date", date)
      .query(DailySettlement.class)
      .list();
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Choose <code>JdbcClient</code> for targeted SQL queries with minimal coupling; adopt <strong>jOOQ</strong> when the service has dozens of complex dynamic queries where compile-time schema and type validation (generated from Flyway/Testcontainers) prevents production bugs.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Attempting to insert 500,000 rows via <code>jpaRepository.saveAll()</code> using <code>GenerationType.IDENTITY</code> without <code>SEQUENCE</code> or periodic <code>flush/clear</code>: it executes 500,000 individual round-trips and saturates the JVM heap.</div>
''',
        },
        {
            "id": "sol-039",
            "q_id": "q-039",
            "num": "S39 (4.9):",
            "short_num": "S39",
            "title": "Zero-Downtime Migrations with Flyway/Liquibase: Expand-Migrate-Contract",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> During Rolling Updates or Blue-Green deployments where <code>v1</code> and <code>v2</code> pods run concurrently, every schema migration must preserve <strong>N and N-1 compatibility</strong>. A direct <code>ALTER TABLE RENAME COLUMN</code> or <code>SET NOT NULL</code> breaks <code>v1</code> pods and acquires an <code>ACCESS EXCLUSIVE LOCK</code> that blocks reads and writes across all 100 million rows. Apply the <strong>Expand-Migrate-Contract</strong> pattern:</p>
<ul>
  <li><strong>1. Expand (Migration V2):</strong> Add the new columns as <em>nullable</em> (in PostgreSQL 11+, adding columns with a constant default is instantaneous) and build indexes with <code>CREATE INDEX CONCURRENTLY</code> (non-transactional script in Flyway), setting <code>SET lock_timeout = '2s'</code> to abort cleanly instead of queuing traffic under contention.</li>
  <li><strong>2. Migrate (Code v2 + Backfill):</strong> Deploy <code>v2</code> with <strong>dual-write</strong> (writes both old and new columns, reads new with fallback to old). Run a background backfill in small batches (e.g., 5,000 rows per transaction with pauses) to prevent VACUUM bloat and replication lag.</li>
  <li><strong>3. Non-blocking enforcement:</strong> Enforce the constraint in two steps in PostgreSQL: <code>ADD CONSTRAINT ... CHECK (col IS NOT NULL) NOT VALID</code> (brief lock), followed by <code>VALIDATE CONSTRAINT</code> (scans without blocking writes).</li>
  <li><strong>4. Contract (Code v3 + Migration V3):</strong> Deploy <code>v3</code> reading and writing only the new columns; once <code>v2</code> is fully retired, drop the legacy columns in a subsequent migration.</li>
</ul>
<pre><code>-- V20260501__expand_invoice_currency.sql (no long lock in PostgreSQL)
SET lock_timeout = '2s';
ALTER TABLE invoices ADD COLUMN IF NOT EXISTS amount_cents BIGINT;
ALTER TABLE invoices ADD COLUMN IF NOT EXISTS currency_code CHAR(3);

-- V20260515__enforce_not_null_non_blocking.sql (after batched backfill)
ALTER TABLE invoices
  ADD CONSTRAINT chk_invoices_currency_nn
  CHECK (currency_code IS NOT NULL) NOT VALID;
ALTER TABLE invoices VALIDATE CONSTRAINT chk_invoices_currency_nn;</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>Decouple Flyway/Liquibase execution from pod startup (<code>spring.flyway.enabled=false</code> at runtime) and run it as a dedicated <strong>Kubernetes Job / Helm pre-upgrade hook</strong> with minimal DDL privileges; this avoids race conditions during autoscaling and enforces least privilege (the app runtime only needs DML permissions).</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Running <code>CREATE INDEX</code> without <code>CONCURRENTLY</code>, renaming columns in a single release, or enabling <code>spring.jpa.hibernate.ddl-auto=update</code> in production: it triggers immediate outages via exclusive locks or silent schema drift.</div>
""",
        },
        {
            "id": "sol-040",
            "q_id": "q-040",
            "num": "S40 (4.10):",
            "short_num": "S40",
            "title": "Multi-Tenancy in Spring Boot: Isolation Strategies & TenantContext",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Serving 3,000 SMBs alongside 15 large regulated banks cannot be solved optimally with a single model; the enterprise SaaS standard is a <strong>hybrid model (Pool + Silo)</strong>:</p>
<table>
  <thead>
    <tr><th>Model</th><th>Isolation</th><th>Cost &amp; Operations</th><th>Segment</th></tr>
  </thead>
  <tbody>
    <tr><td>Database-per-tenant (Silo)</td><td>Maximum (physical, dedicated KMS keys)</td><td>High (pools, backups, and migrations × N)</td><td>15 regulated banks</td></tr>
    <tr><td>Schema-per-tenant</td><td>Medium (logical within same instance)</td><td>Complex &gt;500 schemas (PG catalog bloat, Flyway × N)</td><td>Avoid at 3,000 tenants</td></tr>
    <tr><td>Discriminator + <strong>PG RLS</strong> (Pool)</td><td>Strong at DB engine level</td><td>Optimal cost, scalability, and a single migration</td><td>3,000 SMBs</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Defense in depth against cross-tenant leaks:</strong> Always extract <code>tenantId</code> from a signed JWT claim (never blindly trust a tamperable HTTP header) in a <code>OncePerRequestFilter</code> that populates <code>TenantContext</code> and unconditionally clears it in <code>finally</code>.</li>
  <li><strong>Persistence layer:</strong> Combine Hibernate 6's <code>@TenantId</code> (via <code>CurrentTenantIdentifierResolver</code>) with PostgreSQL <strong>Row-Level Security (RLS)</strong> by executing <code>SET LOCAL app.current_tenant = :tenantId</code> upon acquiring the transactional connection. Even a bug in a native query or <code>JdbcClient</code> call can never read another tenant's rows.</li>
  <li><strong>Cross-cutting propagation:</strong> Propagate <code>tenantId</code> into cache key prefixes (Redis), Kafka event headers, <code>MDC</code>, and the <code>@Async</code> <code>TaskDecorator</code>.</li>
</ul>
<pre><code>@Component
public class TenantIdentifierResolver
    implements CurrentTenantIdentifierResolver&lt;String&gt; {
  @Override
  public String resolveCurrentTenantIdentifier() {
    String tenant = TenantContext.currentTenant();
    if (tenant == null) {
      throw new IllegalStateException("Missing TenantContext on DB access");
    }
    return tenant;
  }

  @Override
  public boolean validateExistingCurrentSessions() {
    return true;
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Architect's Trade-off</div>PostgreSQL RLS adds a minimal predicate per query and requires indexes to lead with <code>tenant_id</code> (composite index <code>(tenant_id, ...)</code>), but provides a structural database-level guardrail that drastically reduces the blast radius of human coding mistakes.</div>
<div class="callout callout-warning"><div class="callout-title">Interview Trap / Red Flag</div>Falling back to a default <code>tenantId</code> ("default") when context is missing, or forgetting to clear the <code>ThreadLocal</code> in the filter's <code>finally</code> block: a pooled thread reused for the next request will execute under the previous tenant's identity, causing a critical data breach.</div>
""",
        },
    ],
}

MODULES_WEB_DATA = [
    MODULE_APIS_CONCURRENCY,
    MODULE_PERSISTENCE_TRANSACTIONS,
]
