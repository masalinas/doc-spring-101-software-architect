# -*- coding: utf-8 -*-
# =============================================================================
# scripts/en/modules_resilience_sec.py
# Modules 7 and 8: Resilience, Caching, and Enterprise Security in Spring Boot
# Questions Q61-Q80 and Solutions S61-S80 for Software Architect (Java 21+)
# =============================================================================

MODULE_RESILIENCE_CACHING = {
    "id": "resilience-caching",
    "num": "7",
    "name": "Resilience, Scalability, and Caching Strategies",
    "tag": "Q61–Q70 · Resilience & Cache",
    "description": (
        "Designing fault-tolerant systems with Resilience4j, controlling latency "
        "cascades, distributed rate limiting, and graceful degradation. Covers "
        "multi-level caching strategies (Caffeine + Redis), mitigating cache "
        "pathologies, graceful shutdown in Kubernetes, and stateless scaling."
    ),
    "questions": [
        {
            "id": "q-061",
            "sol_id": "sol-061",
            "num": "Q61 (7.1):",
            "short_num": "Q61",
            "title": "Circuit Breaker with Resilience4j: States, Sliding Windows, and Safe Fallbacks",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A Spring Boot checkout service calls an external anti-fraud scoring "
                "provider that begins degrading from 80 ms to 9 s and returning HTTP "
                "503 errors. The team proposes adding <code>@CircuitBreaker</code> with "
                "default settings and a fallback that automatically approves purchases "
                "to avoid losing sales. How would you design the state machine, sliding "
                "window, fallback, and observability for this circuit breaker?"
            ),
            "focus_points": [
                "CLOSED, OPEN, and HALF_OPEN transitions (plus special states FORCED_OPEN and DISABLED).",
                "Difference between <code>COUNT_BASED</code> and <code>TIME_BASED</code> sliding windows, along with <code>slowCallRateThreshold</code>.",
                "Designing safe fallbacks (fail-closed vs. fail-open, degraded cache, never retrying another slow service).",
                "Exception classification (<code>recordExceptions</code> vs. <code>ignoreExceptions</code>) and Micrometer metrics."
            ],
            "interviewer_signal": (
                "Evaluates whether the candidate understands that a Circuit Breaker "
                "protects both caller and callee, distinguishes business errors (4xx) "
                "from infrastructure failures (5xx/timeouts), and avoids dangerous fallbacks."
            ),
        },
        {
            "id": "q-062",
            "sol_id": "sol-062",
            "num": "Q62 (7.2):",
            "short_num": "Q62",
            "title": "Bulkhead Pattern (Semaphore vs. ThreadPool) and Resilience4j Aspect Execution Order",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A Spring Boot BFF consumes three microservices: Catalog (fast), "
                "Recommendations (occasionally slow), and Billing (critical). When "
                "Recommendations slows down, the Catalog and Billing endpoints stop "
                "responding due to Tomcat thread exhaustion. Additionally, after stacking "
                "<code>@Retry</code>, <code>@CircuitBreaker</code>, <code>@RateLimiter</code>, "
                "<code>@TimeLimiter</code>, and <code>@Bulkhead</code> on the same method, "
                "the team doesn't understand why retries aren't tripping the circuit "
                "breaker as expected."
            ),
            "focus_points": [
                "Technical comparison between <code>SemaphoreBulkhead</code> and <code>ThreadPoolBulkhead</code> (threads, queues, context propagation, and Virtual Threads).",
                "Default aspect execution order in Resilience4j Spring Boot.",
                "Impact of inverting the order between <code>Retry</code> and <code>CircuitBreaker</code> on metrics and request storms.",
                "Sizing maximum concurrency and failing fast (<code>BulkheadFullException</code>)."
            ],
            "interviewer_signal": (
                "Verifies real mastery of JVM resource isolation and whether the architect "
                "knows how Resilience4j decorators interact at runtime instead of blindly "
                "stacking annotations."
            ),
        },
        {
            "id": "q-063",
            "sol_id": "sol-063",
            "num": "Q63 (7.3):",
            "short_num": "Q63",
            "title": "Smart Retries (Exponential Backoff + Full Jitter), Idempotency, and Preventing Retry Storms",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "After a brief 15-second database connectivity blip, a chain of 4 "
                "microservices takes 20 minutes to recover because every layer is "
                "configured with <code>maxAttempts=3</code> and a fixed 500 ms wait. "
                "On top of that, a payment service generated duplicate charges during "
                "the incident. How do you redesign the retry policy in Spring Boot?"
            ),
            "focus_points": [
                "Exponential amplification across a call chain (3x3x3x3 = 81 calls) and the Retry Storm effect.",
                "Exponential Backoff with Full Jitter (<code>enableRandomizedWait</code>) and Retry Budgets.",
                "Strict classification of retryable errors (transient 5xx/timeouts) vs. non-retryable errors (business 4xx).",
                "Mandatory idempotency requirement (<code>Idempotency-Key</code>) before retrying mutating operations (POST)."
            ],
            "interviewer_signal": (
                "Looks for systemic awareness: a Senior adds <code>@Retry</code>; an "
                "Architect analyzes load amplification across hops, synchronized retry "
                "waves without jitter, and idempotency guarantees."
            ),
        },
        {
            "id": "q-064",
            "sol_id": "sol-064",
            "num": "Q64 (7.4):",
            "short_num": "Q64",
            "title": "Cascading Timeout Budgets and End-to-End Deadline Propagation",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "An API Gateway enforces a 2-second SLA for an operation traversing "
                "services A -&gt; B -&gt; C -&gt; D. Currently, all HTTP clients "
                "(<code>RestClient</code>/<code>WebClient</code>) use a 30-second read "
                "timeout or the system default. When D takes 12 seconds, the Gateway "
                "has already returned 504 to the user, yet B, C, and D keep burning CPU, "
                "threads, and DB connections for several more seconds. How do you "
                "architect the timeout budget?"
            ),
            "focus_points": [
                "Distinction between Connect Timeout, Read/Response Timeout, Pool Acquire Timeout, and Query Timeout.",
                "Descending budget rule: the caller's timeout must absorb downstream retries and network latency.",
                "Propagating an absolute deadline or remaining time via HTTP headers (e.g., <code>X-Request-Deadline</code> or gRPC deadline).",
                "Cooperative cancellation to discard work whose client has already given up waiting."
            ],
            "interviewer_signal": (
                "Differentiates Staff/Principal profiles capable of modeling distributed "
                "latency budgets and preventing zombie work across microservice chains."
            ),
        },
        {
            "id": "q-065",
            "sol_id": "sol-065",
            "num": "Q65 (7.5):",
            "short_num": "Q65",
            "title": "Distributed Rate Limiting with Redis (Token Bucket / Sliding Window) vs. Local In-Memory Limits",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A public B2B API deployed with 12 replicas in Kubernetes needs to rate-"
                "limit each tenant according to its commercial plan (e.g., 100 req/s with "
                "bursts up to 150) and return standard quota headers. A developer "
                "implemented Resilience4j's local in-memory <code>@RateLimiter</code>, "
                "but a client opening 12 parallel connections exceeds the limit by a "
                "factor of 12. How would you design an accurate, resilient distributed "
                "rate limiter?"
            ),
            "focus_points": [
                "Why local rate limiting cannot enforce global quotas under horizontal autoscaling.",
                "Token Bucket vs. Sliding Window Log/Counter algorithms and atomic execution in Redis via Lua scripts (Spring Cloud Gateway / Bucket4j).",
                "HTTP contract: <code>429 Too Many Requests</code>, <code>Retry-After</code>, and <code>X-RateLimit-*</code> headers.",
                "Failure policy when Redis goes down (fail-open with local degradation vs. fail-closed)."
            ],
            "interviewer_signal": (
                "Verifies understanding of distributed atomicity (avoiding GET+SET race "
                "conditions in Redis), algorithm choice for burst handling, and fallback "
                "strategy if Redis becomes unreachable."
            ),
        },
        {
            "id": "q-066",
            "sol_id": "sol-066",
            "num": "Q66 (7.6):",
            "short_num": "Q66",
            "title": "Caching Strategies with Spring Cache: Cache-Aside, Read-Through, Write-Through, and Write-Behind",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A catalog and pricing service with a 95:5 read/write ratio is saturating "
                "PostgreSQL. The team wants to introduce Spring Cache (<code>@Cacheable</code>, "
                "<code>@CachePut</code>, <code>@CacheEvict</code>), but is debating "
                "whether to update the cache on write, invalidate it after commit, or "
                "delegate writes asynchronously. How would you choose the caching pattern "
                "and avoid stale data or Spring proxy pitfalls?"
            ),
            "focus_points": [
                "Comparison of Cache-Aside (Lazy Loading), Read-Through, Write-Through, and Write-Behind (Write-Back).",
                "Synchronizing JPA transactions with the cache (<code>transactionAware</code> / post-commit invalidation).",
                "<code>@CacheEvict</code> vs. <code>@CachePut</code> under concurrent writes.",
                "Classic Spring Cache pitfalls: self-invocation, mutable keys, and serializing JPA entities with lazy proxies."
            ],
            "interviewer_signal": (
                "Evaluates practical judgment in selecting patterns based on consistency "
                "and write load, as well as understanding how Spring AOP interacts with "
                "transactions and serialization."
            ),
        },
        {
            "id": "q-067",
            "sol_id": "sol-067",
            "num": "Q67 (7.7):",
            "short_num": "Q67",
            "title": "Multi-Level Cache L1 (Caffeine) + L2 (Redis): Pub/Sub Coherence and Memory Control",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "A tariff configuration service running on 20 pods handles 40,000 "
                "requests/second. Even with Redis, network latency and JSON serialization "
                "consume 35% of CPU and saturate the Redis cluster's network bandwidth. "
                "You propose a two-level cache: local L1 with Caffeine and shared L2 in "
                "Redis. How do you maintain coherence across pods when a tariff is "
                "updated, and how do you prevent <code>OutOfMemoryError</code>?"
            ),
            "focus_points": [
                "Read/write flow in an L1 (in-process) + L2 (distributed) architecture.",
                "Cross-instance invalidation via Redis Pub/Sub or Redis Streams (with a short L1 TTL as a safety net).",
                "Strict memory bounds in Caffeine (<code>maximumSize</code> / <code>maximumWeight</code>, W-TinyLFU policy, and eviction metrics).",
                "Eventual consistency trade-offs vs. strongly consistent reads."
            ],
            "interviewer_signal": (
                "Assesses ability to design ultra-low-latency architectures while "
                "recognizing that Pub/Sub does not guarantee delivery across network "
                "partitions, making a bounded L1 TTL mandatory."
            ),
        },
        {
            "id": "q-068",
            "sol_id": "sol-068",
            "num": "Q68 (7.8):",
            "short_num": "Q68",
            "title": "Production Cache Pathologies: Cache Stampede, Cache Penetration, and Cache Avalanche",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "During a Black Friday campaign on a Spring Boot + Redis e-commerce "
                "platform, the database goes down three times: first when the flagship "
                "deal of the day expires, next when a bot queries millions of non-existent "
                "IDs, and finally at midnight when 50,000 promotions loaded with the same "
                "TTL expire simultaneously. How do you identify and mitigate each of "
                "these three pathologies?"
            ),
            "focus_points": [
                "Cache Stampede (Thundering Herd): local <code>sync=true</code>, distributed locks / request coalescing (singleflight), or Probabilistic Early Expiration.",
                "Cache Penetration: caching null/empty values with a short TTL (avoiding blanket <code>unless = '#result == null'</code>) and Bloom Filters.",
                "Cache Avalanche: randomized TTL jitter, cache warming, and a circuit breaker protecting the DB.",
                "Production observability for hit ratio and reload latency."
            ],
            "interviewer_signal": (
                "Measures real-world high-concurrency incident experience: recognizing "
                "the three classic cache failure modes and applying the targeted defense "
                "for each."
            ),
        },
        {
            "id": "q-069",
            "sol_id": "sol-069",
            "num": "Q69 (7.9):",
            "short_num": "Q69",
            "title": "Graceful Shutdown in Spring Boot and Connection Draining in Kubernetes (preStop & terminationGracePeriodSeconds)",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Every time you run a Rolling Update in Kubernetes, the API Gateway "
                "records spikes of 502 Bad Gateway errors and mid-flight aborted "
                "transactions, even though <code>server.shutdown=graceful</code> is "
                "enabled in Spring Boot. Why are requests still failing during "
                "deployments, and how do you coordinate Spring Boot with the Pod lifecycle?"
            ),
            "focus_points": [
                "Kubernetes race condition: <code>SIGTERM</code> reaches the container before kube-proxy / Ingress finish propagating Endpoint removal.",
                "Coordinated configuration: <code>server.shutdown=graceful</code>, <code>spring.lifecycle.timeout-per-shutdown-phase</code>, and <code>readinessProbe</code>.",
                "Using <code>lifecycle.preStop</code> (draining pause) and sizing <code>terminationGracePeriodSeconds</code>.",
                "Orderly shutdown of Kafka/RabbitMQ consumers, <code>ThreadPoolTaskExecutor</code>, and HikariCP pools."
            ],
            "interviewer_signal": (
                "Tests real zero-downtime Kubernetes deployment mastery beyond simply "
                "flipping a property in <code>application.yml</code> without understanding "
                "asynchronous iptables/Endpoint propagation."
            ),
        },
        {
            "id": "q-070",
            "sol_id": "sol-070",
            "num": "Q70 (7.10):",
            "short_num": "Q70",
            "title": "Stateless Horizontal Scaling, Spring Session with Redis, and Canary / Blue-Green Deployments with Feature Flags",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A modular Spring Boot monolith that stores shopping carts and session "
                "data in in-memory <code>HttpSession</code> needs to scale horizontally "
                "with HPA and reduce risk during weekly releases of a new pricing engine. "
                "The team suggests enabling Sticky Sessions on the load balancer. What "
                "are the limitations of that approach, and how would you design stateless "
                "scaling alongside a progressive delivery strategy?"
            ),
            "focus_points": [
                "Why Sticky Sessions break true elasticity, even load distribution, and resilience across pod restarts.",
                "Externalizing state with Spring Session + Redis (or a 100% stateless token-based design) while managing session size and serialization.",
                "Decoupling deploy from release using Feature Flags (OpenFeature / Togglz / Unleash).",
                "Criteria for choosing Blue-Green vs. Canary Release and backward-compatible DB schema changes (Expand & Contract)."
            ],
            "interviewer_signal": (
                "Verifies evolutionary architecture thinking: removing node-local state "
                "for frictionless scaling and separating infrastructure risk from "
                "business release risk."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-061",
            "q_id": "q-061",
            "num": "S61 (7.1):",
            "short_num": "S61",
            "title": "Circuit Breaker with Resilience4j: States, Sliding Windows, and Safe Fallbacks",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> A Circuit Breaker acts as an intelligent fuse that prevents local resource exhaustion when an external dependency fails or becomes severely slow. In Resilience4j, it operates as a finite state machine with three normal states—<strong>CLOSED</strong> (traffic flows and metrics are evaluated), <strong>OPEN</strong> (immediate rejection with <code>CallNotPermittedException</code> without calling the downstream), and <strong>HALF_OPEN</strong> (allows a bounded number of probe calls to test recovery)—plus two administrative states, <code>DISABLED</code> and <code>FORCED_OPEN</code>, for manual operational overrides.</p>
<p>For an anti-fraud provider suffering latency degradation (9 s) and 503s, configuring <code>failureRateThreshold</code> alone is insufficient: you must pair it with <code>slowCallDurationThreshold</code> and <code>slowCallRateThreshold</code>, while ignoring 4xx validation errors (which do not indicate provider outage).</p>
<table>
  <thead>
    <tr>
      <th>Sliding Window</th>
      <th>Mechanism</th>
      <th>When to Choose It</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>COUNT_BASED</code></td>
      <td>Evaluates the last N calls (fixed-size ring buffer).</td>
      <td>Steady or low traffic; prevents tripping on a single isolated error via <code>minimumNumberOfCalls</code>.</td>
    </tr>
    <tr>
      <td><code>TIME_BASED</code></td>
      <td>Aggregates metrics over the last N seconds.</td>
      <td>High or bursty traffic; reacts rapidly to recent incidents without dragging stale history.</td>
    </tr>
  </tbody>
</table>
<pre><code>resilience4j:
  circuitbreaker:
    instances:
      fraudScoring:
        slidingWindowType: TIME_BASED
        slidingWindowSize: 30
        minimumNumberOfCalls: 20
        failureRateThreshold: 50
        slowCallDurationThreshold: 1500ms
        slowCallRateThreshold: 60
        waitDurationInOpenState: 15s
        permittedNumberOfCallsInHalfOpenState: 5
        automaticTransitionFromOpenToHalfOpenEnabled: true
        recordExceptions:
          - java.io.IOException
          - org.springframework.web.client.HttpServerErrorException
        ignoreExceptions:
          - org.springframework.web.client.HttpClientErrorException</code></pre>
<p>Regarding the <strong>fallback</strong>: blindly auto-approving purchases when anti-fraud is down (blind <em>fail-open</em>) opens a massive financial fraud hole—an attacker could DoS the provider to shop for free. An architecturally sound fallback applies <strong>risk-tiered degradation</strong>: approve only low-value orders from verified customers using local rules/cache, or enqueue high-value orders in <code>PENDING_REVIEW</code> (fail-closed/asynchronous review). Export metrics to Prometheus via <code>resilience4j_circuitbreaker_state</code> and alert whenever it stays <code>OPEN</code>.</p>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  A <code>waitDurationInOpenState</code> that is too short reopens traffic before the provider recovers (flapping); one that is too long unnecessarily extends degradation. Pair <code>automaticTransitionFromOpenToHalfOpenEnabled</code> with business alerts on fallback execution rate.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing a fallback that makes another synchronous call to a heavy unprotected dependency, or recording business <code>4xx</code> exceptions as circuit failures (a spike of invalid requests from one client would trip the circuit for all users).
</div>
""",
        },
        {
            "id": "sol-062",
            "q_id": "q-062",
            "num": "S62 (7.2):",
            "short_num": "S62",
            "title": "Bulkhead Pattern (Semaphore vs. ThreadPool) and Resilience4j Aspect Execution Order",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The <strong>Bulkhead</strong> pattern caps the maximum concurrency each dependency may consume, preventing a slow service (Recommendations) from hijacking all 200 Tomcat worker threads and starving Catalog and Billing. Once the quota is reached, excess requests fail fast with <code>BulkheadFullException</code>, enabling an immediate fallback (e.g., an empty list or cached bestsellers).</p>
<table>
  <thead>
    <tr>
      <th>Bulkhead Type</th>
      <th>Isolation Model</th>
      <th>Pros / Risks</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SemaphoreBulkhead</strong></td>
      <td>Permit counter on the caller's thread (no thread hop).</td>
      <td>Minimal overhead; ideal with Virtual Threads (Java 21) and WebFlux. Cannot interrupt blocking calls on timeout by itself.</td>
    </tr>
    <tr>
      <td><strong>ThreadPoolBulkhead</strong></td>
      <td>Dedicated thread pool + bounded queue (<code>CompletableFuture</code>).</td>
      <td>Full physical thread isolation and cancellation with <code>TimeLimiter</code>. Higher RAM/context-switching overhead; requires propagating <code>ThreadLocal</code> (MDC/Security).</td>
    </tr>
  </tbody>
</table>
<p>In <strong>Resilience4j with Spring Boot AOP</strong>, aspects have a default precedence order (from outermost to innermost on the call):</p>
<ul>
  <li><strong>Default order:</strong> <code>Retry ( CircuitBreaker ( RateLimiter ( TimeLimiter ( Bulkhead ( Function ) ) ) ) )</code>.</li>
  <li>With this order, <strong>every retry attempt</strong> passes through the <code>CircuitBreaker</code> and counts as an individual call in its window; if the circuit trips on attempt 2, attempt 3 is rejected immediately without hitting the network.</li>
  <li>If the team customized <code>retryAspectOrder</code> to place <code>CircuitBreaker</code> outside <code>Retry</code>, then all 3 retry attempts count as a single call to the breaker and keep executing even when the dependency is already collapsing.</li>
</ul>
<pre><code>@Service
public class ProductPageFacade {

  @CircuitBreaker(name = "reco", fallbackMethod = "emptyRecos")
  @Bulkhead(name = "reco", type = Bulkhead.Type.SEMAPHORE)
  public List&lt;ProductDto&gt; fetchRecommendations(String userId) {
    return recoClient.getForUser(userId);
  }

  private List&lt;ProductDto&gt; emptyRecos(String userId, Throwable ex) {
    return List.of(); // Graceful degradation without impacting Catalog
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  With <strong>Virtual Threads</strong> in Spring Boot 3.2+ / Java 21, prefer <code>SemaphoreBulkhead</code> over <code>ThreadPoolBulkhead</code>: virtual threads should never be pooled into small fixed pools, whereas a semaphore cleanly bounds downstream concurrency without pinning or wasting platform threads.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Configuring huge queues in <code>ThreadPoolBulkhead</code> (e.g., <code>queueCapacity=1000</code>): large queues only hide latency and inflate memory consumption instead of performing fast <em>load shedding</em>.
</div>
""",
        },
        {
            "id": "sol-063",
            "q_id": "q-063",
            "num": "S63 (7.3):",
            "short_num": "S63",
            "title": "Smart Retries (Exponential Backoff + Full Jitter), Idempotency, and Preventing Retry Storms",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Retrying naively at every layer of a microservice architecture turns a brief glitch into a <strong>Retry Storm</strong>. Across 4 hops with <code>maxAttempts=3</code> at each hop, a single failure at the deepest layer triggers <code>3^4 = 81</code> requests against a database trying to recover. Worse, a fixed 500 ms interval synchronizes all callers into simultaneous traffic waves.</p>
<ul>
  <li><strong>Retry only at the edge or at a single controlled hop:</strong> Avoid nested retries; if an intermediate service still fails after retrying, return an explicit error or let the outermost caller manage retries within a <strong>Retry Budget</strong> (e.g., max 10%–20% extra traffic devoted to retries).</li>
  <li><strong>Exponential Backoff + Full Jitter:</strong> Grow wait intervals exponentially (<code>200ms -&gt; 400ms -&gt; 800ms</code>) and add randomness (<code>randomizedWaitFactor</code>) to desynchronize clients.</li>
  <li><strong>Strict exception filtering:</strong> Retry only transient network failures, <code>502</code>, <code>503</code>, <code>504</code>, or <code>429</code> (honoring <code>Retry-After</code>). <strong>Never</strong> retry <code>400</code>, <code>401</code>, <code>403</code>, <code>404</code>, or <code>422</code>.</li>
  <li><strong>Mandatory idempotency on writes:</strong> No payment <code>POST</code> should ever be retried without a deterministic <code>Idempotency-Key</code> atomically persisted on the receiving server (unique key + stored response) to prevent duplicate charges.</li>
</ul>
<pre><code>resilience4j:
  retry:
    instances:
      paymentGateway:
        maxAttempts: 3
        waitDuration: 300ms
        enableExponentialBackoff: true
        exponentialBackoffMultiplier: 2
        enableRandomizedWait: true
        randomizedWaitFactor: 0.5
        retryExceptions:
          - java.net.SocketTimeoutException
          - org.springframework.web.client.HttpServerErrorException
        ignoreExceptions:
          - org.springframework.web.client.HttpClientErrorException</code></pre>
<pre><code>// Payment client sending a deterministic idempotency key
public PaymentResult charge(Order order) {
  return restClient.post().uri("/v1/charges")
      .header("Idempotency-Key", "order-" + order.id())
      .body(order.toChargeRequest())
      .retrieve()
      .body(PaymentResult.class);
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  If the downstream server returns a <code>Retry-After</code> header on <code>429/503</code> responses, plug a custom <code>IntervalBiFunction</code> into Resilience4j to honor the exact delay requested by the provider rather than guessing the backoff.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Enabling <code>@Retry</code> on mutating operations without verifying idempotency, or running <code>Retry</code> with long sleeps inside a synchronous HTTP thread and blowing through the user's latency budget.
</div>
""",
        },
        {
            "id": "sol-064",
            "q_id": "q-064",
            "num": "S64 (7.4):",
            "short_num": "S64",
            "title": "Cascading Timeout Budgets and End-to-End Deadline Propagation",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Without explicit, coordinated timeouts, a slowdown in leaf service D propagates saturation upstream until the entire platform collapses, while internal nodes keep executing <em>zombie work</em> for requests the Gateway already aborted with 504.</p>
<p>The design requires separating timeout types on every client and enforcing a <strong>Cascading Timeout Budget</strong> paired with <strong>Deadline Propagation</strong>:</p>
<ul>
  <li><strong>Timeout layers:</strong> Short <code>Connect Timeout</code> (200–500 ms for TCP/TLS handshake), <code>Connection Pool Acquire Timeout</code> (100–300 ms), <code>Read/Response Timeout</code> bounded to the hop's SLA, and a JDBC <code>Query/Lock Timeout</code> (<code>jakarta.persistence.query.timeout</code>) strictly shorter than the service's HTTP timeout.</li>
  <li><strong>Descending budget:</strong> If the Gateway SLA is 2000 ms, A gets ~1800 ms, B ~1300 ms, C ~900 ms, and D ~500 ms (leaving headroom for serialization, network overhead, and bounded retries).</li>
  <li><strong>Deadline Propagation:</strong> The Gateway computes an absolute epoch-ms deadline (<code>X-Request-Deadline: now + 2000</code>) and forwards it on every hop. Each service checks remaining time on entry (<code>remaining = deadline - now</code>): if it falls below a minimum threshold (e.g., 50 ms), it aborts immediately without calling downstream services or the DB.</li>
</ul>
<pre><code>@Configuration
public class HttpClientConfig {
  @Bean
  RestClient downstreamClient(RestClient.Builder builder) {
    var httpClient = HttpClient.newBuilder()
        .connectTimeout(Duration.ofMillis(300))
        .build();
    var factory = new JdkClientHttpRequestFactory(httpClient);
    factory.setReadTimeout(Duration.ofMillis(800));
    return builder
        .requestFactory(factory)
        .requestInterceptor((req, body, exec) -&gt; {
          long rem = DeadlineContext.remainingMillis();
          if (rem &lt;= 50) throw new DeadlineExceededException();
          req.getHeaders().set("X-Request-Deadline",
              String.valueOf(System.currentTimeMillis() + rem));
          return exec.execute(req, body);
        }).build();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  In clusters where nodes may experience <em>clock skew</em> (NTP drift), propagate a relative remaining budget (<code>X-Timeout-Remaining-Ms</code>) subtracting local elapsed time—or use gRPC, which provides native <code>Deadline</code> propagation and cooperative cancellation out of the box.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Leaving default timeouts untouched (often infinite or 30–60 s in HTTP clients and JDBC drivers), or configuring the caller's timeout <em>shorter</em> than the callee's timeout plus its retries, generating massive orphaned work.
</div>
""",
        },
        {
            "id": "sol-065",
            "q_id": "q-065",
            "num": "S65 (7.5):",
            "short_num": "S65",
            "title": "Distributed Rate Limiting with Redis (Token Bucket / Sliding Window) vs. Local In-Memory Limits",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Resilience4j's in-memory <code>@RateLimiter</code> only governs traffic inside a single JVM; with 12 pods, the effective quota multiplies by 12 and drifts with every autoscaling event. Enforcing global commercial SLAs per tenant requires a <strong>low-latency centralized state store like Redis</strong> executing rate-limit algorithms via <strong>atomic Lua scripts</strong> (eliminating race conditions between reading and decrementing counters).</p>
<table>
  <thead>
    <tr>
      <th>Algorithm</th>
      <th>Behavior</th>
      <th>Recommended Use</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Token Bucket</strong></td>
      <td>Steady refill rate + allows bursts up to <code>burstCapacity</code>.</td>
      <td>Public B2B APIs (e.g., 100 req/s with burst 150). Natively supported in Spring Cloud Gateway and Bucket4j.</td>
    </tr>
    <tr>
      <td><strong>Sliding Window Counter</strong></td>
      <td>Weights current and previous window; smooths boundary spikes.</td>
      <td>Strict quotas that cannot allow double bursts across fixed-window edges.</td>
    </tr>
  </tbody>
</table>
<pre><code>// Spring Cloud Gateway + RedisRateLimiter (atomic Token Bucket in Lua)
@Bean
public KeyResolver tenantKeyResolver() {
  return exchange -&gt; Mono.justOrEmpty(
      exchange.getRequest().getHeaders().getFirst("X-Tenant-Id")
  ).defaultIfEmpty("anonymous");
}

// application.yml (route filter)
// filters:
//   - name: RequestRateLimiter
//     args:
//       redis-rate-limiter.replenishRate: 100
//       redis-rate-limiter.burstCapacity: 150
//       key-resolver: "#{@tenantKeyResolver}"</code></pre>
<p>When the quota is exceeded, return <code>HTTP 429 Too Many Requests</code> with <code>Retry-After</code>, <code>X-RateLimit-Remaining</code>, and <code>X-RateLimit-Replenish-Rate</code> headers. If Redis goes down, choose an explicit failure policy: business APIs typically apply <strong>fail-open with fallback to a conservative local RateLimiter</strong> (<code>quota / estimated_replicas</code>) to avoid dropping legitimate traffic, whereas sensitive endpoints (login/OTP/anti-abuse) enforce <strong>fail-closed</strong>.</p>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  For ultra-low latency at high scale, Bucket4j supports asynchronous synchronization or local token batching (reserving small batches of tokens in local memory), cutting Redis round-trips in exchange for a tiny temporary precision tolerance.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Implementing a Redis counter in Java using <code>GET</code> followed by <code>INCR</code> and <code>EXPIRE</code> without Lua or an atomic transaction: under concurrency it allows quota bypass and leaves orphaned keys without TTL if a failure occurs between commands.
</div>
""",
        },
        {
            "id": "sol-066",
            "q_id": "q-066",
            "num": "S66 (7.6):",
            "short_num": "S66",
            "title": "Caching Strategies with Spring Cache: Cache-Aside, Read-Through, Write-Through, and Write-Behind",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> For a 95:5 read-heavy catalog and pricing workload, the most balanced pattern in Spring Boot is <strong>Cache-Aside (Lazy Loading)</strong> using <code>@Cacheable</code> on reads and deterministic <code>@CacheEvict</code> invalidation after the database write commits.</p>
<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Flow</th>
      <th>Primary Trade-off</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Cache-Aside</strong></td>
      <td>App checks cache; on miss, reads DB and populates cache.</td>
      <td>Resilient to cache outages; incurs initial cache-miss penalty and a narrow stale-data window.</td>
    </tr>
    <tr>
      <td><strong>Read-Through</strong></td>
      <td>Cache provider loads from DB transparently on miss.</td>
      <td>Decouples application code, but couples the cache layer to the DB loader.</td>
    </tr>
    <tr>
      <td><strong>Write-Through</strong></td>
      <td>Synchronous write to both cache and DB in the same operation.</td>
      <td>High data freshness, but adds write latency and pollutes cache with cold data.</td>
    </tr>
    <tr>
      <td><strong>Write-Behind</strong></td>
      <td>Writes to cache and flushes asynchronously in batches to DB.</td>
      <td>Maximum write throughput, but risks data loss if the cache node crashes before flush.</td>
    </tr>
  </tbody>
</table>
<p><strong>Transactional consistency and Spring pitfalls:</strong></p>
<ul>
  <li>Configure <code>transactionAware()</code> on <code>RedisCacheManager</code> so <code>@CacheEvict</code> and <code>@CachePut</code> execute <strong>only after <code>@Transactional</code> commits</strong> (preventing cache pollution on rollback).</li>
  <li>Under concurrent writes, prefer <code>@CacheEvict</code> over <code>@CachePut</code>: two threads writing in parallel can overwrite the cache with the older value if their network operations reorder.</li>
  <li>Never cache JPA entities directly (risk of <code>LazyInitializationException</code> and tight serialization coupling): cache <strong>immutable DTOs (Java <code>record</code>)</strong>.</li>
  <li>Remember Spring Cache relies on AOP proxies: calling a <code>@Cacheable</code> method from another method in the same class (<em>self-invocation</em>) bypasses the cache completely.</li>
</ul>
<pre><code>@Service
public class ProductPriceService {

  @Cacheable(cacheNames = "prices", key = "#sku", sync = true)
  public PriceDto getPrice(String sku) {
    return repository.findPriceDtoBySku(sku)
        .orElseThrow(() -&gt; new NotFoundException(sku));
  }

  @Transactional
  @CacheEvict(cacheNames = "prices", key = "#cmd.sku()")
  public void updatePrice(UpdatePriceCmd cmd) {
    repository.updatePrice(cmd.sku(), cmd.amount());
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  If price updates require guaranteed propagation even during transient Redis network failures, use the <strong>Transactional Outbox + CDC (Debezium)</strong> pattern to invalidate Redis asynchronously and reliably without coupling PostgreSQL commits to cache availability.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Using <code>@CacheEvict(allEntries = true)</code> on every single-product write, wiping out the entire catalog hit ratio and triggering a massive read stampede against PostgreSQL.
</div>
""",
        },
        {
            "id": "sol-067",
            "q_id": "q-067",
            "num": "S67 (7.7):",
            "short_num": "S67",
            "title": "Multi-Level Cache L1 (Caffeine) + L2 (Redis): Pub/Sub Coherence and Memory Control",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> At 40,000 RPS with infrequently changing tariff data, a <strong>Near-Cache / Multi-Level (L1 Caffeine + L2 Redis)</strong> architecture eliminates nearly all network hops and deserialization overhead, dropping p99 latency from milliseconds to microseconds.</p>
<ul>
  <li><strong>Read path:</strong> Check L1 (in-heap Caffeine). On miss, check L2 (Redis). On L2 hit, promote the entry into L1. On miss in both, read from the DB and populate L2 and L1.</li>
  <li><strong>Coherence across all 20 pods:</strong> When updating a tariff, the writer pod updates the DB, evicts the key in L2 (Redis), and publishes an invalidation message (key only, never the full payload) to a <strong>Redis Pub/Sub</strong> channel (or Redis Streams). All subscribed pods receive the event and call <code>caffeineCache.invalidate(key)</code> on their local L1.</li>
  <li><strong>Mandatory safety net:</strong> Redis Pub/Sub is <em>fire-and-forget</em>—if a pod suffers a brief network blip, it misses the invalidation. Therefore, L1 must always enforce a <strong>short TTL</strong> (e.g., 30–60 s) much shorter than L2's TTL (e.g., 15–30 min), bounding the worst-case staleness window.</li>
  <li><strong>JVM memory control:</strong> Always configure <code>maximumSize</code> or <code>maximumWeight</code> on Caffeine (W-TinyLFU eviction policy) and enable <code>recordStats()</code> exported to Micrometer to monitor evictions and hit ratio.</li>
</ul>
<pre><code>@Component
public class TwoLevelTariffCache {
  private final Cache&lt;String, TariffDto&gt; l1 = Caffeine.newBuilder()
      .maximumSize(10_000)
      .expireAfterWrite(Duration.ofSeconds(45))
      .recordStats()
      .build();
  private final StringRedisTemplate redis;

  public TariffDto get(String key, Supplier&lt;TariffDto&gt; dbLoader) {
    return l1.get(key, k -&gt; readFromL2OrDb(k, dbLoader));
  }

  public void evictClusterWide(String key) {
    redis.delete("tariff:" + key);
    redis.convertAndSend("cache:evict:tariff", key);
  }

  public void onEvictMessage(String key) {
    l1.invalidate(key); // Invoked by RedisMessageListenerContainer
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  A multi-level cache provides <strong>eventual consistency</strong> (milliseconds via Pub/Sub). Do not use it for data requiring strict immediate consistency (such as bank balances or final inventory stock), where L2 atomic operations or direct DB reads are mandatory.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Creating Caffeine caches without <code>maximumSize</code>/<code>maximumWeight</code> and relying solely on TTL: a spike in distinct keys will trigger <code>OutOfMemoryError</code> and severe GC pauses across pods.
</div>
""",
        },
        {
            "id": "sol-068",
            "q_id": "q-068",
            "num": "S68 (7.8):",
            "short_num": "S68",
            "title": "Production Cache Pathologies: Cache Stampede, Cache Penetration, and Cache Avalanche",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The three Black Friday incidents map directly to the three classic pathologies of large-scale cached systems. Each has a distinct root cause and requires a targeted defense:</p>
<table>
  <thead>
    <tr>
      <th>Pathology</th>
      <th>Root Cause in Scenario</th>
      <th>Mitigations in Spring Boot / Redis</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Cache Stampede</strong> (Thundering Herd)</td>
      <td>A very hot key (flagship product) expires and thousands of concurrent threads hit the DB simultaneously.</td>
      <td><code>@Cacheable(sync = true)</code> (local request coalescing), short Redis distributed lock (singleflight), or <strong>Probabilistic Early Expiration</strong> / async background refresh (<code>refreshAfterWrite</code>).</td>
    </tr>
    <tr>
      <td><strong>Cache Penetration</strong></td>
      <td>A bot requests millions of non-existent IDs that are never cached, bypassing Redis straight to the DB.</td>
      <td><strong>Null/sentinel caching</strong> with a very short TTL (30–60 s), strict ID format validation, and a <strong>Bloom Filter</strong> (e.g., RedisBloom) before hitting the DB.</td>
    </tr>
    <tr>
      <td><strong>Cache Avalanche</strong></td>
      <td>50,000 promotions loaded together with the same TTL all expire at once at 00:00.</td>
      <td><strong>Randomized TTL jitter</strong> (<code>baseTTL + random(0..20%)</code>), staggered cache warming, logical refresh without hard expiration for critical keys, and a Circuit Breaker protecting the DB.</td>
    </tr>
  </tbody>
</table>
<pre><code>@Bean
public RedisCacheManagerBuilderCustomizer jitterCacheCustomizer() {
  return builder -&gt; builder.withCacheConfiguration("promotions",
      RedisCacheConfiguration.defaultCacheConfig()
          .entryTtl(key -&gt; {
            long baseSec = 3600L;
            long jitter = ThreadLocalRandom.current().nextLong(600L);
            return Duration.ofSeconds(baseSec + jitter);
          }));
}

// In the service: allow controlled caching of absent values
@Cacheable(cacheNames = "products", key = "#id", sync = true)
public Optional&lt;ProductDto&gt; findProduct(UUID id) {
  return repo.findDtoById(id); // Short TTL when Optional.empty()
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  When caching null values to stop Cache Penetration, use a separate cache region or a much shorter TTL (30–60 s) than for positive hits, and remember to evict the null entry if that ID is later created.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Blindly adding <code>unless = "#result == null"</code> to every <code>@Cacheable</code> method out of habit: this leaves the service completely exposed to Cache Penetration attacks targeting non-existent keys.
</div>
""",
        },
        {
            "id": "sol-069",
            "q_id": "q-069",
            "num": "S69 (7.9):",
            "short_num": "S69",
            "title": "Graceful Shutdown in Spring Boot and Connection Draining in Kubernetes (preStop & terminationGracePeriodSeconds)",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> 502 errors during a Rolling Update stem from a <strong>Kubernetes architectural race condition</strong>: when terminating a Pod, Kubernetes executes in <em>parallel</em> (1) removing the Pod IP from <code>Endpoints/EndpointSlices</code> (asynchronously propagated to kube-proxy, CoreDNS, and Ingress) and (2) sending <code>SIGTERM</code> to the container. If Spring Boot receives <code>SIGTERM</code> immediately, it enters graceful shutdown and refuses new TCP connections before the Ingress stops routing traffic to it.</p>
<p>True zero-downtime requires coordinating four pieces:</p>
<ul>
  <li><strong>Pod <code>preStop</code> hook:</strong> A brief pause (e.g., <code>sleep 10</code>) before Kubernetes sends <code>SIGTERM</code> to the Java process, giving the load balancer time to remove the pod from rotation while Spring Boot continues serving in-flight and residual traffic.</li>
  <li><strong>Spring Boot Graceful Shutdown:</strong> Enable <code>server.shutdown=graceful</code> and size <code>spring.lifecycle.timeout-per-shutdown-phase</code> (e.g., <code>25s</code>) so active HTTP requests, Kafka/RabbitMQ consumers, and <code>ThreadPoolTaskExecutor</code> tasks (<code>setWaitForTasksToCompleteOnShutdown(true)</code>) finish cleanly.</li>
  <li><strong><code>terminationGracePeriodSeconds</code> larger than the sum:</strong> Must satisfy <code>terminationGracePeriodSeconds &gt; preStop + timeout-per-shutdown-phase + buffer</code> (e.g., <code>10s + 25s + 10s = 45s</code>) to avoid a premature <code>SIGKILL</code>.</li>
  <li><strong>Separated probes:</strong> Use Actuator's <code>/actuator/health/readiness</code> and <code>/actuator/health/liveness</code> (<code>management.endpoint.health.probes.enabled=true</code>) so the pod reports <code>REFUSING_TRAFFIC</code> immediately on shutdown.</li>
</ul>
<pre><code># application.yml
server:
  shutdown: graceful
spring:
  lifecycle:
    timeout-per-shutdown-phase: 25s
management:
  endpoint:
    health:
      probes:
        enabled: true

# Kubernetes Deployment (snippet)
# terminationGracePeriodSeconds: 45
# lifecycle:
#   preStop:
#     exec:
#       command: ["sh", "-c", "sleep 10"]</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Ensure the container runs Java as PID 1 (exec form <code>ENTRYPOINT ["java", "-jar", "app.jar"]</code>) rather than wrapped in a shell script without <code>exec</code>; otherwise <code>SIGTERM</code> never reaches the JVM and Kubernetes kills the pod with <code>SIGKILL</code> once the grace period expires.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Assuming that setting <code>server.shutdown=graceful</code> alone guarantees zero-downtime deployments in Kubernetes, ignoring asynchronous Endpoint propagation and the <code>preStop</code> hook.
</div>
""",
        },
        {
            "id": "sol-070",
            "q_id": "q-070",
            "num": "S70 (7.10):",
            "short_num": "S70",
            "title": "Stateless Horizontal Scaling, Spring Session with Redis, and Canary / Blue-Green Deployments with Feature Flags",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Using <strong>Sticky Sessions</strong> (cookie affinity on the load balancer) is a cloud-native anti-pattern: it prevents newly added HPA pods from receiving balanced traffic (active users stay pinned to overloaded older pods) and causes instant session/cart loss on any pod restart, deployment, or node failure.</p>
<p>To scale horizontally without friction, the application tier must be <strong>Stateless</strong>:</p>
<ul>
  <li><strong>Externalizing session state:</strong> If server-side sessions are required, integrate <strong>Spring Session Data Redis</strong> (<code>spring-session-data-redis</code>), which transparently replaces <code>HttpSession</code> via a servlet filter backed by Redis with a bounded TTL. For pure APIs, eliminate HTTP sessions altogether and use JWT/opaque tokens plus a dedicated persistent domain store for cart state.</li>
  <li><strong>Controlling session payload:</strong> Store only minimal identifiers and JSON-serialized state (never Java binary serialization) to avoid per-request latency overhead and cross-version incompatibilities during rolling updates.</li>
  <li><strong>Decoupling Deploy from Release:</strong> Wrap the new pricing engine behind a <strong>Feature Flag</strong> (e.g., OpenFeature / Unleash) so you can roll it out by user percentage or internal segment and kill-switch it in milliseconds without redeploying.</li>
</ul>
<table>
  <thead>
    <tr>
      <th>Strategy</th>
      <th>Mechanism</th>
      <th>When to Apply</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Blue-Green</strong></td>
      <td>Two identical full environments; instant traffic cutover.</td>
      <td>Instant 100% rollback needed; acceptable temporary 2x compute cost.</td>
    </tr>
    <tr>
      <td><strong>Canary Release</strong></td>
      <td>Progressive shift (1% -&gt; 10% -&gt; 50% -&gt; 100%) gated on SLO metrics.</td>
      <td>High-impact business changes (new pricing engine) requiring minimal blast radius.</td>
    </tr>
  </tbody>
</table>
<pre><code>@Configuration
@EnableRedisHttpSession(maxInactiveIntervalInSeconds = 1800)
public class SessionConfig {
  @Bean
  RedisSerializer&lt;Object&gt; springSessionDefaultRedisSerializer() {
    return new GenericJackson2JsonRedisSerializer();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  In both Canary and Blue-Green deployments, old and new application versions coexist against the same database and Redis cache. Every schema or serialized payload change must therefore follow the <strong>Expand &amp; Contract</strong> pattern (backward-compatible across at least N-1 versions).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Relying on default Java serialization (<code>Serializable</code>) in Spring Session with Redis: adding or renaming a single field during a Canary rollout triggers <code>InvalidClassException</code> and kicks active users out of their sessions.
</div>
""",
        },
    ],
}


MODULE_ENTERPRISE_SECURITY = {
    "id": "enterprise-security",
    "num": "8",
    "name": "Enterprise Security (Spring Security 6, OAuth2/OIDC)",
    "tag": "Q71–Q80 · Security & Zero-Trust",
    "description": (
        "Enterprise security architecture with Spring Security 6, OAuth2/OIDC "
        "identity validation, the BFF pattern for SPAs, granular RBAC/ABAC "
        "authorization, and Zero-Trust communication with mTLS. Covers secrets "
        "governance, Actuator hardening, OWASP API Top 10 prevention, and "
        "context isolation across asynchronous threads and multi-tenant environments."
    ),
    "questions": [
        {
            "id": "q-071",
            "sol_id": "sol-071",
            "num": "Q71 (8.1):",
            "short_num": "Q71",
            "title": "Spring Security 6 Internals, Lambda DSL, and Multiple SecurityFilterChain Beans with @Order",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A Spring Boot 3 application exposes in a single deployment: (1) a "
                "stateless JWT-authenticated REST API under <code>/api/**</code>, (2) "
                "an admin portal under <code>/admin/**</code> using OAuth2 Login and "
                "sessions, and (3) public endpoints under <code>/public/**</code>. "
                "While migrating from Spring Security 5, the team tries to put all rules "
                "into a single <code>SecurityFilterChain</code> bean and runs into 302 "
                "redirect loops on API calls. How would you structure this?"
            ),
            "focus_points": [
                "Internal Servlet container pipeline: <code>DelegatingFilterProxy</code> -&gt; <code>FilterChainProxy</code> -&gt; <code>SecurityFilterChain</code>.",
                "Declaring multiple <code>SecurityFilterChain</code> beans ordered with <code>@Order</code> and scoped via <code>securityMatcher(...)</code>.",
                "Mandatory Spring Security 6 Lambda DSL (removal of <code>.and()</code> and <code>WebSecurityConfigurerAdapter</code>).",
                "Why to prefer <code>permitAll()</code> over <code>web.ignoring()</code> to keep security headers intact."
            ],
            "interviewer_signal": (
                "Verifies understanding of the Spring Security 6 filter pipeline and "
                "the ability to isolate incompatible authentication strategies "
                "(stateless vs. stateful) without side effects."
            ),
        },
        {
            "id": "q-072",
            "sol_id": "sol-072",
            "num": "Q72 (8.2):",
            "short_num": "Q72",
            "title": "OAuth2 Resource Server: Stateless JWT Validation (JWKS) vs. Token Introspection and Revocation",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "In a banking platform with 30 Spring Boot microservices protected as "
                "OAuth2 Resource Servers, the Security team requires revoking access "
                "for a compromised user in under 10 seconds, while the Architecture "
                "team wants to keep local stateless JWT validation to avoid a single "
                "point of failure and extra latency. How do you evaluate JWT vs. Opaque "
                "Tokens (Introspection), and what hybrid architecture do you propose?"
            ),
            "focus_points": [
                "Full JWT validation in Spring Boot: signature via cached/rotating JWKS, <code>iss</code>, <code>aud</code>, <code>exp</code>, and <code>nbf</code>.",
                "Trade-offs between stateless JWT and Opaque Tokens with RFC 7662 Token Introspection (latency, IdP coupling, claim privacy).",
                "Revocation strategies with JWT: very short-lived Access Tokens (2–5 min) + Refresh Token Rotation, or a bounded Redis denylist / Phantom Token pattern.",
                "Strict validation of the <code>aud</code> (audience) claim to prevent cross-service token confusion."
            ],
            "interviewer_signal": (
                "Evaluates architectural security maturity: there is no magic way to "
                "revoke pure stateless JWTs; the candidate must articulate short TTLs, "
                "Phantom Tokens at the Gateway, or a distributed revocation list."
            ),
        },
        {
            "id": "q-073",
            "sol_id": "sol-073",
            "num": "Q73 (8.3):",
            "short_num": "Q73",
            "title": "Modern SPA Security: localStorage Risks and the BFF Pattern with HttpOnly/SameSite Cookies",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A React/Angular SPA runs the OAuth2 Authorization Code + PKCE flow "
                "directly in the browser and stores the Access Token and Refresh Token "
                "in <code>localStorage</code> to send them in the <code>Authorization: "
                "Bearer</code> header. A security audit flags this design as high risk. "
                "Why is it vulnerable, and how would you implement the BFF (Backend "
                "for Frontend) pattern using Spring Cloud Gateway?"
            ),
            "focus_points": [
                "Why <code>localStorage</code> and <code>sessionStorage</code> expose tokens to exfiltration under any XSS (even via a compromised npm dependency).",
                "BFF architecture: the browser holds only an <code>HttpOnly</code>, <code>Secure</code>, <code>SameSite=Lax/Strict</code> session cookie with the Gateway.",
                "The BFF acts as a confidential OAuth2 client (<code>oauth2Login</code>), stores tokens in Redis, and applies <code>TokenRelay</code> to internal microservices.",
                "Mandatory implication of using cookies: re-enabling proper CSRF protection (e.g., <code>CookieCsrfTokenRepository</code>)."
            ],
            "interviewer_signal": (
                "Verifies knowledge of current IETF guidance (OAuth 2.0 for Browser-Based "
                "Applications) and how Spring Cloud Gateway implements the BFF pattern "
                "in production."
            ),
        },
        {
            "id": "q-074",
            "sol_id": "sol-074",
            "num": "Q74 (8.4):",
            "short_num": "Q74",
            "title": "Service-to-Service Security (M2M): Client Credentials vs. mTLS and Identity Propagation (Token Exchange)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "In a Spring Boot microservice mesh, the Orders service needs to call "
                "the Payments and Notifications services. Today they rely on being "
                "inside the same VPC with no internal authentication and forward the "
                "end user's exact JWT to every internal service. How do you evolve "
                "this toward Zero-Trust combining mTLS, OAuth2 Client Credentials, and "
                "secure identity propagation?"
            ),
            "focus_points": [
                "Why VPC perimeter security is insufficient (lateral movement) and what Zero-Trust with mTLS provides (workload identity via SPIFFE/short-lived certs).",
                "When to use OAuth2 <code>client_credentials</code> (pure M2M flows without a user) vs. user identity propagation.",
                "Risks of forwarding the same user JWT across multiple hops (overly broad audience in <code>Token Relay</code>) vs. <strong>OAuth2 Token Exchange (RFC 8693)</strong> with privilege downscoping.",
                "Automated mTLS certificate rotation with a Service Mesh (Istio/Linkerd) or Spring Boot 3.1+ SSL Bundles."
            ],
            "interviewer_signal": (
                "Distinguishes Staff-level engineers who separate transport/workload "
                "identity (mTLS) from business identity/authorization (OAuth2), and "
                "mitigate the <em>confused deputy</em> problem across call chains."
            ),
        },
        {
            "id": "q-075",
            "sol_id": "sol-075",
            "num": "Q75 (8.5):",
            "short_num": "Q75",
            "title": "Granular Authorization in Spring Security 6: RBAC vs. ABAC with @EnableMethodSecurity and AuthorizationManager",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A multi-country Spring Boot ERP started with simple roles "
                "(<code>ROLE_USER</code>, <code>ROLE_MANAGER</code>), but now must "
                "enforce complex rules: 'an approver can only authorize invoices from "
                "their own region, below 50,000 EUR, and only if they did not create "
                "them.' Additionally, the team conflates OAuth2 scopes with user roles. "
                "How do you design granular authorization in Spring Security 6?"
            ),
            "focus_points": [
                "Conceptual and practical difference between <strong>Scopes</strong> (what the client application may do) and <strong>Roles/Permissions</strong> (what the user may do).",
                "Where RBAC breaks down (role explosion) and how to move to ABAC/PBAC evaluating subject, resource, action, and environment attributes.",
                "Using <code>@EnableMethodSecurity</code>, authorization beans in <code>@PreAuthorize</code> (avoiding complex logic in SpEL strings), and custom <code>AuthorizationManager</code>.",
                "Integrating external policy engines (OPA / Cedar) when policies must be shared across polyglot services."
            ],
            "interviewer_signal": (
                "Evaluates clean authorization design: separating scopes from roles, "
                "avoiding unreadable/untestable SpEL, and choosing between in-code "
                "authorization vs. an external policy engine."
            ),
        },
        {
            "id": "q-076",
            "sol_id": "sol-076",
            "num": "Q76 (8.6):",
            "short_num": "Q76",
            "title": "CSRF and CORS in Stateless REST APIs vs. Cookie-Based Apps: Mitigations and Critical Mistakes",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "During a code review you find two patterns in production: (1) a "
                "cookie-based BFF has <code>csrf.disable()</code> 'because it's "
                "JSON/REST', and (2) an API configures <code>allowedOriginPatterns('*')</code> "
                "together with <code>allowCredentials(true)</code> 'to fix local CORS "
                "errors'. Explain the exact risks of both mistakes and how to configure "
                "CSRF and CORS properly in Spring Security 6."
            ),
            "focus_points": [
                "When disabling CSRF is safe (strictly <code>Authorization: Bearer</code> header auth with no cookies) and why keeping it is critical whenever cookies are used.",
                "Spring Security 6 CSRF setup for SPAs (<code>CookieCsrfTokenRepository</code> + <code>SpaCsrfTokenRequestHandler</code> for BREACH protection).",
                "Why CORS is a browser policy (not a server firewall) and the danger of reflecting any origin with <code>allowCredentials(true)</code>.",
                "Execution order: registering CORS inside Spring Security (<code>http.cors(...)</code>) so preflight <code>OPTIONS</code> requests are not rejected with 401."
            ],
            "interviewer_signal": (
                "Tests solid web security fundamentals: distinguishing CSRF and CORS "
                "threat models and knowing Spring Security 6's updated CSRF token "
                "handling."
            ),
        },
        {
            "id": "q-077",
            "sol_id": "sol-077",
            "num": "Q77 (8.7):",
            "short_num": "Q77",
            "title": "Enterprise Secrets Management (Vault / Secret Managers), Dynamic Rotation, and PII Leak Prevention",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A PCI-DSS audit uncovers Jasypt-encrypted database passwords committed "
                "to Git, static credentials unrotated for 2 years, and Bearer tokens "
                "printed in logs whenever an HTTP client fails. What secrets management "
                "and PII protection architecture would you design for Spring Boot "
                "microservices on Kubernetes or the cloud?"
            ),
            "focus_points": [
                "Why encrypting secrets in Git is not enough, and how to integrate HashiCorp Vault or Cloud Secret Managers (AWS/GCP/Azure) using Workload Identity / Kubernetes Auth.",
                "Dynamic database credentials (Vault Database Secrets Engine) and zero-downtime rotation (<code>@RefreshScope</code> / HikariCP refresh).",
                "Preventing log leaks: masking in Logback/JSON encoders, avoiding default <code>toString()</code> on DTOs containing PII, and never logging <code>Authorization</code>/<code>Cookie</code> headers.",
                "Automated secret scanning in CI/CD (pre-commit / gitleaks) and least-privilege access."
            ],
            "interviewer_signal": (
                "Measures operational and compliance maturity: moving from shared static "
                "secrets to ephemeral auto-rotated credentials and defense-in-depth in "
                "observability."
            ),
        },
        {
            "id": "q-078",
            "sol_id": "sol-078",
            "num": "Q78 (8.8):",
            "short_num": "Q78",
            "title": "Spring Boot Actuator Hardening: Dedicated Port, Minimal Exposure, and Sensitive Endpoint Protection",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "To simplify production debugging, a team enabled "
                "<code>management.endpoints.web.exposure.include=*</code> on the same "
                "port 8080 as the public API, exposing <code>/actuator/env</code>, "
                "<code>/actuator/beans</code>, and <code>/actuator/heapdump</code>. A "
                "pentester extracted AWS credentials and active user sessions in 5 "
                "minutes. How do you harden Spring Boot Actuator for production?"
            ),
            "focus_points": [
                "Real attack vector of <code>/heapdump</code> (extracts secrets from JVM memory even when <code>/env</code> masks them), <code>/env</code>, <code>/mappings</code>, and <code>/loggers</code>.",
                "Minimal exposure principle: expose only <code>health</code> and <code>prometheus</code>/<code>metrics</code>, explicitly disabling dangerous endpoints.",
                "Separating the management plane onto an internal port (<code>management.server.port</code>) not routed by the public Ingress/API Gateway.",
                "Dedicated authentication and <code>show-details=when-authorized</code> so <code>/actuator/health</code> never leaks internal topology."
            ],
            "interviewer_signal": (
                "Checks critical Spring Boot production hygiene: a publicly exposed "
                "<code>/heapdump</code> is one of the most frequently exploited "
                "vulnerabilities in enterprise Java."
            ),
        },
        {
            "id": "q-079",
            "sol_id": "sol-079",
            "num": "Q79 (8.9):",
            "short_num": "Q79",
            "title": "Mitigating OWASP API Top 10 in Spring Boot: BOLA/IDOR, Mass Assignment, and SQL Injection",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A security review of a Spring Boot insurance API uncovers three "
                "critical findings: (1) any authenticated user can view another "
                "customer's policy by changing the numeric ID in <code>GET /api/policies/1042</code>, "
                "(2) <code>PUT /api/users/me</code> binds directly to the JPA "
                "<code>User</code> entity allowing callers to overwrite <code>role=ADMIN</code>, "
                "and (3) a dynamic search endpoint concatenates the <code>sortBy</code> "
                "parameter into a JPQL query. How do you fix all three at the root?"
            ),
            "focus_points": [
                "<strong>API1 BOLA/IDOR:</strong> mandatory ownership verification in service/repository (<code>findByIdAndOwnerId</code>) or resource-based authorization; UUIDs do not replace access control.",
                "<strong>API3 BOPLA / Mass Assignment:</strong> ban JPA entities in <code>@RequestBody</code>; use explicit input DTOs/<code>record</code>s with Bean Validation and strict output projections.",
                "<strong>SQL/JPQL Injection:</strong> parameterized queries, Criteria API, and a strict <strong>allowlist</strong> for dynamic column names in <code>ORDER BY</code> (which cannot be bound with <code>?</code>).",
                "Automated security tests (negative BOLA test cases) in the CI pipeline."
            ],
            "interviewer_signal": (
                "Evaluates mastery of the most common OWASP API Security Top 10 flaws "
                "and confirms the candidate knows bind parameters do not protect "
                "dynamic identifiers like <code>ORDER BY</code> and UUIDs do not prevent IDOR."
            ),
        },
        {
            "id": "q-080",
            "sol_id": "sol-080",
            "num": "Q80 (8.10):",
            "short_num": "Q80",
            "title": "SecurityContext Propagation in Async Code (Virtual Threads / @Async) and Multi-Tenant Isolation",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "A multi-tenant B2B SaaS built with Spring Boot uses <code>@Async</code> "
                "and <code>CompletableFuture</code> to generate reports in parallel. "
                "Two severe production bugs emerge: <code>@Async</code> methods fail "
                "with <code>AccessDeniedException</code> because they lose the "
                "<code>SecurityContext</code>, and after a quick patch storing "
                "<code>tenantId</code> in a <code>ThreadLocal</code>, one customer "
                "receives another tenant's data on reused pool threads. How do you "
                "architect safe context propagation and multi-tenant isolation?"
            ),
            "focus_points": [
                "Why <code>SecurityContextHolder</code> (<code>MODE_THREADLOCAL</code>) does not automatically propagate across <code>@Async</code> or <code>CompletableFuture.supplyAsync</code>.",
                "Safe propagation via <code>DelegatingSecurityContextAsyncTaskExecutor</code>, <code>TaskDecorator</code> (mandatory cleanup in <code>finally</code>), and Micrometer <code>ContextSnapshot</code>.",
                "Cross-tenant contamination risk on reused thread-pool workers and why to avoid <code>MODE_INHERITABLETHREADLOCAL</code> with pools.",
                "Transitioning to Virtual Threads and <code>ScopedValue</code> (Java 21+ preview / 25) + defense-in-depth with PostgreSQL Row-Level Security (RLS)."
            ],
            "interviewer_signal": (
                "Differentiates Staff/Principal engineers who understand <code>ThreadLocal</code> "
                "leaks in thread pools, design multi-layer tenant isolation (application "
                "+ DB), and track modern Java concurrency evolution."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-071",
            "q_id": "q-071",
            "num": "S71 (8.1):",
            "short_num": "S71",
            "title": "Spring Security 6 Internals, Lambda DSL, and Multiple SecurityFilterChain Beans with @Order",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Inside the Servlet container, Spring Security intercepts every request via <code>DelegatingFilterProxy</code> (bridging the servlet container into the Spring application context), which delegates to <code>FilterChainProxy</code>. It evaluates registered <code>SecurityFilterChain</code> beans in order and executes <strong>only the first chain whose <code>securityMatcher</code> matches</strong> the incoming request.</p>
<p>The 302 redirect loop on <code>/api/**</code> happens because combining <code>oauth2Login()</code> and the REST API in one chain causes any API authentication failure to trigger <code>LoginUrlAuthenticationEntryPoint</code> instead of returning <code>401 Unauthorized</code>. The idiomatic Spring Security 6 solution is to declare <strong>multiple isolated <code>SecurityFilterChain</code> beans</strong> with <code>@Order</code> and the Lambda DSL:</p>
<pre><code>@Configuration
@EnableWebSecurity
public class SecurityConfig {

  @Bean @Order(1)
  SecurityFilterChain apiChain(HttpSecurity http) throws Exception {
    return http
        .securityMatcher("/api/**")
        .csrf(AbstractHttpConfigurer::disable)
        .sessionManagement(s -&gt; s.sessionCreationPolicy(
            SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(a -&gt; a.anyRequest().authenticated())
        .oauth2ResourceServer(o -&gt; o.jwt(Customizer.withDefaults()))
        .build();
  }

  @Bean @Order(2)
  SecurityFilterChain webChain(HttpSecurity http) throws Exception {
    return http
        .authorizeHttpRequests(a -&gt; a
            .requestMatchers("/public/**").permitAll()
            .requestMatchers("/admin/**").hasRole("ADMIN")
            .anyRequest().authenticated())
        .oauth2Login(Customizer.withDefaults())
        .build();
  }
}</code></pre>
<ul>
  <li><strong>Ordering golden rule:</strong> The most specific chains (<code>@Order(1)</code> with <code>securityMatcher("/api/**")</code>) come first; the catch-all chain without a matcher acts as the fallback at the end.</li>
  <li><strong><code>permitAll()</code> vs. <code>web.ignoring()</code>:</strong> Use <code>permitAll()</code> for <code>/public/**</code> so Spring Security still applies defensive HTTP headers (<code>X-Content-Type-Options</code>, <code>X-Frame-Options</code>, HSTS, CSP).</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Isolating filter chains by attack surface (stateless API, stateful Web, Actuator) makes security configuration auditable, predictable, and straightforward to verify with <code>@WebMvcTest</code> and <code>MockMvc</code>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Forgetting <code>securityMatcher(...)</code> on the <code>@Order(1)</code> chain: it will match 100% of routes (<code>/**</code>), rendering the <code>@Order(2)</code> chain completely unreachable.
</div>
""",
        },
        {
            "id": "sol-072",
            "q_id": "q-072",
            "num": "S72 (8.2):",
            "short_num": "S72",
            "title": "OAuth2 Resource Server: Stateless JWT Validation (JWKS) vs. Token Introspection and Revocation",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Choosing between self-contained JWTs and Opaque Tokens with Introspection (RFC 7662) is a direct trade-off between <strong>latency/autonomy</strong> and <strong>immediate revocation/privacy</strong>:</p>
<table>
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Stateless JWT (JWKS)</th>
      <th>Opaque Token (Introspection)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Performance</strong></td>
      <td>Local cryptographic validation (~0.1 ms) using cached IdP JWKS.</td>
      <td>Network call to the IdP per request (or short-lived cache on the Resource Server).</td>
    </tr>
    <tr>
      <td><strong>Revocation</strong></td>
      <td>Valid until <code>exp</code> unless extra state is checked.</td>
      <td>Immediate as soon as the session is revoked at the Authorization Server.</td>
    </tr>
    <tr>
      <td><strong>Privacy</strong></td>
      <td>Claims are Base64-readable if exposed to clients; never embed secrets or sensitive PII.</td>
      <td>Random opaque string; claims never leave the internal perimeter.</td>
    </tr>
  </tbody>
</table>
<p><strong>Recommended banking architecture (Hybrid / Phantom Token):</strong> At the edge (API Gateway), issue an <strong>Opaque Token</strong> to external clients and perform cached introspection/exchange into a short-lived internal JWT—<strong>or</strong> use JWTs with a <strong>very short TTL (2–5 min)</strong> + Refresh Token Rotation at the IdP, paired with an <strong>emergency Redis denylist</strong> (keyed by <code>jti</code> or <code>sub + iat</code> with TTL equal to the token's remaining lifetime) checked via an <code>OAuth2TokenValidator&lt;Jwt&gt;</code> for explicit revocation events (account takeover / forced logout).</p>
<pre><code>@Bean
JwtDecoder jwtDecoder(
    @Value("${security.oauth2.issuer}") String issuer,
    RevocationCacheService revocationCache) {
  NimbusJwtDecoder decoder = JwtDecoders.fromIssuerLocation(issuer);
  OAuth2TokenValidator&lt;Jwt&gt; withIssuer =
      JwtValidators.createDefaultWithIssuer(issuer);
  OAuth2TokenValidator&lt;Jwt&gt; audienceAndRevocation = jwt -&gt; {
    if (!jwt.getAudience().contains("banking-api")) {
      return OAuth2TokenValidatorResult.failure(
          new OAuth2Error("invalid_token", "Bad audience", null));
    }
    if (revocationCache.isRevoked(jwt.getId())) {
      return OAuth2TokenValidatorResult.failure(
          new OAuth2Error("invalid_token", "Token revoked", null));
    }
    return OAuth2TokenValidatorResult.success();
  };
  decoder.setJwtValidator(new DelegatingOAuth2TokenValidator&lt;&gt;(
      withIssuer, audienceAndRevocation));
  return decoder;
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Always validate <code>iss</code> (issuer) and <code>aud</code> (audience) in addition to signature and expiration. Spring Security validates <code>iss</code> and <code>exp/nbf</code> by default, but <code>aud</code> validation must be added explicitly so a token issued for another microservice cannot be replayed here.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Issuing JWTs with a 24-hour or 7-day expiration and no revocation mechanism, or weakening signature/algorithm validation (enabling <code>alg: none</code> or RS256/HS256 key-confusion attacks).
</div>
""",
        },
        {
            "id": "sol-073",
            "q_id": "q-073",
            "num": "S73 (8.3):",
            "short_num": "S73",
            "title": "Modern SPA Security: localStorage Risks and the BFF Pattern with HttpOnly/SameSite Cookies",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Storing Access Tokens or Refresh Tokens in <code>localStorage</code> or <code>sessionStorage</code> exposes user identity to any script running on the SPA's origin. In modern frontend ecosystems (hundreds of npm packages and third-party scripts), a single <strong>XSS</strong> vulnerability lets an attacker silently exfiltrate tokens and impersonate the user from anywhere until the tokens expire.</p>
<p>Following the current IETF <em>OAuth 2.0 for Browser-Based Applications</em> best current practice, the recommended enterprise architecture is the <strong>BFF (Backend for Frontend) pattern</strong> implemented with <strong>Spring Cloud Gateway</strong>:</p>
<ul>
  <li><strong>Zero tokens in the browser:</strong> The BFF executes the OAuth2 Authorization Code + PKCE flow as a confidential client (keeping <code>client_secret</code> safely server-side).</li>
  <li><strong>Hardened session cookie:</strong> The BFF issues only a session cookie marked <code>HttpOnly</code> (inaccessible to JavaScript), <code>Secure</code> (HTTPS only), and <code>SameSite=Lax</code> (or <code>Strict</code>). Session state and OAuth2 tokens live in Redis (Spring Session).</li>
  <li><strong>Token Relay to microservices:</strong> When the SPA calls <code>/api/orders</code> on the BFF's same origin, the Gateway validates the cookie, retrieves the Access Token from Redis (refreshing it automatically if expired), and injects the <code>Authorization: Bearer ...</code> header on the internal call to the Resource Server.</li>
  <li><strong>Mandatory CSRF protection:</strong> Because the browser once again authenticates via cookies, the BFF must enforce CSRF tokens (Double Submit Cookie pattern via <code>CookieCsrfTokenRepository</code>).</li>
</ul>
<pre><code># Spring Cloud Gateway (BFF) - application.yml
spring:
  cloud:
    gateway:
      default-filters:
        - TokenRelay=
      routes:
        - id: orders-api
          uri: http://orders-service:8080
          predicates:
            - Path=/api/orders/**
server:
  servlet:
    session:
      cookie:
        http-only: true
        secure: true
        same-site: lax</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  The BFF introduces edge session state (horizontally scaled with Spring Session + Redis) and a 1–2 ms proxy hop, but completely eliminates XSS token theft and drastically simplifies security logic inside the SPA.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Claiming that "PKCE protects tokens stored in <code>localStorage</code>": PKCE only prevents authorization-code interception during the initial exchange; it provides zero defense against subsequent XSS token theft.
</div>
""",
        },
        {
            "id": "sol-074",
            "q_id": "q-074",
            "num": "S74 (8.4):",
            "short_num": "S74",
            "title": "Service-to-Service Security (M2M): Client Credentials vs. mTLS and Identity Propagation (Token Exchange)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Relying on the internal VPC network (perimeter security) violates <strong>Zero-Trust</strong>: if a single pod is compromised or an SSRF bug occurs, an attacker can call Payments directly without restriction. A mature Zero-Trust architecture combines <strong>two complementary layers</strong>: workload identity (transport) and business identity/authorization (application).</p>
<ul>
  <li><strong>Transport layer — mTLS (Mutual TLS):</strong> Both client and server present short-lived X.509 certificates (automatically rotated by a Service Mesh like Istio/SPIFFE or via <strong>Spring Boot SSL Bundles</strong> with hot reload). This guarantees encryption in transit and strong cryptographic workload identity.</li>
  <li><strong>Pure M2M (no end user) — OAuth2 Client Credentials:</strong> Ideal for batch jobs, cron tasks, or system-level calls (Orders -&gt; Notifications). Spring Security handles token acquisition and caching automatically via <code>OAuth2AuthorizedClientManager</code>.</li>
  <li><strong>User identity propagation — Token Relay vs. Token Exchange (RFC 8693):</strong> Blindly forwarding the user's JWT across every microservice (Token Relay) forces broad audiences and overly permissive scopes (<em>confused deputy</em> risk). For sensitive operations (Orders -&gt; Payments), use <strong>OAuth2 Token Exchange (RFC 8693)</strong>: Orders exchanges the user token for a new token with a strict audience (<code>aud: payments-service</code>), narrowed scope (<code>payments:charge</code>), and an <code>act</code> (actor) claim identifying which service is acting on the user's behalf.</li>
</ul>
<pre><code>// M2M client in Spring Boot 3.3+ using RestClient + Client Credentials
@Bean
RestClient notificationsClient(
    RestClient.Builder builder,
    OAuth2AuthorizedClientManager clientManager) {
  var interceptor = new OAuth2ClientHttpRequestInterceptor(clientManager);
  interceptor.setClientRegistrationIdResolver(
      req -&gt; "notifications-m2m");
  return builder
      .baseUrl("https://notifications.internal")
      .requestInterceptor(interceptor)
      .build();
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  mTLS delivers service-to-service authentication with near-zero latency (offloaded to sidecar/eBPF), but carries neither end-user business claims nor granular scopes. Pairing mTLS at the infrastructure layer with JWT/Token Exchange at the HTTP layer delivers genuine defense in depth.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Sharing a single static global API key across all internal microservices, or forwarding the end user's JWT with <code>aud: *</code> without restricting permissions across services of different criticality tiers.
</div>
""",
        },
        {
            "id": "sol-075",
            "q_id": "q-075",
            "num": "S75 (8.5):",
            "short_num": "S75",
            "title": "Granular Authorization in Spring Security 6: RBAC vs. ABAC with @EnableMethodSecurity and AuthorizationManager",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> First, resolve the common confusion between <strong>Scopes</strong> and <strong>Roles</strong>: OAuth2 <em>scopes</em> (e.g., <code>SCOPE_invoices:write</code>) constrain what the delegated <strong>client application</strong> is allowed to do; <em>roles/permissions</em> (e.g., <code>ROLE_APPROVER</code>) define what the <strong>user</strong> is allowed to do. In Spring Security 6, a delegated request must satisfy both.</p>
<p>For context- and resource-dependent rules ('same region, amount &lt; 50,000 EUR, separation of duties creator != approver'), <strong>pure RBAC breaks down</strong> due to combinatorial role explosion (<code>APPROVER_EU_UNDER50K</code>). The solution is <strong>ABAC (Attribute-Based Access Control)</strong> using <code>@EnableMethodSecurity</code> (the modern replacement for <code>@EnableGlobalMethodSecurity</code>), delegating policy evaluation to a strongly typed, unit-testable Java bean (or a custom <code>AuthorizationManager</code> on routes/methods):</p>
<pre><code>@Component("invoiceAuthz")
public class InvoiceAuthorizationService {

  public boolean canApprove(Authentication auth, Invoice invoice) {
    var user = (CorporatePrincipal) auth.getPrincipal();
    boolean hasRole = auth.getAuthorities().stream()
        .anyMatch(a -&gt; a.getAuthority().equals("ROLE_APPROVER"));
    boolean sameRegion = user.region().equals(invoice.region());
    boolean withinLimit = invoice.amount().compareTo(
        new BigDecimal("50000")) &lt; 0;
    boolean notCreator = !invoice.createdBy().equals(user.userId());
    return hasRole &amp;&amp; sameRegion &amp;&amp; withinLimit &amp;&amp; notCreator;
  }
}

@Service
public class InvoiceService {
  @PreAuthorize("@invoiceAuthz.canApprove(authentication, #invoice)")
  public void approve(Invoice invoice) {
    // Executed only when the full ABAC policy passes
  }
}</code></pre>
<ul>
  <li><strong>Separation of concerns:</strong> Avoid embedding complex business rules inside SpEL strings; delegating to a Java bean enables safe refactoring, auditing, and direct unit tests.</li>
  <li><strong>Externalization (PBAC):</strong> When identical rules must be enforced across Java, Go, and Python microservices—or updated without redeploying—externalize the Policy Decision Point (PDP) to <strong>Open Policy Agent (OPA)</strong> or <strong>AWS Verified Permissions / Cedar</strong>.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Spring Security 6 also supports <code>@AuthorizeReturnObject</code> and custom meta-annotations (e.g., <code>@CanApproveInvoice</code>) to cut SpEL boilerplate and centralize domain authorization semantics.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Treating OAuth2 scopes as end-user roles, or enforcing authorization checks only in REST controllers while leaving the service layer unprotected from other entry points (messaging, GraphQL, batch jobs).
</div>
""",
        },
        {
            "id": "sol-076",
            "q_id": "q-076",
            "num": "S76 (8.6):",
            "short_num": "S76",
            "title": "CSRF and CORS in Stateless REST APIs vs. Cookie-Based Apps: Mitigations and Critical Mistakes",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Both findings are critical vulnerabilities caused by misunderstanding the CSRF and CORS threat models:</p>
<ul>
  <li><strong>Mistake 1 (<code>csrf.disable()</code> on a cookie-based BFF):</strong> CSRF exploits the fact that browsers automatically attach session cookies to cross-site requests, regardless of whether the payload is form-encoded or JSON. Disabling CSRF is safe <strong>only in strictly stateless APIs authenticated via explicit headers</strong> (<code>Authorization: Bearer</code>) that browsers never attach automatically. On a cookie-based BFF, enable CSRF with <code>CookieCsrfTokenRepository.withHttpOnlyFalse()</code> paired with Spring Security 6's updated request handler (<code>CsrfTokenRequestAttributeHandler</code> / <code>SpaCsrfTokenRequestHandler</code> to preserve BREACH XOR protection).</li>
  <li><strong>Mistake 2 (<code>allowedOriginPatterns("*")</code> + <code>allowCredentials(true)</code>):</strong> While the CORS spec forbids literal <code>Access-Control-Allow-Origin: *</code> with credentials, Spring's <code>allowedOriginPatterns("*")</code> dynamically echoes back the attacker's <code>Origin</code> header. That lets any malicious site issue credentialed requests with the victim's cookies and <strong>read private API responses</strong>.</li>
</ul>
<pre><code>@Bean
CorsConfigurationSource corsConfigurationSource(
    @Value("${app.cors.allowed-origins}") List&lt;String&gt; origins) {
  var cfg = new CorsConfiguration();
  cfg.setAllowedOrigins(origins); // Exact allowlist, never "*"
  cfg.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE"));
  cfg.setAllowedHeaders(List.of(
      "Authorization", "Content-Type", "X-XSRF-TOKEN"));
  cfg.setAllowCredentials(true);
  cfg.setMaxAge(3600L);
  var source = new UrlBasedCorsConfigurationSource();
  source.registerCorsConfiguration("/api/**", cfg);
  return source;
}

// In SecurityFilterChain: enable http.cors(Customizer.withDefaults())
// so preflight OPTIONS requests run before authentication filters.</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Remember that <strong>CORS is a browser-enforced control</strong>, not a server-side firewall: tools like <code>curl</code> or backend scripts ignore CORS completely. Never treat CORS rules as a substitute for server-side authentication and authorization.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Claiming that "because the API consumes <code>application/json</code> or uses <code>SameSite=Lax</code>, CSRF is no longer needed": simple requests or compromised subdomains can still exploit mutating endpoints if defense in depth is turned off.
</div>
""",
        },
        {
            "id": "sol-077",
            "q_id": "q-077",
            "num": "S77 (8.7):",
            "short_num": "S77",
            "title": "Enterprise Secrets Management (Vault / Secret Managers), Dynamic Rotation, and PII Leak Prevention",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Storing Jasypt-encrypted secrets in Git only shifts the problem (the master key is often shared manually, there is no granular access audit or automated rotation, and Git history retains encrypted blobs forever). PCI-DSS and enterprise compliance require externalizing the entire secrets lifecycle:</p>
<ul>
  <li><strong>Centralized vault &amp; Secret-Zero elimination:</strong> Use <strong>HashiCorp Vault</strong> or Cloud Secret Managers (AWS Secrets Manager / GCP Secret Manager / Azure Key Vault). Kubernetes pods authenticate using their <strong>ServiceAccount JWT / Workload Identity</strong>, eliminating static bootstrap credentials.</li>
  <li><strong>Dynamic credentials &amp; zero-downtime rotation:</strong> Vault's <em>Database Secrets Engine</em> mints ephemeral PostgreSQL/Oracle users unique to each instance with a bounded lease (e.g., 1–4 h). With <strong>Spring Cloud Vault</strong> (<code>spring.config.import=vault://</code>), lease renewal is automatic and credential rotation refreshes the HikariCP pool (or integrates via External Secrets Operator + controlled reload).</li>
  <li><strong>Preventing PII and token leaks in logs:</strong> Never log <code>Authorization</code>, <code>Cookie</code>, or <code>Set-Cookie</code> headers in HTTP clients or filters; mask PANs, national IDs, and emails at the Logback JSON encoder level (<code>MaskingMessageProvider</code> / structural regex); and override <code>toString()</code> on DTOs/<code>record</code>s carrying sensitive fields so exceptions cannot accidentally dump them.</li>
  <li><strong>CI/CD guardrails:</strong> Enforce automated secret scanning (<code>gitleaks</code> / <code>trufflehog</code>) in pre-commit hooks and pull-request pipelines.</li>
</ul>
<pre><code># application.yml with Spring Cloud Vault (Kubernetes Auth + dynamic DB)
spring:
  config:
    import: vault://
  cloud:
    vault:
      authentication: KUBERNETES
      kubernetes:
        role: payments-service-role
      database:
        enabled: true
        role: payments-rw-dynamic
        backend: database</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Prefer mounting secrets as in-memory files (<code>tmpfs</code> via CSI Secrets Store Driver) or fetching them over API (Spring Cloud Vault) over injecting them as process environment variables, since environment variables frequently leak into crash dumps, <code>/proc/self/environ</code>, and diagnostic reports.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Enabling <code>logging.level.org.springframework.web.client=DEBUG</code> or <code>feign.client.config.default.loggerLevel=FULL</code> in production: it dumps plaintext Bearer tokens, API keys, and customer PII straight into ELK/Datadog.
</div>
""",
        },
        {
            "id": "sol-078",
            "q_id": "q-078",
            "num": "S78 (8.8):",
            "short_num": "S78",
            "title": "Spring Boot Actuator Hardening: Dedicated Port, Minimal Exposure, and Sensitive Endpoint Protection",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Setting <code>management.endpoints.web.exposure.include=*</code> on the public port is a maximum-severity vulnerability. Even though Spring Boot 3 masks values in <code>/actuator/env</code> by default, <strong><code>/actuator/heapdump</code> downloads the entire JVM memory heap</strong>, from which an attacker can extract database passwords, AWS keys, active JWTs, and in-flight user PII in seconds. Endpoints like <code>/mappings</code>, <code>/beans</code>, and <code>/loggers</code> also aid reconnaissance or allow degrading the service by flipping log levels to TRACE.</p>
<p>Mandatory production hardening applies four defense-in-depth controls:</p>
<ul>
  <li><strong>Strict minimal exposure (Allowlist):</strong> Expose only <code>health</code>, <code>info</code>, and <code>prometheus</code> (if using pull scraping). Explicitly disable <code>heapdump</code>, <code>threaddump</code>, and <code>env</code> via <code>management.endpoint.&lt;id&gt;.enabled=false</code>.</li>
  <li><strong>Network-plane separation:</strong> Move Actuator to a dedicated internal port (<code>management.server.port=8081</code>) and enforce via Kubernetes NetworkPolicy / Ingress that only port 8080 receives external traffic, while 8081 is reachable solely by kubelet and Prometheus.</li>
  <li><strong>Restricted health details:</strong> Set <code>management.endpoint.health.show-details=never</code> (or <code>when-authorized</code>) so anonymous callers cannot inspect DB versions, disk paths, or internal topology.</li>
  <li><strong>Spring Security protection:</strong> If any operational endpoint must remain internally accessible, lock it behind a dedicated <code>SecurityFilterChain</code> requiring a specific role (<code>ROLE_OPS</code>).</li>
</ul>
<pre><code># application-prod.yml (Actuator Hardening)
management:
  server:
    port: 8081
  endpoints:
    enabled-by-default: false
    web:
      exposure:
        include: health,prometheus
  endpoint:
    health:
      enabled: true
      probes:
        enabled: true
      show-details: never
    prometheus:
      enabled: true</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Setting <code>management.endpoints.enabled-by-default=false</code> enforces a deny-by-default posture: upgrading Spring Boot or adding a new dependency can never silently expose a new management endpoint.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Assuming that blocking <code>/actuator/env</code> or relying on Spring Boot 3's default property masking protects secrets while <code>/actuator/heapdump</code> remains enabled.
</div>
""",
        },
        {
            "id": "sol-079",
            "q_id": "q-079",
            "num": "S79 (8.9):",
            "short_num": "S79",
            "title": "Mitigating OWASP API Top 10 in Spring Boot: BOLA/IDOR, Mass Assignment, and SQL Injection",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> All three findings map directly to top-tier <strong>OWASP API Security Top 10</strong> vulnerabilities (API1, API3, and API8/Injection). Each demands a structural Spring Boot pattern rather than a surface patch:</p>
<ul>
  <li><strong>1. BOLA / IDOR (API1 — Broken Object Level Authorization):</strong> Authenticating a user does not authorize them to access resource <code>1042</code>. Every query or mutation must bind the authenticated owner (extracted from <code>Authentication</code>/JWT, never from a request parameter) into the data access predicate (<code>findByIdAndOwnerId</code>) or an ABAC policy. Switching to UUIDs slows enumeration, but <strong>does not fix BOLA</strong> if a UUID leaks in logs or URLs.</li>
  <li><strong>2. Mass Assignment / BOPLA (API3):</strong> Enforce an architectural ban on using <code>@Entity</code> classes as <code>@RequestBody</code> inputs or direct API responses. Use dedicated <strong>Java <code>record</code> DTOs</strong> per use case containing only explicitly editable fields (e.g., <code>phone</code>, <code>address</code>) validated with Bean Validation (<code>@Valid</code>).</li>
  <li><strong>3. SQL/JPQL Injection in dynamic <code>ORDER BY</code>:</strong> Bind parameters (<code>:param</code>) only protect literal values, never column names or sort directions. Map <code>sortBy</code> against a static <strong>allowlist</strong> (<code>Map</code>/<code>Enum</code>) and reject any unlisted value with <code>400 Bad Request</code>.</li>
</ul>
<pre><code>public record UpdateProfileRequest(
    @NotBlank @Size(max = 80) String displayName,
    @Pattern(regexp = "^\\+?[0-9]{9,15}$") String phone
) {} // Impossible to inject 'role' or 'active'

@Service
public class PolicyQueryService {
  private static final Map&lt;String, String&gt; ALLOWED_SORTS = Map.of(
      "createdAt", "createdAt", "premium", "annualPremium");

  public PolicyDto getOwnedPolicy(Long id, String ownerSub) {
    return policyRepo.findByIdAndOwnerSub(id, ownerSub)
        .map(PolicyDto::from)
        .orElseThrow(ResourceNotFoundException::new);
  }

  public Page&lt;PolicyDto&gt; search(String ownerSub, String sortBy, int p) {
    String col = ALLOWED_SORTS.getOrDefault(sortBy, "createdAt");
    return policyRepo.findByOwnerSub(
        ownerSub, PageRequest.of(p, 20, Sort.by(col)));
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  On an unauthorized BOLA access attempt, returning <code>404 Not Found</code> instead of <code>403 Forbidden</code> prevents an attacker from confirming whether a policy ID exists for another customer (existence enumeration prevention).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing "replace numeric IDs with UUID v4" as the primary fix for BOLA/IDOR, or relying on <code>@JsonIgnore</code> on a shared JPA entity across endpoints that have conflicting serialization needs.
</div>
""",
        },
        {
            "id": "sol-080",
            "q_id": "q-080",
            "num": "S80 (8.10):",
            "short_num": "S80",
            "title": "SecurityContext Propagation in Async Code (Virtual Threads / @Async) and Multi-Tenant Isolation",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> By default, <code>SecurityContextHolder</code> uses <code>MODE_THREADLOCAL</code>: when an <code>@Async</code> method or <code>CompletableFuture</code> hops onto a worker thread, that thread has no <code>SecurityContext</code> and fails with <code>AccessDeniedException</code>. Meanwhile, the cross-tenant data leak is the classic <strong><code>ThreadLocal</code> contamination bug in reused thread pools</strong>: a worker thread processes Tenant A, throws an exception or misses a <code>finally { TenantContext.clear(); }</code> block, and the next pooled task for Tenant B inherits the stale <code>tenantId</code>.</p>
<p>A safe architecture combines explicit propagation with guaranteed cleanup and <strong>database-level defense in depth</strong>:</p>
<ul>
  <li><strong>Controlled propagation via <code>TaskDecorator</code>:</strong> Capture <code>SecurityContext</code>, <code>tenantId</code>, and tracing MDC (via Micrometer <code>ContextSnapshotFactory</code>) on the calling thread, install them on the worker thread, and <strong>always clear them in <code>finally</code></strong>.</li>
  <li><strong>Avoid <code>MODE_INHERITABLETHREADLOCAL</code> in pools:</strong> It only copies context when a thread is <em>first created</em>; in a <code>ThreadPoolTaskExecutor</code>, threads are reused indefinitely, causing severe cross-request identity leaks.</li>
  <li><strong>Isolation with Virtual Threads &amp; <code>ScopedValue</code>:</strong> In Java 21+ with Virtual Threads (one fresh thread per task, no pooling), thread-reuse contamination disappears and the model converges toward <code>ScopedValue</code> (immutable and lexically scoped to the task's lifetime).</li>
  <li><strong>Database defense in depth:</strong> Never rely solely on Java code for tenant isolation: enforce <strong>PostgreSQL Row-Level Security (RLS)</strong> by binding <code>SET LOCAL app.current_tenant</code> per transaction (or mandatory Hibernate <code>@Filter</code> predicates verified by integration tests).</li>
</ul>
<pre><code>@Configuration
@EnableAsync
public class AsyncContextConfig {

  @Bean
  TaskExecutor contextAwareExecutor() {
    var exec = new ThreadPoolTaskExecutor();
    exec.setCorePoolSize(8);
    exec.setMaxPoolSize(32);
    exec.setTaskDecorator(runnable -&gt; {
      var secCtx = SecurityContextHolder.getContext();
      var tenant = TenantContext.getCurrentTenant();
      return () -&gt; {
        try {
          SecurityContextHolder.setContext(secCtx);
          TenantContext.setCurrentTenant(tenant);
          runnable.run();
        } finally {
          SecurityContextHolder.clearContext();
          TenantContext.clear();
        }
      };
    });
    exec.initialize();
    return exec;
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  In high-criticality multi-tenant systems, prefer passing <code>TenantId</code> and <code>Principal</code> explicitly inside commands and Kafka messages (avoiding hidden ambient state) for async tasks, reserving implicit thread context for tracing and cross-cutting middleware.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Recommending <code>SecurityContextHolder.setStrategyName(MODE_INHERITABLETHREADLOCAL)</code> as the fix for <code>@Async</code>: with reused thread pools it causes silent session and privilege leaks across distinct users.
</div>
""",
        },
    ],
}


MODULES_RESILIENCE_SEC = [
    MODULE_RESILIENCE_CACHING,
    MODULE_ENTERPRISE_SECURITY,
]
