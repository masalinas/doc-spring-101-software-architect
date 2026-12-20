# =============================================================================
# scripts/en/modules_cloud_cases.py
# Modules 9 and 10: Observability, Operability, and Cloud-Native / Kubernetes (Q81-Q90)
# and Strategic Testing, Spring AI, Governance, and System Design Case Studies (Q91-Q101).
# =============================================================================

MODULE_OBSERVABILITY_CLOUD = {
    "id": "observability-cloud",
    "num": "9",
    "name": "Observability, Operability, and Cloud-Native / Kubernetes",
    "tag": "Q81–Q90 · Cloud-Native & OTel",
    "description": (
        "Master production operability with Spring Boot 3: unified observability "
        "via Micrometer and OpenTelemetry, structured logging, and Kubernetes health probes. "
        "Also covers Cloud-Native packaging, JVM tuning in containers, live production "
        "diagnostics, cold start acceleration, and SLO-driven reliability management."
    ),
    "questions": [
        {
            "id": "q-081",
            "sol_id": "sol-081",
            "num": "Q81 (9.1):",
            "short_num": "Q81",
            "title": "Observability in Spring Boot 3: Micrometer Observation API, OTLP, and RED/USE Metrics",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Your organization is migrating 25 microservices from Spring Boot 2.7 to Spring Boot 3.3 and wants "
                "to unify metrics (Prometheus) and traces (Tempo/Jaeger via OpenTelemetry) without duplicating "
                "manual instrumentation in business code. How do you design the observability layer with the "
                "Micrometer Observation API, and which RED and USE metrics do you prioritize on your dashboards?"
            ),
            "focus_points": [
                "Difference between instrumenting metrics/traces separately vs. using the Micrometer Observation API (<code>@Observed</code>, <code>ObservationRegistry</code>).",
                "Distinction between <code>LowCardinalityKeyValue</code> (for metrics and traces) and <code>HighCardinalityKeyValue</code> (for spans/traces only).",
                "Efficient dual export: Prometheus scraping (<code>/actuator/prometheus</code>) vs. OTLP push to an OpenTelemetry Collector.",
                "Practical application of RED metrics (services/APIs) and USE metrics (JVM resources, HikariCP pools, CPU/memory)."
            ],
            "interviewer_signal": (
                "Evaluates whether the candidate understands Spring Boot 3's paradigm shift ('instrument once, "
                "observe in multiple ways') and knows how to avoid coupling domain code to an APM vendor."
            ),
        },
        {
            "id": "q-082",
            "sol_id": "sol-082",
            "num": "Q82 (9.2):",
            "short_num": "Q82",
            "title": "Distributed Tracing with Micrometer Tracing and W3C Trace Context Across HTTP and Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A user request flows through an API Gateway, two Spring MVC microservices using "
                "<code>RestClient</code> with Virtual Threads, an Apache Kafka topic, and an asynchronous "
                "<code>@KafkaListener</code> consumer, yet traces arrive fragmented as independent <code>traceId</code>s. "
                "How do you guarantee end-to-end propagation with W3C Trace Context, and what sampling strategy "
                "would you apply at 15,000 req/s?"
            ),
            "focus_points": [
                "W3C Trace Context standard (<code>traceparent</code> / <code>tracestate</code>) vs. legacy B3 and the OTel bridge (<code>micrometer-tracing-bridge-otel</code>).",
                "Automatic propagation in managed HTTP clients (injected <code>RestClient.Builder</code>) and Kafka (<code>observationEnabled = true</code>).",
                "Context loss in <code>@Async</code>, <code>CompletableFuture</code>, and manual thread pools: using <code>ContextExecutorService</code> / Micrometer Context Propagation.",
                "Head-based sampling at the edge vs. Tail-based sampling in the OpenTelemetry Collector to capture 100% of errors and slow p99 requests."
            ],
            "interviewer_signal": (
                "Verifies real-world experience debugging broken traces in hybrid synchronous/asynchronous architectures "
                "and command of the cost impact of sampling in high-volume environments."
            ),
        },
        {
            "id": "q-083",
            "sol_id": "sol-083",
            "num": "Q83 (9.3):",
            "short_num": "Q83",
            "title": "Structured JSON Logging, Correlation ID / MDC, and the Danger of High Cardinality in Metrics",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "After deploying a new custom metric tagged with <code>userId</code> and <code>orderId</code>, the "
                "cluster's Prometheus server got OOMKilled within 20 minutes; meanwhile, multiline plain-text logs "
                "are breaking searches in OpenSearch/ELK. How do you redesign the structured logging strategy "
                "and establish guardrails against cardinality explosion?"
            ),
            "focus_points": [
                "Native ECS/Logstash JSON structured logging (Spring Boot 3.4 <code>logging.structured.format.console=ecs</code> or <code>logstash-logback-encoder</code>).",
                "Automatic injection of <code>traceId</code>, <code>spanId</code>, and <code>correlationId</code> via MDC, plus PII sanitization before emitting logs.",
                "The math of cardinality explosion in time-series databases (Cartesian product of labels in a TSDB).",
                "Preventive controls: <code>MeterFilter.maximumAllowableTags</code>, bounded labels, and moving unique IDs to logs/spans."
            ],
            "interviewer_signal": (
                "Assesses understanding of TSDB internals (Prometheus) and the ability to define platform "
                "standards that prevent a developer from taking down the monitoring stack."
            ),
        },
        {
            "id": "q-084",
            "sol_id": "sol-084",
            "num": "Q84 (9.4):",
            "short_num": "Q84",
            "title": "Kubernetes Health Probes with Actuator: Liveness vs. Readiness vs. Startup Probe",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "During a 20-second hiccup in PostgreSQL, every pod across your 12 Spring Boot microservices "
                "begins restarting simultaneously in a loop (<code>CrashLoopBackOff</code>), turning a brief "
                "blip into a 15-minute outage caused by a reconnection storm. What was the design flaw in the "
                "Kubernetes probes, and how do you fix it with Spring Boot Actuator?"
            ),
            "focus_points": [
                "Why including the database or external services in the Liveness Probe triggers cascading restarts (thundering herd).",
                "Explicit separation via <code>management.endpoint.health.probes.enabled=true</code> (<code>/health/liveness</code> vs. <code>/health/readiness</code>).",
                "Role of <code>startupProbe</code> for slow-starting Spring apps without inflating <code>livenessProbe</code> failure detection times.",
                "Graceful shutdown (<code>server.shutdown=graceful</code>) coordinated with a <code>preStop</code> hook and <code>terminationGracePeriodSeconds</code> for zero 502 errors."
            ],
            "interviewer_signal": (
                "Clearly distinguishes someone who merely wires up <code>/actuator/health</code> from an architect who "
                "understands kubelet's state machine, Endpoints/Service routing, and behavior under partial failures."
            ),
        },
        {
            "id": "q-085",
            "sol_id": "sol-085",
            "num": "Q85 (9.5):",
            "short_num": "Q85",
            "title": "Cloud-Native Packaging: Buildpacks vs. Multi-Stage Dockerfile, Layered JARs, and AppCDS",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Your CI/CD pipeline rebuilds and pushes 650 MB Docker images for every single-line commit "
                "in a Spring Boot microservice, and the security scanner reports 40 CVEs in base OS packages. "
                "When do you choose Cloud Native Buildpacks (Paketo) over a multi-stage Dockerfile with "
                "Layered JARs, and how do you add AppCDS (Class Data Sharing) to speed up startup?"
            ),
            "focus_points": [
                "Anatomy of a Layered JAR / <code>jarmode=tools</code> in Spring Boot 3.3+ and optimal layer ordering to maximize OCI cache hits.",
                "Advantages and trade-offs of Cloud Native Buildpacks (<code>mvn spring-boot:build-image</code>): SBOM, OS patching without rebuilding, and reproducibility.",
                "Minimalist images (<code>distroless</code> / custom <code>jlink</code> JRE / <code>alpine</code> vs. <code>debian-slim</code> with <code>glibc</code>) and non-root execution.",
                "Using AppCDS (<code>-XX:ArchiveClassesAtExit</code> / <code>-XX:SharedArchiveFile</code>) at build time to cut JVM startup time by 30–50%."
            ],
            "interviewer_signal": (
                "Looks for practical knowledge of OCI containers, supply-chain security (SBOM, "
                "non-root, minimal attack surface), and tangible optimization of deployment and autoscaling speed."
            ),
        },
        {
            "id": "q-086",
            "sol_id": "sol-086",
            "num": "Q86 (9.6):",
            "short_num": "Q86",
            "title": "JVM Tuning in Kubernetes: MaxRAMPercentage, Native Memory, OOMKilled, and G1GC vs. ZGC",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A Spring Boot service with <code>limits.memory: 1Gi</code> and <code>-XX:MaxRAMPercentage=85</code> suffers "
                "<code>OOMKilled (Exit Code 137)</code> restarts under traffic spikes even though the heap in Grafana never "
                "exceeds 60%. What is consuming the rest of the cgroup's memory, how do you size JVM memory and CPU "
                "in Kubernetes, and when would you switch from G1GC to Generational ZGC in Java 21+?"
            ),
            "focus_points": [
                "Total JVM memory formula: Heap + Metaspace + Code Cache + Thread Stacks (~1 MB/thread) + Direct ByteBuffers + GC overhead.",
                "Why setting <code>MaxRAMPercentage=85</code> in small containers (512Mi–1Gi) leads to Linux kernel <code>OOMKilled</code> before a JVM <code>OutOfMemoryError</code>.",
                "Why aggressive <code>limits.cpu</code> settings cause severe CFS throttling during GC pauses and erratic p99 latencies (requests vs. limits).",
                "GC selection criteria in Java 21+: SerialGC (very small containers), G1GC (default balance), and Generational ZGC (<code>-XX:+UseZGC -XX:+ZGenerational</code>) for ultra-low latency."
            ],
            "interviewer_signal": (
                "Evaluates deep mastery of the JVM runtime on cgroups v2; this is one of the most effective "
                "filter questions for Software Architect roles on Java-on-Kubernetes platforms."
            ),
        },
        {
            "id": "q-087",
            "sol_id": "sol-087",
            "num": "Q87 (9.7):",
            "short_num": "Q87",
            "title": "Production Diagnostics: Memory Leaks, High CPU, and Thread Contention with JFR and async-profiler",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "A critical production microservice exhibits slow Old Gen memory growth over 48 hours followed "
                "by 100% CPU spikes and 8-second p99 latencies, with no obvious errors in the logs. You are "
                "forbidden from restarting without capturing evidence and cannot degrade live traffic with "
                "intrusive profilers. What is your step-by-step live diagnostics protocol?"
            ),
            "focus_points": [
                "Using continuous, low-overhead Java Flight Recorder (JFR) (&lt;1–2%) triggered via <code>jcmd</code> without restarting.",
                "CPU, Allocation, and Wall-Clock/Lock Flame Graphs using <code>async-profiler</code> (free of safepoint bias).",
                "Safe strategy for capturing Heap Dumps without freezing traffic: removing the pod from the Service (failing readiness / removing label) before running <code>jcmd GC.heap_dump</code>.",
                "Identifying common Spring Boot culprits: <code>ThreadLocal</code> without <code>remove()</code>, unbounded caches, Virtual Thread pinning, and contention on <code>synchronized</code> blocks/pools."
            ],
            "interviewer_signal": (
                "Measures operational maturity during SEV-1 incidents: the ability to diagnose with scientific "
                "rigor without inflicting further damage on a live production service."
            ),
        },
        {
            "id": "q-088",
            "sol_id": "sol-088",
            "num": "Q88 (9.8):",
            "short_num": "Q88",
            "title": "The 12-Factor App Methodology Applied to Spring Boot in Enterprise Environments",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A team inherits a Spring Boot application that builds a different artifact per environment "
                "(<code>mvn package -Pprod</code>), stores uploaded files in the container's <code>/tmp/uploads</code>, uses "
                "in-memory HTTP sessions, and runs Flyway migrations directly from 6 replicas in parallel on "
                "startup. Which 12-Factor principles are being violated, and how do you refactor it for Cloud-Native?"
            ),
            "focus_points": [
                "Strict Build–Release–Run separation: a single immutable artifact (OCI image) promoted across dev, staging, and prod.",
                "Configuration externalization (env vars, ConfigMaps, Secrets/Vault, <code>spring.config.import</code>) without compiled profiles.",
                "Stateless processes and swappable backing services (S3/GCS Object Storage instead of local disk; Redis for shared state).",
                "Admin processes (Factor XII): schema migrations via Kubernetes Jobs / InitContainers or an expand-and-contract strategy."
            ],
            "interviewer_signal": (
                "Verifies that the candidate doesn't just recite the 12 factors, but knows how to apply them "
                "to everyday continuous deployment challenges with Spring Boot and Kubernetes."
            ),
        },
        {
            "id": "q-089",
            "sol_id": "sol-089",
            "num": "Q89 (9.9):",
            "short_num": "Q89",
            "title": "Cold Start Acceleration for Scale-to-Zero: GraalVM Native vs. Project CRaC vs. AppCDS",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "You are designing a suite of event-driven services on Knative / Cloud Run requiring "
                "scale-to-zero and sub-300 ms cold starts, yet some services rely on dynamic reflection "
                "(MapStruct, polymorphic Jackson, JDBC drivers, legacy libraries) and need high sustained "
                "throughput once warm. How do you decide between Spring AOT/GraalVM Native Image, Project "
                "CRaC, and AppCDS / Project Leyden?"
            ),
            "focus_points": [
                "Comparison of startup time, RAM footprint, CI build time, and peak throughput (C2 JIT vs. AOT).",
                "Real-world limitations of GraalVM Native Image: closed-world assumption, <code>RuntimeHints</code>, loss of adaptive JIT optimizations and traditional JVM profilers.",
                "How Project CRaC (Checkpoint/Restore via CRIU) works with Spring Boot 3.2+: pre-warming and managing open resources (<code>Lifecycle</code>).",
                "AppCDS and Spring AOT on the standard JVM as a pragmatic, low-risk alternative to Native."
            ],
            "interviewer_signal": (
                "Evaluates data-driven architectural judgment and trade-off awareness: rejects the dogmatic "
                "'use GraalVM for everything' answer and matches the technology to the workload profile."
            ),
        },
        {
            "id": "q-090",
            "sol_id": "sol-090",
            "num": "Q90 (9.10):",
            "short_num": "Q90",
            "title": "SLIs, SLOs, Error Budgets, and Burn Rate Alerting in Spring Boot Microservices",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Your on-call team receives 80 alerts per week for 'CPU &gt; 80%' and 'Memory &gt; 85%' that are "
                "mostly false positives, while a p99 latency degradation in checkout went unnoticed for 45 minutes. "
                "How do you redesign your reliability strategy using SLIs, SLOs, Error Budgets, and "
                "multi-window Burn Rate alerts?"
            ),
            "focus_points": [
                "Defining user-centric SLIs (availability of valid requests and business p95/p99 latency) instead of infrastructure metrics.",
                "Calculating the Error Budget (e.g., 99.9% SLO over 30 days = 43.2 minutes of error allowance) and governance policies when it is exhausted.",
                "Multi-window, multi-burn-rate alerting (SRE Workbook): fast burn (14.4x over 1h/5m for immediate paging) vs. slow burn (ticket).",
                "Instrumenting native histograms / SLO buckets in Spring Boot (<code>management.metrics.distribution.slo</code>) for accurate Prometheus calculations."
            ],
            "interviewer_signal": (
                "Distinguishes a Staff/Principal Architect capable of aligning platform engineering with "
                "business risk, eliminating alert fatigue, and governing delivery velocity."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-081",
            "q_id": "q-081",
            "num": "S81 (9.1):",
            "short_num": "S81",
            "title": "Observability in Spring Boot 3: Micrometer Observation API, OTLP, and RED/USE Metrics",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In Spring Boot 3, the central abstraction is the <strong>Micrometer Observation API</strong> (<code>ObservationRegistry</code> and <code>@Observed</code>). Instead of cluttering business logic by separately calling <code>MeterRegistry</code> (metrics), <code>Tracer</code> (spans), and loggers, you declare a single <em>Observation</em> and different <code>ObservationHandler</code> implementations automatically produce a Prometheus Timer/Counter, an OTel Span, and correlated log events.</p>
<table>
  <thead>
    <tr><th>Framework</th><th>Focus</th><th>Key Signals in Spring Boot 3</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>RED</strong></td><td>Service experience (APIs/consumers)</td><td><strong>R</strong>ate (<code>http.server.requests</code>), <strong>E</strong>rrors (5xx / business failures), <strong>D</strong>uration (p95/p99 histograms).</td></tr>
    <tr><td><strong>USE</strong></td><td>Resource saturation (infra/JVM)</td><td><strong>U</strong>tilization (CPU, active HikariCP), <strong>S</strong>aturation (<code>hikaricp.connections.pending</code>, Tomcat queues), <strong>E</strong>rrors (timeouts, OOM).</td></tr>
  </tbody>
</table>
<p>To decouple microservices from the observability backend, send OTLP traces and metrics to an <strong>OpenTelemetry Collector</strong> (DaemonSet or Gateway), or combine Prometheus scraping (<code>/actuator/prometheus</code>) with OTLP push for traces, while strictly separating low-cardinality and high-cardinality tags:</p>
<pre><code>@Service
public class PaymentObservationService {

  private final ObservationRegistry registry;

  public PaymentObservationService(ObservationRegistry registry) {
    this.registry = registry;
  }

  public Receipt authorize(String provider, String orderId) {
    return Observation.createNotStarted("payment.authorize", registry)
        .lowCardinalityKeyValue("provider", provider)  // Metrics and spans
        .highCardinalityKeyValue("order.id", orderId)  // Spans/traces only
        .observe(() -&gt; executeGatewayCall(provider, orderId));
  }
}</code></pre>
<ul>
  <li><strong>Declarative support:</strong> by adding <code>spring-boot-starter-aop</code> and registering an <code>ObservedAspect</code> bean, you can simply annotate use-case methods with <code>@Observed(name = "checkout.confirm", lowCardinalityKeyValues = {"channel", "web"})</code>.</li>
  <li><strong>Management traffic isolation:</strong> expose Actuator on a dedicated internal port (<code>management.server.port=8081</code>) that is not routed by the public Ingress.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Direct OTLP push to an OpenTelemetry Collector simplifies multi-signal architecture (metrics + traces + logs over one protocol), whereas Prometheus's pull model still provides superior dead-instance detection (<code>up == 0</code>) and lower coupling under traffic spikes. Large enterprises often pair Prometheus scraping for critical alerts with an OTel Collector for traces and enrichment.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Saying you will run the OpenTelemetry Java Agent alongside Micrometer Tracing without coordinating them causes double instrumentation and duplicate spans; likewise, exposing a <code>highCardinalityKeyValue</code> as a Prometheus metric tag is a serious design flaw.
</div>
""",
        },
        {
            "id": "sol-082",
            "q_id": "q-082",
            "num": "S82 (9.2):",
            "short_num": "S82",
            "title": "Distributed Tracing with Micrometer Tracing and W3C Trace Context Across HTTP and Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Traces fragment for three recurring reasons: (1) instantiating HTTP clients via <code>RestClient.create()</code> instead of injecting the auto-configured <code>RestClient.Builder</code>; (2) failing to explicitly enable observation on <code>KafkaTemplate</code> and <code>ConcurrentKafkaListenerContainerFactory</code>; and (3) losing the trace context <code>ThreadLocal</code> when crossing into asynchronous threads (<code>@Async</code>, <code>CompletableFuture</code>, or manual executors).</p>
<ul>
  <li><strong>W3C standard propagation:</strong> with <code>micrometer-tracing-bridge-otel</code>, Spring Boot 3 propagates the <code>traceparent</code> header (version-traceId-spanId-flags) by default across both HTTP headers and Kafka record headers.</li>
  <li><strong>Async Context Propagation:</strong> wrap your executors with <code>ContextExecutorService.wrap(...)</code> or configure a <code>TaskDecorator</code> backed by <code>ContextSnapshotFactory</code> so the active <code>Observation</code> crosses thread boundaries (including Virtual Threads).</li>
  <li><strong>Sampling strategy at 15,000 req/s:</strong> 100% sampling would explode network and storage costs. The recommended architecture is <strong>Tail-based Sampling</strong> in an OpenTelemetry Collector tier (routing by <code>traceId</code> via the LoadBalancing Exporter): retain 100% of traces with errors or latency &gt; p99, and only 1–5% of healthy traffic.</li>
</ul>
<pre><code>@Configuration
public class TracingPropagationConfig {

  @Bean
  RestClient billingClient(RestClient.Builder builder) {
    // Using the injected Builder guarantees W3C traceparent header injection
    return builder.baseUrl("http://billing-svc").build();
  }

  @Bean
  KafkaTemplate&lt;String, String&gt; kafkaTemplate(
      ProducerFactory&lt;String, String&gt; pf) {
    var template = new KafkaTemplate&lt;&gt;(pf);
    template.setObservationEnabled(true); // Propagates traceparent in Kafka
    return template;
  }

  @Bean
  ContainerCustomizer&lt;String, String,
      ConcurrentMessageListenerContainer&lt;String, String&gt;&gt; kafkaObsCustomizer(
      ConcurrentKafkaListenerContainerFactory&lt;String, String&gt; f) {
    f.getContainerProperties().setObservationEnabled(true);
    return container -&gt; {};
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  <strong>Head-based sampling</strong> (deciding at the API Gateway via <code>management.tracing.sampling.probability=0.05</code>) is cheap and stateless, but it can discard the exact failing request you need to debug. <strong>Tail-based sampling</strong> guarantees 100% anomaly capture, at the cost of holding trace state in memory inside OTel Collectors and requiring <code>traceId</code> affinity across collector replicas.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Claiming that 'Spring Cloud Sleuth handles this automatically' reveals outdated knowledge: Sleuth was discontinued in Spring Boot 3 and replaced by Micrometer Tracing. Forgetting to enable <code>observationEnabled</code> in Kafka or calling <code>new RestTemplate()</code> without instrumentation is another major red flag.
</div>
""",
        },
        {
            "id": "sol-083",
            "q_id": "q-083",
            "num": "S83 (9.3):",
            "short_num": "S83",
            "title": "Structured JSON Logging, Correlation ID / MDC, and the Danger of High Cardinality in Metrics",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Every unique combination of metric name and label values creates an independent <strong>time series</strong> in Prometheus's memory. Adding <code>userId</code> (500k values) and <code>orderId</code> (2M values) creates a Cartesian product of millions of series that exhausts the TSDB's RAM within minutes. Unique identifiers belong exclusively in <strong>structured logs</strong> and <strong>trace attributes</strong>, never in metric labels.</p>
<ul>
  <li><strong>Structured JSON logging:</strong> emit a single JSON line per event to <code>stdout</code> (ECS or Logstash schema). Starting in Spring Boot 3.4, simply set <code>logging.structured.format.console=ecs</code> (or use <code>logstash-logback-encoder</code> in 3.1–3.3), eliminating multiline stack traces being split by Fluent Bit.</li>
  <li><strong>Automatic correlation via MDC:</strong> Micrometer Tracing automatically populates <code>traceId</code> and <code>spanId</code> in MDC; add a lightweight HTTP filter to propagate a business <code>X-Correlation-Id</code>, always clearing it in a <code>finally</code> block to prevent leaks across requests on reused threads.</li>
  <li><strong>Platform guardrails against high cardinality:</strong> register a global <code>MeterFilter</code> that caps the maximum number of allowed tag values and normalizes URI paths (<code>/orders/{id}</code>, never <code>/orders/98412</code>).</li>
</ul>
<pre><code>@Configuration
public class MetricsGuardrailConfig {

  @Bean
  MeterFilter cardinalityProtectionFilter() {
    return MeterFilter.maximumAllowableTags(
        "payment.authorize", "provider", 50,
        MeterFilter.deny() // Blocks unexpected tags before saturating the TSDB
    );
  }

  @Bean
  MeterFilter denyDangerousTags() {
    return MeterFilter.ignoreTags("userId", "orderId", "sessionId", "email");
  }
}</code></pre>
<p>In <code>application.yml</code> (Spring Boot 3.4+):</p>
<pre><code>logging:
  structured:
    format:
      console: ecs
    ecs:
      service:
        name: ${spring.application.name}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Using <code>MeterFilter.maximumAllowableTags</code> with <code>MeterFilter.deny()</code> protects Prometheus cluster stability at the expense of partial visibility into the mis-instrumented metric. Pair it with an internal counter or a log-once warning when the cap is hit so the bug is caught in staging.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing to 'add more RAM to Prometheus' or 'increase the scrape interval' to solve a cardinality explosion only delays the OOMKill by a few hours. Another red flag is shipping logs directly from the application to Elasticsearch/OpenSearch over HTTP (blocking threads) instead of writing to <code>stdout</code>.
</div>
""",
        },
        {
            "id": "sol-084",
            "q_id": "q-084",
            "num": "S84 (9.4):",
            "short_num": "S84",
            "title": "Kubernetes Health Probes with Actuator: Liveness vs. Readiness vs. Startup Probe",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The outage occurred because the <code>livenessProbe</code> pointed to <code>/actuator/health</code> (which aggregates <code>DataSourceHealthIndicator</code>). When PostgreSQL blipped, kubelet assumed every pod was 'dead' and killed them all at once. Restarting a pod <strong>does not fix an external database outage</strong>; it merely destroys warm caches, spikes CPU usage, and triggers a reconnection storm when the DB recovers.</p>
<table>
  <thead>
    <tr><th>K8s Probe</th><th>Actuator Endpoint</th><th>Question Answered</th><th>Include DB/Externals?</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Startup</strong></td><td><code>/actuator/health/liveness</code></td><td>Has Spring finished starting without killing the pod prematurely?</td><td><strong>No</strong> (protects slow startups).</td></tr>
    <tr><td><strong>Liveness</strong></td><td><code>/actuator/health/liveness</code></td><td>Is the JVM alive or in a deadlock / unrecoverable state?</td><td><strong>NEVER</strong> (internal <code>livenessState</code> only).</td></tr>
    <tr><td><strong>Readiness</strong></td><td><code>/actuator/health/readiness</code></td><td>Can this pod serve HTTP traffic right now?</td><td><strong>Only</strong> for critical local dependencies and with caution (avoid emptying 100% of endpoints).</td></tr>
  </tbody>
</table>
<pre><code># application.yml (Spring Boot 3.x)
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
      group:
        liveness:
          include: livenessState
        readiness:
          include: readinessState # Avoids total outage when externals have fallbacks</code></pre>
<p>In the Kubernetes Deployment, combine <code>startupProbe</code> with a <code>preStop: sleep 5</code> hook to give <code>kube-proxy</code> / Ingress time to remove the pod IP before Spring closes the HTTP listener (<code>terminationGracePeriodSeconds: 35</code>).</p>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Even in <strong>Readiness</strong>, including an external dependency like the database is nuanced: if the DB goes down for all pods, removing every pod from the Service causes generic Ingress 503s instead of letting your app serve degraded cached responses or structured 503s with <code>Retry-After</code>. Use external checks in Readiness only for pod-local dependencies or pod-specific failures (e.g., corrupted local pool or failed initial warm-up).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Saying that 'Liveness should check the database and Redis connection to restart the pod if the network drops' is a classic Cloud-Native Architect interview red flag because it guarantees cascading outages.
</div>
""",
        },
        {
            "id": "sol-085",
            "q_id": "q-085",
            "num": "S85 (9.5):",
            "short_num": "S85",
            "title": "Cloud-Native Packaging: Buildpacks vs. Multi-Stage Dockerfile, Layered JARs, and AppCDS",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Copying a single <em>fat JAR</em> into one Docker layer invalidates hundreds of megabytes on every code change. Spring Boot 3.3+ introduces the native extractor <code>-Djarmode=tools extract</code>, which splits stable dependencies, snapshot dependencies, and application code into separate OCI layers while also allowing you to build an <strong>AppCDS (Class Data Sharing)</strong> archive at build time to cut startup latency by 30–50%.</p>
<table>
  <thead>
    <tr><th>Criterion</th><th>Cloud Native Buildpacks (Paketo)</th><th>Multi-Stage Dockerfile + Layered JAR</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Governance / Security</strong></td><td>Generates SBOM, non-root user, automatic JVM memory calculator, and OS <em>rebase</em> without rebuilding the app.</td><td>Full control over base image (<code>distroless</code> / <code>jlink</code>), but requires maintaining Dockerfiles and OS patches.</td></tr>
    <tr><td><strong>When to choose</strong></td><td>Platforms with dozens of standardized microservices and no exotic OS requirements.</td><td>Need for specific native binaries, custom <code>jlink</code> runtimes, or pipelines with strict Docker caching.</td></tr>
  </tbody>
</table>
<pre><code># Multi-stage Dockerfile with Spring Boot 3.3+ extract and AppCDS
FROM eclipse-temurin:21-jre-jammy AS builder
WORKDIR /app
COPY target/orders-service.jar app.jar
RUN java -Djarmode=tools -jar app.jar extract --layers --destination extracted
RUN java -XX:ArchiveClassesAtExit=extracted/application/app.jsa \
    -Dspring.context.exit=onRefresh \
    -jar extracted/application/app.jar

FROM gcr.io/distroless/java21-debian12:nonroot
WORKDIR /app
COPY --from=builder /app/extracted/dependencies/ ./
COPY --from=builder /app/extracted/spring-boot-loader/ ./
COPY --from=builder /app/extracted/snapshot-dependencies/ ./
COPY --from=builder /app/extracted/application/ ./
ENTRYPOINT ["java", "-XX:SharedArchiveFile=app.jsa", "-jar", "app.jar"]</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  <code>distroless</code> drastically reduces CVEs and image size, but it ships without a shell (<code>sh</code>) or diagnostic tools (<code>jcmd</code>). To debug in Kubernetes, pair it with <strong>Ephemeral Containers</strong> (<code>kubectl debug --target=app</code>) attaching a JDK/async-profiler debug image only when an incident occurs.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Using a full JDK image as the final runtime, running the process as <code>root</code>, or putting <code>COPY target/*.jar</code> into a single unextracted layer. Another common mistake is training AppCDS with a different JVM version than the runtime image (the <code>.jsa</code> archive requires the exact same JVM binary).
</div>
""",
        },
        {
            "id": "sol-086",
            "q_id": "q-086",
            "num": "S86 (9.6):",
            "short_num": "S86",
            "title": "JVM Tuning in Kubernetes: MaxRAMPercentage, Native Memory, OOMKilled, and G1GC vs. ZGC",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The pod gets <code>OOMKilled (Exit 137)</code> because the JVM process's RSS exceeded the Linux cgroup's <code>1Gi</code> limit. <code>-XX:MaxRAMPercentage=85</code> reserves ~870 MB for the <strong>Heap</strong> alone, leaving barely ~154 MB for all native (<em>off-heap</em>) memory: Metaspace (~120–180 MB in Spring Boot), Code Cache (~64–128 MB), Thread Stacks (~1 MB per platform thread), Direct ByteBuffers (Netty/NIO), and internal GC structures.</p>
<ul>
  <li><strong>Healthy sizing:</strong> in 1–2 GiB containers, cap the heap at <strong>50–65%</strong> (or explicitly compute <code>Heap = Limit - NativeHeadroom</code>), bound <code>-XX:MaxMetaspaceSize</code> and <code>-XX:MaxDirectMemorySize</code>, and enable Native Memory Tracking (<code>-XX:NativeMemoryTracking=summary</code>) during load testing to measure the real footprint.</li>
  <li><strong>CPU Requests vs. Limits:</strong> setting low <code>limits.cpu</code> (e.g., 500m) causes <em>CFS Quota Throttling</em> during parallel GC cycles or Spring startup, spiking p99 latency. In dedicated clusters, it is often recommended to set realistic <code>requests.cpu</code> and avoid artificially restrictive <code>limits.cpu</code> (or allocate at least 2 cores so the JVM enables G1GC instead of SerialGC).</li>
</ul>
<table>
  <thead>
    <tr><th>Collector (Java 21+)</th><th>Primary Goal</th><th>When to Choose in Spring Boot</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>SerialGC</strong></td><td>Minimal native footprint</td><td>Small containers (&lt;1.5 GiB, 1 vCPU) with moderate traffic.</td></tr>
    <tr><td><strong>G1GC (default)</strong></td><td>Balanced throughput / pauses</td><td>Most microservices (2–16 GiB, typical pauses 20–100 ms).</td></tr>
    <tr><td><strong>Generational ZGC</strong></td><td>Sub-millisecond pauses (&lt;1 ms)</td><td>Latency-sensitive services (trading, gateways, heaps &ge; 4 GiB), accepting ~10–15% extra CPU/headroom.</td></tr>
  </tbody>
</table>
<pre><code># Recommended flags for a 2Gi container on Java 21 + Generational ZGC
JAVA_TOOL_OPTIONS="
  -XX:+UseContainerSupport
  -XX:InitialRAMPercentage=60.0
  -XX:MaxRAMPercentage=60.0
  -XX:MaxDirectMemorySize=128m
  -XX:+UseZGC -XX:+ZGenerational
  -XX:+ExitOnOutOfMemoryError
  -XX:+HeapDumpOnOutOfMemoryError
  -XX:HeapDumpPath=/tmp/dumps"</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Adding <code>-XX:+ExitOnOutOfMemoryError</code> prevents 'zombie' pods that keep partially responding after an internal OOM, but it requires <code>HeapDumpPath</code> to point to a sufficiently sized ephemeral volume (<code>emptyDir</code>) or dedicated storage if you need to inspect the dump after the crash.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Answering that you should 'just set <code>-Xmx1024m</code> equal to the container limit', or confusing <code>java.lang.OutOfMemoryError</code> (JVM exception) with <code>OOMKilled / Exit Code 137</code> (termination by the Linux kernel cgroup OOM killer).
</div>
""",
        },
        {
            "id": "sol-087",
            "q_id": "q-087",
            "num": "S87 (9.7):",
            "short_num": "S87",
            "title": "Production Diagnostics: Memory Leaks, High CPU, and Thread Contention with JFR and async-profiler",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Faced with a slow Old Gen leak accompanied by 100% CPU (the classic symptom of <em>GC thrashing</em> trying and failing to reclaim memory), a Staff Engineer's protocol prioritizes <strong>preserving live traffic</strong> and <strong>capturing low-impact telemetry</strong> before any disruptive action:</p>
<ol>
  <li><strong>Zero-impact evidence (JFR + async-profiler):</strong> start a 60–120 s <strong>Java Flight Recorder</strong> recording (&lt;1–2% overhead) to capture allocation rates, GC pauses, monitor contention, and <em>OldObjectSample</em> (leak detection without a full heap dump). Complement it with <code>async-profiler</code> in <code>cpu</code>, <code>alloc</code>, and <code>lock</code> modes to produce Flame Graphs free of safepoint bias.</li>
  <li><strong>Safe isolation (Quarantine Pod):</strong> before taking a Heap Dump (which triggers a multi-second <em>Stop-The-World</em> pause), remove the pod from the load balancer by stripping its <code>Service</code> label (<code>kubectl label pod ... app-</code>). The Deployment will spin up a healthy replacement while the sick pod stays alive and isolated for autopsy.</li>
  <li><strong>Capture and offline analysis:</strong> take 3 Thread Dumps 5 seconds apart (to spot blocked threads or Virtual Thread pinning via <code>-Djdk.tracePinnedThreads=full</code>), capture the Heap Dump with <code>jcmd</code>, and analyze it in Eclipse MAT (<em>Dominator Tree</em> and <em>Path to GC Roots</em>).</li>
</ol>
<pre><code># 1. Record JFR live (without restarting the JVM)
jcmd 1 JFR.start name=prod-diag settings=profile duration=120s \
     filename=/tmp/diag.jfr

# 2. CPU/Wall and Lock Contention Flame Graphs with async-profiler
asprof -d 45 -e wall -f /tmp/wall-flame.html 1
asprof -d 45 -e lock -f /tmp/lock-flame.html 1

# 3. Only after isolating the pod from the Service: Thread Dump and Heap Dump
jcmd 1 Thread.print &gt; /tmp/threads-1.txt
jcmd 1 GC.heap_dump /tmp/heap-live.hprof</code></pre>
<p><strong>Frequent Spring Boot culprits:</strong> local caches with no eviction/size bound (hand-rolled <code>ConcurrentHashMap</code>), <code>ThreadLocal</code> variables missing <code>remove()</code> in servlet filters, unpaginated JPA entity loading into the persistence context, or threads blocked waiting on HikariCP connections.</p>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Enabling <strong>JFR Continuous Profiling</strong> in production (e.g., Pyroscope / Datadog Continuous Profiler) costs ~1–2% steady CPU, but it eliminates the 'arriving too late' problem when a pod has already been OOMKilled before an engineer can attach to it.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Running <code>jmap -dump:live</code> directly on a pod that is still serving live production traffic: it will freeze all requests for seconds, trigger cascading timeouts, and likely cause the liveness probe to kill the pod mid-dump.
</div>
""",
        },
        {
            "id": "sol-088",
            "q_id": "q-088",
            "num": "S88 (9.8):",
            "short_num": "S88",
            "title": "The 12-Factor App Methodology Applied to Spring Boot in Enterprise Environments",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The described service violates at least five critical factors that prevent horizontal scaling and reproducible deployments. Refactoring it into a Cloud-Native Spring Boot application follows this concrete mapping:</p>
<table>
  <thead>
    <tr><th>Detected Violation</th><th>12-Factor Principle</th><th>Remediation in Spring Boot 3 + K8s</th></tr>
  </thead>
  <tbody>
    <tr><td>Building per environment (<code>-Pprod</code>)</td><td>III. Config &amp; V. Build-Release-Run</td><td>Build <strong>a single immutable OCI image</strong>; inject config via env vars / ConfigMaps / Secrets using <code>spring.config.import</code>.</td></tr>
    <tr><td>Files in <code>/tmp/uploads</code></td><td>IV. Backing Services &amp; VI. Processes</td><td>100% stateless processes; store files in S3/GCS (via presigned URLs) and externalize sessions to Redis (Spring Session) or use stateless JWTs.</td></tr>
    <tr><td>Flyway on 6 replicas at startup</td><td>XII. Admin Processes</td><td>Set <code>spring.flyway.enabled=false</code> in the app pod and run migrations as a <strong>Kubernetes Job / Helm pre-upgrade hook</strong> with <em>expand-and-contract</em>.</td></tr>
    <tr><td>Rotated log files on local disk</td><td>XI. Logs</td><td>Write structured JSON logs to <code>stdout/stderr</code>; let infrastructure (Fluent Bit / OTel) collect and route them.</td></tr>
  </tbody>
</table>
<pre><code># Environment-agnostic application.yml (no embedded secrets or profiles)
spring:
  application:
    name: catalog-service
  config:
    import:
      - optional:configtree:/etc/config/      # ConfigMaps mounted in K8s
      - optional:configtree:/etc/secrets/     # Mounted Secrets (CSI Driver)
  datasource:
    url: ${DB_URL}
    username: ${DB_USER}
    password: ${DB_PASSWORD}
  flyway:
    enabled: ${RUN_MIGRATIONS:false}          # true only in the migration Job</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Running Flyway inside the app on startup is convenient for small teams (it uses DB table locks to serialize replicas), but it violates the principle of least privilege (the app needs DDL permissions in production) and slows horizontal scaling. Separating it into a Job with dedicated DDL credentials improves both security and startup speed.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing to 'enable Sticky Sessions on the Load Balancer' to deal with in-memory sessions or 'mount a shared NFS PVC across pods' for <code>/tmp/uploads</code>: both options introduce coupling and single points of failure instead of making the service truly stateless.
</div>
""",
        },
        {
            "id": "sol-089",
            "q_id": "q-089",
            "num": "S89 (9.9):",
            "short_num": "S89",
            "title": "Cold Start Acceleration for Scale-to-Zero: GraalVM Native vs. Project CRaC vs. AppCDS",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> There is no silver bullet for Java <em>Cold Start</em>; the architectural choice depends on balancing startup latency, library compatibility, and sustained throughput under load (where HotSpot's C2 JIT compiler still outperforms AOT compilation).</p>
<table>
  <thead>
    <tr><th>Strategy</th><th>Typical Startup</th><th>Peak Throughput</th><th>Compatibility / Effort</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>JVM + AppCDS + Spring AOT</strong></td><td>~0.8 – 1.8 s</td><td>100% (full JIT)</td><td>Very high; low-risk change in Dockerfile/CI.</td></tr>
    <tr><td><strong>Project CRaC (CRIU)</strong></td><td>~50 – 150 ms</td><td>100% (already pre-warmed)</td><td>Medium; requires Linux with CRIU and closing sockets/pools at checkpoint.</td></tr>
    <tr><td><strong>GraalVM Native Image</strong></td><td>~40 – 120 ms</td><td>~75–90% (no JIT; PGO helps)</td><td>Low-Medium; <em>closed-world</em>, <code>RuntimeHints</code>, slow CI builds.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Decision for your scenario:</strong> for lightweight functions or genuinely intermittent endpoints (strict scale-to-zero &lt;300 ms and simple dependencies), use <strong>GraalVM Native Image</strong> with Spring AOT. For reflection-heavy services that need sustained peak throughput, evaluate <strong>Project CRaC</strong> (supported by Spring Boot 3.2+ via <code>org.crac</code>, which automatically closes <code>SmartLifecycle</code> beans like HikariCP before checkpointing).</li>
</ul>
<pre><code># Enable Spring AOT + AppCDS in a Maven build (pragmatic path)
./mvnw -Pnative-cds package -Dspring.aot.enabled=true

# Running with CRaC in a compatible container (checkpoint and restore)
java -XX:CRaCCheckpointTo=/crac-image \
     -Dspring.context.checkpoint=onRefresh -jar app.jar

java -XX:CRaCRestoreFrom=/crac-image</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  GraalVM Native delivers a very small RAM footprint (ideal for hundreds of tiny microservices), but build times (3–8 min and high CI RAM), lack of traditional JFR/Java agents, and runtime failures from undeclared reflection can drag down team velocity. Also evaluate whether keeping <code>minReplicas: 1</code> with JVM + AppCDS is cheaper than migrating to Native.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Recommending GraalVM Native under the assumption that 'it will also be faster in production throughput', or ignoring the security risk in <strong>Project CRaC</strong> of freezing secrets, tokens, or random seeds inside the snapshot image if they are not refreshed in restore hooks.
</div>
""",
        },
        {
            "id": "sol-090",
            "q_id": "q-090",
            "num": "S90 (9.10):",
            "short_num": "S90",
            "title": "SLIs, SLOs, Error Budgets, and Burn Rate Alerting in Spring Boot Microservices",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> CPU and memory alerts measure <em>causes</em>, not <em>user-facing symptoms</em>. A microservice can sit at 90% CPU serving every request in 30 ms (no real incident) or at 10% CPU returning 500s due to a deadlocked pool. You need to shift to <strong>SLO- and Burn-Rate-driven alerting</strong>:</p>
<ul>
  <li><strong>Business SLIs (Spring Boot):</strong> (1) <em>Availability</em> = ratio of <code>POST /api/checkout</code> requests with non-5xx status; (2) <em>Latency</em> = ratio of valid requests answered in &le; 300 ms. Explicitly configure SLO buckets in Micrometer to get exact Prometheus percentiles without interpolation error.</li>
  <li><strong>SLO and Error Budget:</strong> a monthly 99.9% SLO grants a 0.1% error allowance (43.2 minutes of total downtime, or its equivalent in partial error rate). When the Error Budget is exhausted, feature deployments freeze and the team prioritizes reliability and tech debt.</li>
  <li><strong>Multi-Window, Multi-Burn-Rate Alerts:</strong> instead of waking someone for an isolated 1-minute spike, <em>page</em> the on-call engineer only when the budget consumption rate threatens the SLO (e.g., <strong>14.4x Burn Rate</strong> sustained across a 1h long window and 5m short window = burns 2% of the monthly budget in 1 hour).</li>
</ul>
<pre><code># application.yml: exact SLO buckets for Prometheus histograms
management:
  metrics:
    distribution:
      percentiles-histogram:
        http.server.requests: true
      slo:
        http.server.requests: 100ms, 300ms, 500ms, 1s

# PromQL rule (Fast Burn: 14.4x on a 99.9% SLO =&gt; error &gt; 1.44%)
# (error_rate_1h &gt; 14.4 * 0.001) and (error_rate_5m &gt; 14.4 * 0.001)</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  A 99.99% ('four nines') SLO costs exponentially more than 99.9% (requiring active-active multi-region, strict zero-downtime migrations, and dependencies with equal or higher SLOs). Never promise an SLO higher than the product of your critical synchronous dependencies' SLOs, and always agree on the <strong>Error Budget Policy</strong> with Product before enforcing it.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing a '100% availability target' (it doesn't exist and paralyzes innovation) or alerting on <em>pre-computed percentiles</em> emitted by individual pods (percentiles cannot be mathematically averaged across replicas; they must always be computed from aggregated histogram buckets in Prometheus).
</div>
""",
        },
    ],
}

MODULE_TESTING_SYSTEM_DESIGN = {
    "id": "testing-system-design",
    "num": "10",
    "name": "Strategic Testing, Spring AI, and System Design Case Studies",
    "tag": "Q91–Q101 · Testing, AI & Use Cases",
    "description": (
        "Consolidate quality and sustainable evolution through Spring Boot testing strategies "
        "(Slices, Testcontainers, Contract Testing) and architectural fitness functions with ArchUnit. "
        "Wrap up your preparation with 7 end-to-end System Design and enterprise architecture case studies "
        "(including production Spring AI and RAG) typical of Software Architect and Staff Engineer interviews."
    ),
    "questions": [
        {
            "id": "q-091",
            "sol_id": "sol-091",
            "num": "Q91 (10.1):",
            "short_num": "Q91",
            "title": "Testing Pyramid vs. Testing Trophy, Spring Test Slices, and Preventing TestContext Cache Thrashing",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A Spring Boot microservice's test suite takes 18 minutes in CI and fails intermittently: "
                "almost every test class uses <code>@SpringBootTest</code>, different <code>@MockitoBean</code> declarations "
                "per class, and several <code>@DirtiesContext</code> annotations. How do you redesign the testing strategy "
                "combining pure unit tests, Test Slices (<code>@WebMvcTest</code>, <code>@DataJpaTest</code>), and context caching?"
            ),
            "focus_points": [
                "When to apply the Testing Pyramid (rich domain logic) vs. the Testing Trophy / Honeycomb (I/O-heavy microservices).",
                "Disciplined use of Test Slices (<code>@WebMvcTest</code>, <code>@DataJpaTest</code>, <code>@JsonTest</code>) vs. full <code>@SpringBootTest</code>.",
                "How the Spring TestContext Cache works and why distinct <code>@MockitoBean</code> (formerly <code>@MockBean</code>) setups, varying <code>@ActiveProfiles</code>, and <code>@DirtiesContext</code> trigger dozens of full context restarts.",
                "Designing a shared <code>@IntegrationTest</code> base class with a single reusable context and controlled data cleanup."
            ],
            "interviewer_signal": (
                "Evaluates hands-on experience optimizing slow Spring Boot CI pipelines and understanding of "
                "<code>SpringExtension</code> internals and <code>ApplicationContext</code> caching."
            ),
        },
        {
            "id": "q-092",
            "sol_id": "sol-092",
            "num": "Q92 (10.2):",
            "short_num": "Q92",
            "title": "Realistic Integration Tests with Testcontainers and @ServiceConnection vs. In-Memory H2",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A production deployment broke a query using <code>JSONB</code>, partial indexes, and "
                "<code>SELECT ... FOR UPDATE SKIP LOCKED</code> in PostgreSQL, even though all tests running against H2 "
                "in compatibility mode passed green. How do you migrate your persistence testing strategy to "
                "Testcontainers with <code>@ServiceConnection</code> in Spring Boot 3.1+ without slowing down CI?"
            ),
            "focus_points": [
                "Limitations of H2 (false greens): different SQL dialect, missing native types (<code>JSONB</code>, arrays), divergent locking/isolation semantics, and Flyway migration drift.",
                "Using <code>@ServiceConnection</code> with static/singleton containers (<code>@TestConfiguration</code>) to eliminate <code>@DynamicPropertySource</code> boilerplate.",
                "CI speed optimizations: Singleton Container pattern, local reuse (<code>withReuse(true)</code>), and cleaning state between tests without restarting containers.",
                "Using <code>TestApplication</code> for local development (<code>spring-boot-testcontainers</code>) to achieve full dev/CI parity."
            ],
            "interviewer_signal": (
                "Checks whether the candidate knows modern Spring Boot 3.1+ Testcontainers ergonomics and "
                "avoids the anti-pattern of spinning up a fresh Docker container per test class."
            ),
        },
        {
            "id": "q-093",
            "sol_id": "sol-093",
            "num": "Q93 (10.3):",
            "short_num": "Q93",
            "title": "Consumer-Driven Contract Testing (Pact / Spring Cloud Contract) for Independent Deployments",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your company runs 18 microservices and relies on a shared E2E integration environment to "
                "sign off on releases; every week one team breaks a JSON contract or Kafka event and blocks "
                "everyone else's deployments for days. How do you implement Consumer-Driven Contract Testing "
                "(CDCT) to enable genuinely independent deployments?"
            ),
            "focus_points": [
                "Full CDCT workflow: consumers define minimal expectations (Pact), publish them to a Pact Broker, and providers verify them automatically in CI.",
                "Comparison between Pact (polyglot, consumer-driven, <code>can-i-deploy</code>) and Spring Cloud Contract (JVM-centric, producer-side contracts).",
                "Coverage of both HTTP/REST APIs and asynchronous messaging (Message Pact for Kafka events).",
                "Preventing contract over-specification: validating schema and consumed fields rather than internal logic or brittle exact values."
            ],
            "interviewer_signal": (
                "Looks for understanding that the goal of microservices is deployment autonomy, and that a "
                "monolithic shared E2E environment destroys that autonomy unless largely replaced by contracts."
            ),
        },
        {
            "id": "q-094",
            "sol_id": "sol-094",
            "num": "Q94 (10.4):",
            "short_num": "Q94",
            "title": "Fitness Functions and Automated Architectural Governance with ArchUnit in CI",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "You documented a Hexagonal Architecture in Confluence a year ago, yet during a code review "
                "you find JPA <code>@Entity</code> classes imported inside the domain layer, cyclic dependencies between "
                "modules, <code>@Autowired</code> field injection, and controllers calling repositories directly. "
                "How do you turn your architectural decisions into automated Fitness Functions with ArchUnit?"
            ),
            "focus_points": [
                "Concept of an Architectural Fitness Function (Evolutionary Architecture) executed as a fast JUnit test in the CI pipeline.",
                "Key ArchUnit rules: strict isolation of the <code>domain</code> package (zero <code>org.springframework</code> / <code>jakarta.persistence</code> imports), layered/onion architecture checks, and cycle detection (<code>slices().matching(...).should().beFreeOfCycles()</code>).",
                "Banning Spring anti-patterns (<code>NO_CLASSES_SHOULD_USE_FIELD_INJECTION</code>, controllers free of direct transactional logic).",
                "Gradual adoption in legacy codebases via <code>FreezingArchRule</code> so builds stay green on day one while blocking any new violations."
            ],
            "interviewer_signal": (
                "Evaluates whether the architect practices automated, non-intrusive governance instead of the "
                "'ivory tower architect' anti-pattern of merely reviewing stale diagrams."
            ),
        },
        {
            "id": "q-095",
            "sol_id": "sol-095",
            "num": "Q95 (10.5):",
            "short_num": "Q95",
            "title": "System Design Case Study 1: High-Concurrency Flash Sale Checkout & Inventory Reservation",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Design the Checkout and Inventory Reservation system for an e-commerce Flash Sale built with "
                "Spring Boot: 50,000 users simultaneously try to buy the last 200 units of a hot-key SKU. "
                "The system must guarantee zero overselling, release abandoned reservations after 10 minutes, "
                "and degrade gracefully without taking down the database."
            ),
            "focus_points": [
                "Hot-key concurrency control: why <code>@Version</code> (Optimistic Locking) collapses under retry storms at extreme contention vs. atomic DB decrement / Redis Lua atomic pre-reservation.",
                "Two-phase flow: temporary reservation with TTL (expiry) &rarr; confirmation after payment via choreographed/orchestrated Saga + Transactional Outbox.",
                "Backend protection: virtual waiting room / edge rate limiting, read absorption via caching, and fast-fail rejection once stock hits zero.",
                "Eventual consistency for displayed stock vs. strong consistency at reservation/confirmation time."
            ],
            "interviewer_signal": (
                "Tests end-to-end systems thinking under extreme contention: hot-key handling, separating "
                "reservation from final purchase, and pragmatic Spring Boot + Redis + PostgreSQL patterns."
            ),
        },
        {
            "id": "q-096",
            "sol_id": "sol-096",
            "num": "Q96 (10.6):",
            "short_num": "Q96",
            "title": "System Design Case Study 2: Idempotent, Auditable Payment Gateway in Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Design a Spring Boot Payment Service that integrates multiple external PSPs (Stripe, Adyen) to "
                "process card payments. Despite network timeouts, mobile client retries, and duplicate or "
                "out-of-order webhooks, you must guarantee exactly one charge per user, immutable accounting "
                "traceability (double-entry ledger), minimal PCI-DSS scope, and nightly reconciliation."
            ),
            "focus_points": [
                "Strict end-to-end idempotency: persisted <code>Idempotency-Key</code> with a UNIQUE constraint + atomic state machine before calling the PSP (never hold a DB transaction open across an external HTTP call).",
                "Immutable append-only double-entry ledger separated from operational payment state.",
                "Secure, asynchronous Webhook processing: HMAC signature verification, fast 200 ACK enqueuing into Kafka/Outbox, and handling out-of-order events.",
                "PCI-DSS scope reduction (frontend / PSP tokenization) and a nightly reconciliation job against PSP settlement files."
            ],
            "interviewer_signal": (
                "The quintessential Staff Engineer fintech case: tests mastery of partial failures, "
                "transactional idempotency without distributed 2PC, and accounting/security rigor."
            ),
        },
        {
            "id": "q-097",
            "sol_id": "sol-097",
            "num": "Q97 (10.7):",
            "short_num": "Q97",
            "title": "System Design Case Study 3: Scalable, Fault-Tolerant Multi-Channel Notification Platform",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Design a centralized notification platform (Email, SMS, Push) built with Spring Boot "
                "that handles both critical OTP codes (latency &lt; 3 s) and massive promotional campaigns of "
                "2 million messages. External providers (Twilio, SES, FCM) enforce strict rate limits and "
                "suffer partial outages. How do you design the architecture?"
            ),
            "focus_points": [
                "Isolation by priority and channel: separate Kafka topics (<code>notif.critical.otp</code> vs. <code>notif.bulk.marketing</code>) to prevent bulk sends from blocking OTPs (Head-of-Line blocking).",
                "Deduplication by <code>notificationId</code>, user preference/opt-out management, and a versioned template engine.",
                "Per-provider/per-tenant rate limiting, exponential backoff retries, Dead Letter Queues (DLQ), and automatic failover to a secondary provider (e.g., Twilio &rarr; Vonage).",
                "Delivery observability (bounce/delivered webhooks) and anti-spam / frequency capping."
            ],
            "interviewer_signal": (
                "Assesses the ability to design decoupled asynchronous systems using Bulkheads, priority "
                "queues, third-party resilience, and cost control on paid channels like SMS."
            ),
        },
        {
            "id": "q-098",
            "sol_id": "sol-098",
            "num": "Q98 (10.8):",
            "short_num": "Q98",
            "title": "System Design Case Study 4: High-Throughput Event & Telemetry Ingestion (50k events/sec)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Design a Spring Boot ingestion pipeline capable of receiving 50,000 events/second from "
                "IoT devices and mobile apps, validating and enriching them, and serving both near-real-time "
                "alerts (&lt; 5 s) and 12-month historical analytical queries. How do you avoid saturating threads, "
                "GC, and databases?"
            ),
            "focus_points": [
                "Lightweight non-blocking ingestion tier (Spring WebFlux / Netty or Spring MVC + Virtual Threads) with compact binary payloads (Protobuf/Avro), schema validation, and compression.",
                "Immediate decoupling with Kafka: partitioning by <code>deviceId</code> (avoiding hot partitions), producer tuning (<code>linger.ms</code>, <code>batch.size</code>, <code>lz4</code>/<code>zstd</code> compression, <code>acks=1</code> vs. <code>all</code>).",
                "Batch consumers (<code>@KafkaListener</code> with <code>List&lt;ConsumerRecord&gt;</code>) and backpressure control (<code>pause/resume</code>) during downstream degradation.",
                "Hybrid storage (simplified Lambda/Kappa): hot tier in TimescaleDB/ClickHouse/OpenSearch + cold tier in Iceberg/Parquet on S3."
            ],
            "interviewer_signal": (
                "Tests back-of-the-envelope capacity math, real Kafka/JVM tuning for high throughput, "
                "and choosing the right storage engines for each read pattern."
            ),
        },
        {
            "id": "q-099",
            "sol_id": "sol-099",
            "num": "Q99 (10.9):",
            "short_num": "Q99",
            "title": "System Design Case Study 5: Distributed Multi-Tenant API Rate Limiter and Quotas",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your public SaaS APIs serve thousands of tenants across multiple tiers (Free, Pro, Enterprise) "
                "through 20 Spring Cloud Gateway replicas across two availability zones. You need to enforce "
                "both per-second burst limits (rate limiting) and monthly quotas, adding less than 3 ms of "
                "latency, and define behavior when Redis fails. How do you design it?"
            ),
            "focus_points": [
                "Algorithm choice: Token Bucket / Sliding Window Counter vs. Fixed Window (boundary double-burst issue).",
                "Distributed atomicity in Redis via Lua scripts (avoiding <code>GET</code> + <code>INCR</code> race conditions across Gateway nodes).",
                "Key resolution by <code>tenantId + plan + endpoint</code> (<code>KeyResolver</code> in Spring Cloud Gateway) and standard headers (<code>X-RateLimit-Remaining</code>, <code>429 Too Many Requests</code>, <code>Retry-After</code>).",
                "Graceful degradation on Redis outage: fail-open with local in-memory bucket fallback (Bucket4j/Caffeine) vs. fail-closed for sensitive endpoints."
            ],
            "interviewer_signal": (
                "Evaluates precision in traffic-shaping algorithms, distributed atomicity, and availability "
                "trade-offs (fail-open vs. fail-closed) for a critical-path component."
            ),
        },
        {
            "id": "q-100",
            "sol_id": "sol-100",
            "num": "Q100 (10.10):",
            "short_num": "Q100",
            "title": "System Design Case Study 6: Modernizing a Legacy Spring MVC Monolith into an Evolutionary Architecture",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "You are hired as Lead Architect to modernize a 1.2-million-line Spring MVC / Java 8 monolith "
                "backed by a single 400-table Oracle database tightly coupled via foreign keys and stored "
                "procedures, quarterly deployments with overnight downtime, and almost zero automated tests. "
                "The business will not allow a feature freeze. What is your 12–18 month roadmap?"
            ),
            "focus_points": [
                "Why a 'Big Bang Rewrite' almost always fails and how to align architecture with business value via ADRs and DORA metrics.",
                "Stabilization phase: characterization/contract tests at the boundaries, baseline observability, automated CI/CD, and platform upgrade (Java 21 + Spring Boot 3).",
                "Progressive decomposition: Event Storming / DDD to identify Bounded Contexts &rarr; Modular Monolith (Spring Modulith + ArchUnit) before extracting microservices.",
                "Safe extraction of capabilities and data: Strangler Fig Pattern at the API Gateway, Anti-Corruption Layer (ACL), and CDC (Debezium) to gradually decouple the shared database."
            ],
            "interviewer_signal": (
                "The ultimate Principal/Lead Architect test: blends organizational strategy (Conway's Law), "
                "enterprise risk mitigation, and pragmatic incremental migration tactics."
            ),
        },
        {
            "id": "q-101",
            "sol_id": "sol-101",
            "num": "Q101 (10.11):",
            "short_num": "Q101",
            "title": "System Design Case Study 7: Spring AI Architecture (LLMs, Multi-Tenant RAG, Guardrails, and Cost Control)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Your B2B SaaS company wants to add an enterprise knowledge assistant and automated ticket "
                "triage to its Spring Boot 3.3+ platform using LLMs (Gemini, OpenAI, or local models). "
                "You must avoid vendor lock-in, guarantee strict tenant isolation in the RAG pipeline, "
                "prevent PII leakage and prompt injection, control token spend, and stay resilient when "
                "the AI provider suffers 15-second latencies or 429 errors."
            ),
            "focus_points": [
                "Provider decoupling with <strong>Spring AI</strong> (<code>ChatClient</code>, <code>VectorStore</code>, <code>EmbeddingModel</code>) and a reusable <code>Advisor</code> chain for PII redaction, semantic caching, RAG, and guardrails.",
                "Secure multi-tenant RAG architecture: asynchronous ingestion (chunking + embeddings) and mandatory metadata filtering (<code>tenantId</code>, <code>role</code>) during vector search (e.g., <code>pgvector</code>) to prevent cross-tenant data leaks.",
                "Cost and latency control: <em>Model Routing</em> (lightweight/cheap model for classification, frontier model only for synthesis), <em>Structured Output</em> with Java <code>record</code>s, SSE streaming, and per-tenant token budgets.",
                "Resilience, observability, and evaluation: timeouts/Circuit Breaker with model fallback, Micrometer token/latency metrics, and regression tests against hallucinations."
            ],
            "interviewer_signal": (
                "Evaluates whether you treat generative AI with production engineering rigor (security, data "
                "isolation, latency, FinOps, and graceful degradation) rather than a prototype making raw API calls."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-091",
            "q_id": "q-091",
            "num": "S91 (10.1):",
            "short_num": "S91",
            "title": "Testing Pyramid vs. Testing Trophy, Spring Test Slices, and Preventing TestContext Cache Thrashing",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> An 18-minute CI bottleneck is almost always caused by <strong>Spring TestContext Cache thrashing</strong>. Spring reuses the same <code>ApplicationContext</code> across test classes only when their cache key (configuration, active profiles, properties, and beans overridden with <code>@MockitoBean</code>) is identical. Every class declaring a different <code>@MockitoBean</code> or using <code>@DirtiesContext</code> forces Spring to tear down and boot the entire application all over again.</p>
<ul>
  <li><strong>Balanced strategy:</strong> use <strong>pure unit tests (no Spring)</strong> for domain logic (milliseconds); <strong>Test Slices</strong> (<code>@WebMvcTest</code> for HTTP serialization/validation/security, <code>@DataJpaTest</code> for real queries) for adapters; and a bounded set of <strong><code>@SpringBootTest</code></strong> classes sharing the exact same base configuration.</li>
  <li><strong>Golden rules for the TestContext Cache:</strong> (1) remove <code>@DirtiesContext</code> and clean data explicitly (TRUNCATE / SQL script) between tests; (2) centralize <code>@MockitoBean</code> (introduced in Spring Boot 3.4 replacing <code>@MockBean</code>) in a single shared base class/annotation, or use HTTP stubs like WireMock instead of mocking beans; (3) monitor the number of context startups in CI.</li>
</ul>
<pre><code>@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@ActiveProfiles("integration")
@Import(SharedTestcontainersConfig.class)
public abstract class BaseIntegrationTest {
  // Identical context signature =&gt; single startup for the entire IT suite
  @Autowired
  protected JdbcTemplate jdbc;

  @BeforeEach
  void cleanDatabase() {
    jdbc.execute(
        "TRUNCATE TABLE orders, outbox_events RESTART IDENTITY CASCADE");
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  In microservices with light algorithmic logic and heavy glue code (HTTP, JSON, SQL, Kafka), the <strong>Testing Trophy</strong> (prioritizing fast integration tests with Testcontainers and Slices over hundreds of heavily mocked unit tests) catches far more real bugs and survives internal refactorings much better.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Annotating <code>@SpringBootTest(RANDOM_PORT)</code> tests with <code>@Transactional</code> expecting automatic rollback: real HTTP requests run on a separate server thread in a separate transaction, so they will not see uncommitted test data and will not roll back server-side commits.
</div>
""",
        },
        {
            "id": "sol-092",
            "q_id": "q-092",
            "num": "S92 (10.2):",
            "short_num": "S92",
            "title": "Realistic Integration Tests with Testcontainers and @ServiceConnection vs. In-Memory H2",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> H2 creates a false sense of security ('false greens') because it only partially emulates PostgreSQL/Oracle/MySQL syntax and diverges sharply on native types (<code>JSONB</code>, <code>UUID</code>, ranges), locking behavior (<code>FOR UPDATE SKIP LOCKED</code>), MVCC isolation semantics, and Flyway/Liquibase migrations. In Spring Boot 3.1+, <strong>Testcontainers with <code>@ServiceConnection</code></strong> removes <code>@DynamicPropertySource</code> boilerplate and automatically wires <code>JdbcConnectionDetails</code> to the ephemeral container.</p>
<pre><code>@TestConfiguration(proxyBeanMethods = false)
public class SharedTestcontainersConfig {

  @Bean
  @ServiceConnection
  PostgreSQLContainer&lt;?&gt; postgresContainer() {
    // Exact same image/version as production
    return new PostgreSQLContainer&lt;&gt;("postgres:16.4-alpine")
        .withReuse(true);
  }

  @Bean
  @ServiceConnection
  KafkaContainer kafkaContainer() {
    return new KafkaContainer(DockerImageName.parse("apache/kafka:3.8.0"))
        .withReuse(true);
  }
}</code></pre>
<ul>
  <li><strong>CI speed:</strong> declare containers as singleton beans in a single <code>@TestConfiguration</code> shared by your base class (PostgreSQL starts once in ~1.5 s for 100 tests). Pin exact <code>alpine</code> image tags and enable <code>testcontainers.reuse.enable=true</code> on local developer machines.</li>
  <li><strong>Dev/CI parity:</strong> create a <code>TestOrdersApplication</code> in <code>src/test/java</code> invoking <code>SpringApplication.from(OrdersApplication::main).with(SharedTestcontainersConfig.class).run(args)</code> to run locally against the exact same topology.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Testcontainers requires a Docker/Podman daemon or Testcontainers Cloud on CI runners. In large pipelines, split the build into two stages: fast unit tests (&lt;30 s) on every push, and Testcontainers integration tests sharded in parallel per module on Pull Requests.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Declaring non-<code>static</code> <code>@Container</code> fields on every <code>@DataJpaTest</code> class: it starts and destroys a brand-new PostgreSQL container per test method or class, blowing up suite execution time and causing the team to abandon integration testing.
</div>
""",
        },
        {
            "id": "sol-093",
            "q_id": "q-093",
            "num": "S93 (10.3):",
            "short_num": "S93",
            "title": "Consumer-Driven Contract Testing (Pact / Spring Cloud Contract) for Independent Deployments",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Shared E2E environments are brittle, slow, and reintroduce a 'deployment monolith'. With <strong>Consumer-Driven Contract Testing (CDCT)</strong>, each consumer specifies only the exact expectations it relies on from a provider; those expectations are verified deterministically in seconds inside each service's own CI pipeline.</p>
<pre><code>[Consumer CI: Checkout]                  [Provider CI: Inventory]
  1. Test against Pact Mock                4. Fetch Pacts from Broker
  2. Generate JSON contract --&gt; [Pact   --&gt; 5. Replay against real Provider
  3. Publish pact (v1.4)       Broker]        (with mocked Provider States)
                                  |        6. Publish PASS/FAIL result
  7. CD Gate: pact-broker can-i-deploy --pacticipant=inventory --to-env=prod</code></pre>
<table>
  <thead>
    <tr><th>Tool</th><th>Model</th><th>Best Fit</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Pact + Pact Broker</strong></td><td>Consumer generates contracts; Broker tracks compatibility matrix (<code>can-i-deploy</code>).</td><td>Polyglot ecosystems (Java, Node, Go, frontend) and async messaging (Message Pact).</td></tr>
    <tr><td><strong>Spring Cloud Contract</strong></td><td>DSL contracts (YAML/Groovy) in the provider repo generating WireMock stubs and JUnit tests.</td><td>100% Spring/JVM organizations with tightly aligned teams and no Pact Broker infrastructure.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Safe evolution:</strong> combine CDCT with <em>Expand-and-Contract</em> for APIs and events (add optional fields first, verify via the Broker that no production consumer still relies on the old field, and only then remove it).</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  CDCT validates <strong>contract shape and semantics</strong> (headers, status codes, types, event payloads), but it does not 100% replace a small set of synthetic <em>smoke tests</em> in staging/production covering 2–3 critical business journeys (login, checkout). The goal is shrinking E2E from 500 slow cases down to 5 vital flows.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Writing contracts that assert exact business values or fields the consumer never reads (over-specification): every minor provider change will needlessly break contracts. Use <em>type/format matchers</em> (e.g., <code>like("USD")</code>, <code>uuid()</code>) and follow Postel's Law.
</div>
""",
        },
        {
            "id": "sol-094",
            "q_id": "q-094",
            "num": "S94 (10.4):",
            "short_num": "S94",
            "title": "Fitness Functions and Automated Architectural Governance with ArchUnit in CI",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> An architecture that lives only in a wiki suffers <em>architectural drift</em> within weeks. <strong>Fitness Functions</strong> turn structural invariants into automated JUnit tests that execute on every Pull Request in under 2 seconds via <strong>ArchUnit</strong> (compiled bytecode analysis).</p>
<pre><code>@AnalyzeClasses(packages = "com.acme.orders",
    importOptions = ImportOption.DoNotIncludeTests.class)
public class ArchitectureFitnessTest {

  @ArchTest
  static final ArchRule domainMustBeFrameworkFree =
      noClasses().that().resideInAPackage("..domain..")
          .should().dependOnClassesThat()
          .resideInAnyPackage(
              "org.springframework..", "jakarta.persistence..");

  @ArchTest
  static final ArchRule hexagonalBoundaries =
      onionArchitecture()
          .domainModels("..domain.model..")
          .domainServices("..domain.service..")
          .applicationServices("..application..")
          .adapter("rest", "..adapter.in.web..")
          .adapter("jpa", "..adapter.out.persistence..");

  @ArchTest
  static final ArchRule noFieldInjection =
      GeneralCodingRules.NO_CLASSES_SHOULD_USE_FIELD_INJECTION;

  @ArchTest
  static final ArchRule noPackageCycles =
      slices().matching("com.acme.orders.(*)..").should().beFreeOfCycles();
}</code></pre>
<ul>
  <li><strong>Adopting in legacy projects with existing debt:</strong> wrap strict rules in <code>FreezingArchRule.freeze(rule)</code>. ArchUnit records a baseline (<em>violation store</em>) of historical infractions, blocks any new violations from entering, and automatically shrinks the baseline as the team refactors.</li>
  <li><strong>Synergy with Spring Modulith:</strong> if you are building a modular monolith, complement ArchUnit with <code>ApplicationModules.of(App.class).verify()</code> to enforce module boundaries and internal events.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Overly rigid or poorly designed rules frustrate engineers and tempt them into adding <code>@SuppressWarnings</code> or disabling the suite. Start with 5–7 high-leverage rules (domain isolation, zero cycles, no field injection, port/adapter naming) and tie every failure message (<code>.because("ADR-004: ...")</code>) to the ADR explaining why.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Relying solely on manual code reviews or style linters (Checkstyle/Sonar) to govern layer and module dependencies: human reviewers inevitably approve shortcuts under deadline pressure, whereas a CI Fitness Function is objective and relentless.
</div>
""",
        },
        {
            "id": "sol-095",
            "q_id": "q-095",
            "num": "S95 (10.5):",
            "short_num": "S95",
            "title": "System Design Case Study 1: High-Concurrency Flash Sale Checkout & Inventory Reservation",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In a Flash Sale (50,000 users competing for 200 units of a single SKU), optimistic locking (JPA <code>@Version</code>) suffers a &gt;99% failure rate and saturates CPU/connections with retry storms, while prolonged pessimistic locking (<code>SELECT FOR UPDATE</code>) exhausts the HikariCP pool. The solution combines <strong>edge admission control</strong>, <strong>atomic Redis pre-reservation</strong>, and <strong>durable transactional confirmation with Outbox</strong>:</p>
<pre><code>[50k Users] -&gt; [CDN / Waiting Room + Gateway Rate Limit]
                      |
                      v (filtered traffic)
            [Checkout Service (Spring Boot)]
               |                        |
   1. Atomic DECR (Lua)          2. Create PENDING Order
      + 10 min TTL                  + Outbox Event (TX)
               v                        v
        [Redis Cluster]          [PostgreSQL (Orders)]
                                        | (Debezium / Poller)
                                        v
                                     [Kafka]
                                    /       \
                                   v         v
                         [Payment Svc]   [Inventory Svc]
                       (Confirms payment) (UPDATE stock WHERE avail &gt;= qty)</code></pre>
<ul>
  <li><strong>Layer 1 — Absorption and instant rejection:</strong> preload the Flash SKU's available stock into Redis. An <strong>atomic Lua script</strong> checks <code>stock &gt;= qty</code>, decrements the counter, and records an idempotent reservation token (<code>userId:skuId</code>). Once it hits 0, it returns <code>409 Sold Out</code> in &lt;2 ms without touching PostgreSQL.</li>
  <li><strong>Layer 2 — Durable truth and zero overselling:</strong> only the 200 winning requests reach PostgreSQL, where <code>Inventory Service</code> performs a conditional atomic decrement: <code>UPDATE inventory SET reserved = reserved + :q, available = available - :q WHERE sku_id = :id AND available &gt;= :q</code>.</li>
  <li><strong>Layer 3 — Expiration and compensation (10 min):</strong> a reservations table with <code>expires_at</code> (polled by a job using <code>FOR UPDATE SKIP LOCKED</code> or a delayed message) releases unpaid units in PostgreSQL and restores the quota in Redis via a compensating event.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Using Redis as a pre-reservation shield delivers single-digit millisecond latency, but Redis is an in-memory store with asynchronous replication (it can lose the latest decrement during a failover). That is why <strong>PostgreSQL remains the authoritative source of truth</strong> via <code>UPDATE ... WHERE available &gt;= :q</code>; in the worst-case Redis failover, a few extra requests reach the DB and are cleanly rejected without ever overselling.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing a distributed 2PC/XA transaction across Checkout, Inventory, and Payment, or holding a pessimistic row lock on the SKU while the user spends minutes typing in their credit card.
</div>
""",
        },
        {
            "id": "sol-096",
            "q_id": "q-096",
            "num": "S96 (10.6):",
            "short_num": "S96",
            "title": "System Design Case Study 2: Idempotent, Auditable Payment Gateway in Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The cardinal rule of payment systems is to <strong>never hold a database transaction open across an HTTP call to an external PSP</strong> (it exhausts HikariCP and causes rollbacks after real charges have already succeeded). Instead, use a <strong>persisted state machine across two short transactions + Idempotency-Key + immutable double-entry ledger</strong>:</p>
<pre><code>[Client App] -(token + Idempotency-Key)-&gt; [Payment Service (Spring Boot)]
                                              |
  TX1: INSERT payment(CREATED, UNIQUE key) ---+--&gt; [PostgreSQL]
       (if exists: return current state)            - payments (FSM)
                                                    - ledger_entries (append)
  HTTP (outside TX): POST PSP (same key)  --&gt; [PSP: Stripe / Adyen]
                                                    |
  TX2: UPDATE payment(AUTHORIZED/CAPTURED)          | (HMAC Webhook)
       + INSERT ledger_entries (Debit/Credit) &lt;-----+
       + INSERT outbox_events --&gt; [Kafka] --&gt; [Order/Notification Svc]
                                                    |
  Nightly Batch (02:00): [Reconciliation Job] &lt;-(Settlement File)</code></pre>
<ul>
  <li><strong>Idempotency and concurrency:</strong> the client sends a UUID in <code>Idempotency-Key</code>. A <code>UNIQUE INDEX</code> on <code>(merchant_id, idempotency_key)</code> plus a payload hash prevents concurrent double execution; the exact same key is forwarded to the PSP to guard against network timeouts.</li>
  <li><strong>Immutable Double-Entry Ledger:</strong> never mutate a balance in place with <code>UPDATE balance = balance - X</code> without an audit trail. Every capture or refund inserts two immutable rows summing to zero (<code>DEBIT customer_clearing</code>, <code>CREDIT merchant_payable</code>), guaranteeing full auditability.</li>
  <li><strong>Webhooks and PCI-DSS:</strong> the frontend tokenizes the card directly with the PSP SDK (our Spring Boot backend never sees the PAN/CVV, keeping scope down to PCI SAQ-A). The webhook endpoint verifies the HMAC signature, persists the event idempotently (by <code>psp_event_id</code>), returns <code>200 OK</code> in &lt;200 ms, and applies monotonic FSM transitions (ignoring stale or out-of-order events).</li>
  <li><strong>Reconciliation:</strong> a nightly Spring Batch job reconciles our ledger against the PSP's settlement file and raises discrepancy alerts for orphaned charges.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  On a PSP timeout in the middle step, the payment stays in <code>UNKNOWN / PENDING_CONFIRMATION</code> rather than immediately flipping to <code>FAILED</code>. Asynchronous status polling against the PSP or the incoming webhook resolves the final state, prioritizing <strong>zero duplicate charges</strong> over an immediate synchronous answer during a network failure.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Storing raw card numbers in your database 'encrypted with AES', using <code>double/float</code> instead of <code>BigDecimal</code> or integer minor units (cents + ISO 4217 currency), or trusting only the synchronous PSP response without nightly reconciliation.
</div>
""",
        },
        {
            "id": "sol-097",
            "q_id": "q-097",
            "num": "S97 (10.7):",
            "short_num": "S97",
            "title": "System Design Case Study 3: Scalable, Fault-Tolerant Multi-Channel Notification Platform",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> To guarantee that a 2-million-message promotional campaign never delays a critical OTP SMS, the architecture must enforce <strong>strict isolation by priority and channel (Bulkhead Pattern)</strong> combined with Kafka topic decoupling and resilient per-provider adapters:</p>
<pre><code>[Domain Services] -(REST/Kafka)-&gt; [Notification Orchestrator]
                                    |- Deduplication (Redis/DB)
                                    |- Preferences, Opt-out &amp; Templates
                                    v
        +---------------------------+---------------------------+
        v                           v                           v
 [Topic: notif.otp.high]   [Topic: notif.tx.normal]   [Topic: notif.bulk.low]
        |                           |                           |
        v                           v                           v
 [SMS/Push High Workers]   [Email/Push Workers]       [Bulk Workers]
   (Rate Limit + Circuit     (Retry Topics 1m/5m)      (Throttled/Quotas)
    Breaker + Failover)             |
       /         \                  v
  [Twilio]     [Vonage]      [DLQ + Replay Tool]</code></pre>
<ul>
  <li><strong>Traffic isolation:</strong> separate topics (<code>high</code>, <code>normal</code>, <code>bulk</code>) consumed by independent consumer groups and Kubernetes Deployments with distinct HPA policies. OTPs get dedicated capacity and p99 latency &lt; 2 s.</li>
  <li><strong>Idempotency and anti-fatigue:</strong> check <code>notificationId</code> in Redis/PostgreSQL to prevent duplicate sends on Kafka retries; enforce per-user suppression windows to cap marketing frequency.</li>
  <li><strong>External provider resilience:</strong> each adapter (SES, Twilio, FCM) wraps a <strong>distributed Rate Limiter</strong> tuned to the contracted TPS and a <strong>Circuit Breaker</strong> (Resilience4j). If the primary SMS provider breaches its 5xx/timeout threshold, the router automatically fails over to a secondary provider (e.g., Twilio &rarr; Vonage) for OTP traffic.</li>
  <li><strong>Transient vs. permanent failures:</strong> 5xx/429 responses move to <em>Non-Blocking Retry Topics</em> with exponential backoff (Spring Kafka <code>@RetryableTopic</code>), whereas <code>400 Invalid Phone / Hard Bounce</code> is marked permanently failed immediately without retrying and updates the contact's reachability status.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  OTP SMS messages should carry a <strong>short TTL</strong> (e.g., 2–3 minutes): delivering an expired code 15 minutes late confuses the user and wastes SMS spend. Drop expired messages in the worker by checking the timestamp before calling the provider.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Mixing OTP and marketing notifications in the same Kafka topic, or performing blocking retries (<code>Thread.sleep</code>) inside a consumer: it stalls the entire partition and triggers continuous consumer-group rebalance loops.
</div>
""",
        },
        {
            "id": "sol-098",
            "q_id": "q-098",
            "num": "S98 (10.8):",
            "short_num": "S98",
            "title": "System Design Case Study 4: High-Throughput Event & Telemetry Ingestion (50k events/sec)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> At 50,000 events/s (~500 bytes/event = ~25 MB/s sustained, ~2.1 TB/day raw), writing row-by-row into a relational database from an HTTP endpoint is unviable. The key is <strong>stateless non-blocking ingestion</strong>, <strong>aggressive Kafka batching</strong>, and <strong>hybrid hot/cold storage</strong>:</p>
<pre><code>[IoT/Mobile] -(HTTPS/gRPC + Protobuf/gzip batch)-&gt; [NLB / Ingress]
                                                         |
                                                         v
                                          [Ingest API: Spring WebFlux]
                                          (JWT + Schema + Async Kafka)
                                                         |
                                                         v
                                    [Kafka: telemetry.raw (64+ parts)]
                                     (Key: deviceId, zstd, 64KB batch)
                                          /                       \
                                         v                         v
                         [Stream Processor / Alerting]    [Batch Sink Workers]
                         (Kafka Streams / Flink &lt;5s)      (List&lt;Record&gt; 1k-5k)
                                      |                      /            \
                                      v                     v              v
                                 [RT Alerts]    [ClickHouse/Timescale] [S3 Iceberg]
                                                 (Hot: 7-30 days)      (Cold: 12m)</code></pre>
<ul>
  <li><strong>Ingestion tier (Spring WebFlux / Netty):</strong> accept micro-batches from clients (e.g., 50–100 events per gzip/Protobuf POST), validate quickly in memory, and publish asynchronously to Kafka without blocking threads. Respond with <code>202 Accepted</code>.</li>
  <li><strong>Kafka tuning for throughput:</strong> set <code>compression.type=zstd</code> (or <code>lz4</code> for lower CPU), <code>linger.ms=10..20</code>, <code>batch.size=65536</code>, and enough partitions (e.g., 64–128) to scale consumers in parallel. For 'noisy' devices (hot keys), append a salt suffix (<code>deviceId#0..3</code>) when strict global ordering isn't required.</li>
  <li><strong>Batch consumption and backpressure:</strong> configure Spring Kafka with <code>factory.setBatchListener(true)</code> and <code>max.poll.records=1000</code>, writing via <code>COPY</code> or columnar bulk inserts into ClickHouse/TimescaleDB. If downstream saturates, pause the Kafka container (<code>pause()</code>) while preserving heartbeats to avoid rebalance storms.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  For sensor telemetry where losing 1 reading in a million is acceptable relative to cost, <code>acks=1</code> lowers latency and replication overhead; if events carry regulatory or billing impact, require <code>acks=all</code> + <code>enable.idempotence=true</code> and downstream deduplication by <code>eventId</code>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Calling Spring Data JPA <code>saveAll()</code> against a non-partitioned PostgreSQL table at 50k writes/s, or parsing verbose JSON with heavy reflection that allocates hundreds of MB/s of Eden garbage and triggers constant GC pauses.
</div>
""",
        },
        {
            "id": "sol-099",
            "q_id": "q-099",
            "num": "S99 (10.9):",
            "short_num": "S99",
            "title": "System Design Case Study 5: Distributed Multi-Tenant API Rate Limiter and Quotas",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> To enforce both short-term <em>burst</em> limits and monthly quotas across 20 <strong>Spring Cloud Gateway</strong> nodes within &lt; 3 ms, split the problem into two tiers: <strong>short-term Rate Limiting in Redis using an atomic Token Bucket (Lua)</strong> and <strong>asynchronous monthly quota accounting</strong> off the hot path.</p>
<pre><code>[Client] -&gt; [Spring Cloud Gateway (20 reactive replicas)]
               |-- 1. Extract tenantId + plan (JWT/API Key in Caffeine cache)
               |-- 2. Evaluate Token Bucket via Redis Lua script (~0.8 ms)
               |      |-- Allowed  -&gt; Forward + X-RateLimit-Remaining headers
               |      |-- Exceeded -&gt; 429 Too Many Requests + Retry-After
               |      |- Redis Down-&gt; Local Bucket fallback (Fail-Open)
               +-- 3. Emit aggregated usage (async Kafka) -&gt; [Quota Billing Svc]</code></pre>
<ul>
  <li><strong>Token Bucket in Lua:</strong> unlike <em>Fixed Window</em> (which allows double the limit across minute boundaries), Token Bucket supports controlled bursts (<code>burstCapacity</code>) while enforcing a steady rate (<code>replenishRate</code>). Running it in a single Lua script (as Spring Cloud Gateway's <code>RedisRateLimiter</code> does) eliminates cross-replica race conditions and saves network round-trips.</li>
  <li><strong>Dynamic multi-tenancy:</strong> build keys as <code>tenant:{id}:route:{routeId}</code>, reading per-plan policies (Free/Pro/Enterprise) from a local Caffeine cache refreshed via Pub/Sub so the hot path never queries a database.</li>
  <li><strong>Redis outage degradation:</strong> enforce a strict 50–100 ms timeout + Circuit Breaker toward Redis. For general business APIs, use <strong>controlled Fail-Open</strong> with an in-memory per-node limiter (dividing the tenant's quota by the estimated replica count); for sensitive endpoints (login, paid SMS, expensive AI), enforce <strong>Fail-Closed</strong>.</li>
</ul>
<pre><code>@Bean
KeyResolver tenantRouteKeyResolver() {
  return exchange -&gt; Mono.just(
      exchange.getRequest().getHeaders().getFirst("X-Tenant-Id")
      + ":" + exchange.getRequest().getPath().value());
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  At very high scale (&gt;100k req/s), one Redis round-trip per request can itself become a bottleneck. The advanced <em>Batch Token Reservation</em> technique leases batches of N tokens (e.g., 20 tokens) from Redis into each Gateway node's local memory, cutting Redis load by 20x in exchange for slightly eventual precision.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Implementing counters with separate <code>GET</code> and <code>INCR</code> calls from Java (classic race condition under concurrency), or allowing a 5-second Redis timeout to block every API Gateway request and cause a total platform outage.
</div>
""",
        },
        {
            "id": "sol-100",
            "q_id": "q-100",
            "num": "S100 (10.10):",
            "short_num": "S100",
            "title": "System Design Case Study 6: Modernizing a Legacy Spring MVC Monolith into an Evolutionary Architecture",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Rewriting a 1.2M-line monolith from scratch while the business keeps shipping features (<em>Big Bang Rewrite</em>) fails predictably because you chase a moving target and lose years of implicit business rules. The winning roadmap applies <strong>4-phase evolutionary modernization</strong> guided by ADRs and DORA metrics (Lead Time, Deployment Frequency, Change Failure Rate):</p>
<pre><code>[Clients] --&gt; [API Gateway / Strangler Router]
                 |                          |
         (legacy traffic)          (extracted capability)
                 v                          v
   [Spring Boot 3 Modular Monolith]   [New Microservice]
   (Modules A, B, C + ArchUnit)       (Dedicated PostgreSQL DB)
         |                \                 ^
         v                 \                | (CDC: Debezium + Kafka)
   [Legacy Oracle] ---------+---------------+ (Anti-Corruption Layer)</code></pre>
<ul>
  <li><strong>Phase 1 — Safety net and frequent delivery (Months 1–3):</strong> introduce observability (OTel), automated CI/CD, <em>characterization tests</em> (black-box/contract tests around the highest-revenue flows), and a platform upgrade (Java 8 &rarr; 21, Spring MVC &rarr; Spring Boot 3 aided by OpenRewrite) to move from quarterly to weekly releases.</li>
  <li><strong>Phase 2 — Domain discovery and Modular Monolith (Months 4–7):</strong> run Event Storming workshops to identify Bounded Contexts. Reorganize <em>inside</em> the monolith first into modules with explicit interfaces (Spring Modulith + ArchUnit with <code>FreezingArchRule</code>) and sever direct cross-module table queries via views or internal service APIs.</li>
  <li><strong>Phase 3 — Incremental extraction with Strangler Fig + ACL (Months 8–14):</strong> pick a first domain with <strong>high rate of change and low coupling</strong> (never the most tangled core). Deploy the new service behind the API Gateway, place an <strong>Anti-Corruption Layer (ACL)</strong> to translate legacy models, and synchronize transitional data via <strong>CDC (Debezium on Oracle)</strong> into Kafka to eliminate direct reads against the shared DB.</li>
  <li><strong>Phase 4 — Data decoupling and team autonomy (Months 15–18):</strong> flip the write path to the new service, validate parity via <em>shadow reads / dark launch</em>, decommission affected stored procedures, and align cross-functional teams to each domain (Inverse Conway Maneuver).</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  <strong>Not everything should become a microservice.</strong> Many stable domains inside the monolith (e.g., master reference catalogs or internal back-office admin) deliver far better ROI staying inside a well-governed <strong>Modular Monolith</strong> than paying the operational tax of networking, distributed observability, and eventual consistency.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing to 'extract 15 microservices in parallel sharing the same Oracle database' (creating a <em>distributed monolith</em> with the worst of both worlds) or kicking off modernization without agreed business metrics and boundary regression tests.
</div>
""",
        },
        {
            "id": "sol-101",
            "q_id": "q-101",
            "num": "S101 (10.11):",
            "short_num": "S101",
            "title": "System Design Case Study 7: Spring AI Architecture (LLMs, Multi-Tenant RAG, Guardrails, and Cost Control)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In production, an LLM is an external dependency that is <strong>non-deterministic, slow (seconds), billed per token, and introduces its own attack surface</strong> (prompt injection and data exfiltration). With <strong>Spring AI</strong>, we apply Hexagonal Architecture over <code>ChatClient</code> and encapsulate cross-cutting concerns via the <strong>Advisor</strong> pattern (analogous to interceptors/filters for prompts and responses), while completely separating the RAG ingestion pipeline from the query hot path:</p>
<pre><code>[User] --&gt; [Spring Boot API + Virtual Threads / SSE]
              |-- 1. PiiRedactionAdvisor (masks SSN/cards/emails)
              |-- 2. SemanticCacheAdvisor (Redis Vector: hit &lt; 25 ms, $0)
              |-- 3. QuestionAnswerAdvisor (pgvector RAG WHERE tenant_id=?)
              |-- 4. ModelRouter + Resilience4j (Primary LLM -&gt; Fallback)
              +-- 5. OutputGuardrailAdvisor + Micrometer (tokens &amp; cost)</code></pre>
<ul>
  <li><strong>Secure Multi-Tenant RAG:</strong> document ingestion runs asynchronously in the background (Kafka &rarr; extractor &rarr; semantic chunking with overlap &rarr; <code>EmbeddingModel</code> &rarr; <code>VectorStore</code> on PostgreSQL <code>pgvector</code>). Every query enforces a <code>FilterExpression</code> derived from <code>SecurityContext</code> (<code>tenantId == jwt.tenant</code>), never trusted from client input.</li>
  <li><strong>Deterministic outputs and streaming:</strong> use <strong>Structured Output</strong> mapping JSON Schema responses directly into a Java <code>record</code> for automated workflows (ticket triage), and <strong>SSE streaming</strong> (<code>.stream().content()</code>) for conversational UX to minimize <em>Time-To-First-Token (TTFT)</em>.</li>
  <li><strong>FinOps and Resilience:</strong> enforce per-tenant token budgets, <em>Model Routing</em> (Flash/Mini models for 80% of simple tasks), <em>Semantic Caching</em> in Redis for repeated queries, and <code>CircuitBreaker</code> + <code>TimeLimiter</code> falling back to a secondary provider or a deterministic non-AI path.</li>
  <li><strong>Observability and Evaluation:</strong> Spring AI emits native Micrometer/OTel metrics (<code>gen_ai.client.token.usage</code>, latency per model and tenant) and supports running automated evaluators in CI against a <em>golden dataset</em> to catch hallucination regressions whenever prompts or models change.</li>
</ul>
<pre><code>public record TicketTriage(String category, String priority,
                           boolean requiresHuman) {}

@Service
public class EnterpriseAiAssistant {
  private final ChatClient chatClient;
  private final VectorStore vectorStore;

  public TicketTriage classify(String tenantId, String ticketText) {
    var filter = new FilterExpressionBuilder().eq("tenantId", tenantId).build();
    var ragAdvisor = QuestionAnswerAdvisor.builder(vectorStore)
        .searchRequest(SearchRequest.builder()
            .topK(4).similarityThreshold(0.78)
            .filterExpression(filter).build())
        .build();

    return chatClient.prompt()
        .advisors(ragAdvisor)
        .system("Classify the ticket using only the authorized context.")
        .user(ticketText)
        .call()
        .entity(TicketTriage.class);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Reusing <strong>PostgreSQL with <code>pgvector</code></strong> as your <code>VectorStore</code> avoids adding another infrastructure component and provides transactional consistency plus standard SQL RBAC/multi-tenant filtering up to tens of millions of embeddings. Only when you reach massive scale with sub-10 ms pure ANN search requirements should you introduce a dedicated vector database (Qdrant, Milvus, Pinecone).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Concatenating raw user input into a prompt against a shared vector index without a strict <code>tenantId</code> filter (critical cross-tenant data leak via prompt injection), or executing blocking 10-second LLM calls inside a <code>@Transactional</code> method and starving the HikariCP connection pool.
</div>
""",
        },
    ],
}

MODULES_CLOUD_CASES = [MODULE_OBSERVABILITY_CLOUD, MODULE_TESTING_SYSTEM_DESIGN]
