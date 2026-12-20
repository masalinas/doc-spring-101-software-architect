# -*- coding: utf-8 -*-
"""
Modules 5 and 6:
  - Module 5: Microservices and Distributed Systems Patterns (Q41–Q50)
  - Module 6: Event-Driven Architecture and Messaging (Kafka / RabbitMQ) (Q51–Q60)
"""

MODULE_MICROSERVICES = {
    "id": "microservices-distributed",
    "num": "5",
    "name": "Microservices and Distributed Systems Patterns",
    "tag": "Q41–Q50 · Distributed Systems",
    "description": (
        "Master structural distributed systems patterns with Spring Boot: data isolation, "
        "eventual consistency with Saga and Transactional Outbox, and infrastructure "
        "boundaries in Kubernetes and Service Mesh. Evaluate architectural decisions "
        "under CAP/PACELC, distributed locking, idempotency, and resilient communication "
        "without falling into the distributed monolith antipattern."
    ),
    "questions": [
        {
            "id": "q-041",
            "sol_id": "sol-041",
            "num": "Q41 (5.1):",
            "short_num": "Q41",
            "title": "Database-per-Service and Aggregated Queries Without a Shared Database",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "In an e-commerce platform with independent Spring Boot microservices "
                "(Orders, Customers, Inventory, and Payments), each owning its own PostgreSQL "
                "database, the product team requests an admin dashboard that filters orders "
                "by customer name, low-stock SKU, and payment status with pagination in under "
                "200 ms. A developer proposes creating cross-schema SQL views on a single shared "
                "cluster to run direct JOINs. How do you push back on this proposal and what "
                "alternative patterns would you design?"
            ),
            "focus_points": [
                "Why a shared database breaks independent deployability and couples internal schemas.",
                "When to apply API Composition vs CQRS with a materialized view (Read Model) fed by events.",
                "Trade-offs of eventual consistency, tail latency, pagination, and complex cross-service filtering."
            ],
            "interviewer_signal": (
                "Evaluates whether the candidate defends data encapsulation without dogmatism and knows "
                "how to distinguish when an HTTP aggregator suffices versus when a CQRS projection is justified."
            ),
        },
        {
            "id": "q-042",
            "sol_id": "sol-042",
            "num": "Q42 (5.2):",
            "short_num": "Q42",
            "title": "Distributed Transactions: Why to Avoid 2PC (XA) and How to Design the Saga Pattern",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your architecture's checkout flow spans four Spring Boot microservices: "
                "Order Service, Payment Service, Inventory Service, and Shipping Service. If "
                "stock reservation fails after charging the card, the business cannot leave "
                "orphaned charges or locked inventory. Engineering leadership asks why not use "
                "XA / Two-Phase Commit (2PC) distributed transactions like in the legacy JEE "
                "monolith. How do you justify ruling out 2PC and how would you design a robust Saga?"
            ),
            "focus_points": [
                "Limitations of 2PC/XA in microservices: long-lived locks, coordinator as a SPOF, and lack of support in NoSQL/Kafka.",
                "Choreography vs Orchestration Saga: selection criteria based on flow complexity and operational visibility.",
                "Design of pivot, retriable, and compensating transactions (business semantics, not DB rollback) and temporary inconsistencies (ACD without I)."
            ],
            "interviewer_signal": (
                "Looks for genuine mastery of the compensation model, handling isolation countermeasures "
                "(such as PENDING states), and mature judgment between choreography and orchestration."
            ),
        },
        {
            "id": "q-043",
            "sol_id": "sol-043",
            "num": "Q43 (5.3):",
            "short_num": "Q43",
            "title": "The Dual-Write Problem and Its Solution with Transactional Outbox (Polling vs CDC)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "In a Spring Boot billing service, a `@Transactional` method saves an `Invoice` "
                "entity in PostgreSQL and immediately calls `kafkaTemplate.send(...)` to notify "
                "the accounting service. In production, they detect saved invoices with no Kafka "
                "event and published events whose PostgreSQL transaction rolled back at commit "
                "time. Why does this Dual-Write problem happen, and how do you implement the "
                "Transactional Outbox pattern comparing Polling Publisher against CDC with Debezium?"
            ),
            "focus_points": [
                "Dual-Write failure modes (crash after DB commit, late rollback after broker publish, network timeouts).",
                "Local atomicity of the `outbox_events` table within the same ACID transaction as the business aggregate.",
                "Technical and operational comparison between Polling Publisher (`SKIP LOCKED`) and Change Data Capture (Debezium over WAL/binlog)."
            ],
            "interviewer_signal": (
                "Differentiates a Staff architect who understands real consistency failures between DB and "
                "broker from someone who thinks placing `kafkaTemplate.send` at the end of `@Transactional` is atomic."
            ),
        },
        {
            "id": "q-044",
            "sol_id": "sol-044",
            "num": "Q44 (5.4):",
            "short_num": "Q44",
            "title": "API Gateway (Spring Cloud Gateway) vs Backend for Frontend (BFF) and Their Boundaries",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Your organization exposes 25 microservices consumed by an iOS/Android mobile app, "
                "a customer web SPA, and an internal operations portal. The team centralized on "
                "Spring Cloud Gateway and now wants to add mobile-specific DTO transformations, "
                "channel-specific discount rules, and orchestration of five downstream calls inside "
                "its filters. Which responsibilities truly belong in the API Gateway, when should "
                "you introduce one or more BFFs, and why is putting business logic in the Gateway an antipattern?"
            ),
            "focus_points": [
                "Legitimate cross-cutting Gateway responsibilities: routing, TLS/CORS, rate limiting, JWT/OAuth2 validation, and observability.",
                "The bloated Gateway (Mini-ESB) antipattern: deployment coupling, platform-team bottleneck, and latency explosion.",
                "BFF pattern per user experience (Mobile BFF, Web BFF) while keeping domain logic inside the microservices."
            ],
            "interviewer_signal": (
                "Checks whether the candidate draws clear boundaries between edge routing, channel "
                "adaptation (BFF), and business domain logic, avoiding recreating a monolithic ESB."
            ),
        },
        {
            "id": "q-045",
            "sol_id": "sol-045",
            "num": "Q45 (5.5):",
            "short_num": "Q45",
            "title": "Service Discovery and Distributed Configuration: Native Kubernetes vs Spring Cloud",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A team is migrating 30 Spring Boot 3 microservices from virtual machines running "
                "Spring Cloud Netflix Eureka and Spring Cloud Config Server to a production "
                "Kubernetes cluster (EKS/GKE). They want to stand up Eureka and Config Server "
                "inside Kubernetes as well 'so we do not have to touch the Spring architecture.' "
                "When is Spring Cloud redundant in Kubernetes, which components does the platform "
                "natively replace, and in what hybrid scenarios does it still make sense to keep "
                "Config Server or Discovery?"
            ),
            "focus_points": [
                "Replacing Eureka and client-side load balancing with Kubernetes Service, CoreDNS, and kube-proxy (or Service Mesh).",
                "Configuration management with ConfigMaps, External Secrets Operator, and controlled rollouts vs Spring Cloud Config Server backed by Git.",
                "Risk of a double abstraction layer, extra operational overhead, and legitimate exceptions (multi-cluster, workloads outside K8s)."
            ],
            "interviewer_signal": (
                "Evaluates pragmatic cloud-native thinking: ability to retire legacy Spring Cloud "
                "components when the orchestrator already solves the problem better."
            ),
        },
        {
            "id": "q-046",
            "sol_id": "sol-046",
            "num": "Q46 (5.6):",
            "short_num": "Q46",
            "title": "Distributed Locking and `@Scheduled` Tasks Across Multiple Replicas: ShedLock, Redis, and Fencing Tokens",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A Spring Boot microservice scaled to 4 pods in Kubernetes runs a "
                "`@Scheduled(cron = \"0 0 2 * * *\")` job that generates daily commission "
                "settlements and initiates bank transfers with a payment provider. After scaling "
                "horizontally, the job ran 4 times in parallel, duplicating payouts. Additionally, "
                "another critical flow requires temporary mutual exclusion over a shared resource. "
                "How do you solve `@Scheduled` coordination with ShedLock, and what risks arise "
                "from using Redis/Redisson as a distributed lock without fencing tokens?"
            ),
            "focus_points": [
                "Difference between periodic job coordination (ShedLock over DB/Redis) and strict mutual exclusion for data correctness.",
                "Failures of TTL-based locks under Stop-The-World GC pauses or network partitions.",
                "Using monotonic fencing tokens verified by the target storage and idempotency as defense in depth."
            ],
            "interviewer_signal": (
                "Distinguishes candidates who only know ShedLock annotations from architects who "
                "understand the theoretical limits of Redlock/Redis under JVM pauses and clock skew."
            ),
        },
        {
            "id": "q-047",
            "sol_id": "sol-047",
            "num": "Q47 (5.7):",
            "short_num": "Q47",
            "title": "Idempotent Consumer / Inbox Pattern Against Duplicate Deliveries and Retries",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your Spring Boot subscriptions service consumes `PaymentCaptured` events from "
                "Kafka with At-Least-Once delivery and also receives HTTP webhooks from the "
                "payment processor, which retries on any timeout. During a latency spike, several "
                "events were processed twice, erroneously extending subscription terms and sending "
                "duplicate emails. How do you design an Idempotent Consumer / Inbox Pattern with "
                "ACID guarantees in Spring Boot, and how do you handle retention, concurrency, "
                "and side effects?"
            ),
            "focus_points": [
                "Natural idempotency key or `event_id` persisted with a `UNIQUE` constraint in the same transaction as business state.",
                "Difference between volatile cache deduplication (Redis) vs a `processed_messages` / Inbox table in a relational DB.",
                "Handling race conditions with `INSERT ... ON CONFLICT DO NOTHING` and a date-based partitioning/purging strategy."
            ],
            "interviewer_signal": (
                "Verifies whether the candidate understands that idempotency requires atomicity between "
                "recording the processed message and mutating state, not a race-prone `if (!redis.exists)` check."
            ),
        },
        {
            "id": "q-048",
            "sol_id": "sol-048",
            "num": "Q48 (5.8):",
            "short_num": "Q48",
            "title": "CAP and PACELC Theorems Applied to Real-World Spring Boot Decisions",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "You are designing the multi-AZ cloud architecture of a marketplace with four "
                "Spring Boot subdomains: (1) wallet balance/payments, (2) flash-sale inventory "
                "reservation, (3) product catalog and reviews, and (4) shopping cart sessions. "
                "The CTO demands 'strong consistency, 99.999% availability, and sub-10 ms latency "
                "across all services.' How do you use CAP and PACELC to ground expectations and "
                "choose persistence and replication strategies per subdomain?"
            ),
            "focus_points": [
                "Why CAP only applies during network partitions (P) and why PACELC explains the day-to-day trade-off between Latency (L) and Consistency (C) during normal operation (E).",
                "Classification per subdomain: CP/PC-EC for payments, hybrid reservations for inventory, AP/PA-EL for catalog and cart.",
                "Concrete mechanisms in Spring Boot: read replicas with lag tolerance, quorum/consensus, TTL, and asynchronous reconciliation."
            ],
            "interviewer_signal": (
                "Measures architectural maturity in pushing back on impossible requirements and "
                "translating distributed systems theory into concrete business and storage decisions per bounded context."
            ),
        },
        {
            "id": "q-049",
            "sol_id": "sol-049",
            "num": "Q49 (5.9):",
            "short_num": "Q49",
            "title": "Synchronous vs Asynchronous Communication: Avoiding the Distributed Monolith and Deep Chains",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "While reviewing the distributed trace for `POST /api/v1/orders` in a Spring Boot "
                "architecture, you discover that the Orders service makes a synchronous REST call "
                "to Pricing, which calls Promotions, which calls Customer Tier, and Orders then "
                "synchronously calls Risk, Loyalty, and Notifications (6 chained hops). Each "
                "service has a 99.5% SLA and 180 ms P99, and any coordinated release breaks the "
                "flow. How do you quantify the risk of this topology and refactor toward a "
                "decoupled design?"
            ),
            "focus_points": [
                "Compound serial availability math ($0.995^6 \\approx 97.0\\%$) and tail latency amplification.",
                "Distributed Monolith symptoms: temporal coupling, lockstep deployments, and cascading failures.",
                "Criteria for keeping synchronous calls (queries requiring an immediate response) vs moving to async events or local replication of reference data."
            ],
            "interviewer_signal": (
                "Evaluates whether the architect can use availability and latency math to justify "
                "redesigns and distinguish critical synchronous commands from asynchronous side effects."
            ),
        },
        {
            "id": "q-050",
            "sol_id": "sol-050",
            "num": "Q50 (5.10):",
            "short_num": "Q50",
            "title": "Service Mesh (Istio/Linkerd) vs Application Libraries (Spring Cloud / Resilience4j)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "The platform team just rolled out Istio across the Kubernetes clusters running "
                "40 microservices (30 in Spring Boot and 10 in Go/Python) and proposes removing "
                "Resilience4j and all retry, timeout, and circuit-breaker logic from Spring Boot "
                "code to delegate it to the Envoy sidecar proxy. Which responsibilities should be "
                "delegated to the Service Mesh, which must remain in Spring Boot, and what hazards "
                "emerge if both layers are configured simultaneously?"
            ),
            "focus_points": [
                "What the Service Mesh solves best in polyglot environments: automatic mTLS, L4/L7 traffic control (canary/mirroring), baseline telemetry, and network policies.",
                "What requires application context in Spring Boot: business fallbacks, thread/pool bulkheads, retries strictly on idempotent operations, and use-case-specific timeouts.",
                "Risk of retry storms when stacking Resilience4j + Istio retries, plus sidecar memory/latency overhead (or ambient mode)."
            ],
            "interviewer_signal": (
                "Identifies an architect with real Kubernetes + Spring Boot operational experience "
                "who avoids duplicating resilience policies and understands the boundary between network and domain semantics."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-041",
            "q_id": "q-041",
            "num": "S41 (5.1):",
            "short_num": "S41",
            "title": "Database-per-Service and Aggregated Queries Without a Shared Database",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> A shared database with cross-schema SQL views destroys
the core pillar of microservices: independent evolution and deployment. Any schema migration in
<em>Customers</em> or <em>Inventory</em> silently breaks queries in <em>Orders</em>, creates
lock/IOPS contention across bounded contexts, and removes the freedom to pick the optimal storage
engine per domain. To serve aggregated queries while preserving <strong>Database-per-Service</strong>,
there are three primary patterns:</p>

<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Mechanism</th>
      <th>When to Choose It</th>
      <th>Primary Limitation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>API Composition</strong></td>
      <td>An aggregator/BFF queries services in parallel over HTTP/gRPC and joins in memory.</td>
      <td>Point lookups by ID, low volume, real-time data requirements.</td>
      <td>Poor distributed pagination/sorting and latency = <code>max(T_i)</code>.</td>
    </tr>
    <tr>
      <td><strong>CQRS Read Model</strong></td>
      <td>A query service consumes domain events and maintains a materialized view (PostgreSQL/OpenSearch).</td>
      <td>Complex filters, full-text search, pagination, and &lt; 200 ms SLA.</td>
      <td>Eventual consistency and the cost of maintaining/rebuilding projections.</td>
    </tr>
    <tr>
      <td><strong>Selective Replication</strong></td>
      <td>A service stores a minimal local cache/copy of foreign attributes (e.g., <code>customer_name</code>).</td>
      <td>Stable reference data needed to operate without synchronous calls.</td>
      <td>Risk of staleness if synchronization events fail.</td>
    </tr>
  </tbody>
</table>

<p>For the scenario's admin dashboard (multi-domain filters, pagination, and &lt; 200 ms),
<strong>API Composition does not scale</strong> because filtering by <em>customer name</em> and
<em>low-stock SKU</em> would force pulling thousands of rows into memory. The recommended solution
is an <strong>Order Query (CQRS)</strong> service owning its own materialized view fed by domain
events:</p>

<pre><code>[Orders DB] ---(OrderCreated)---&gt; [Kafka] ---+
[Customers] ---(CustomerUpdated)-&gt; [Kafka] ---+-&gt; [Order-Query Service]
[Inventory] ---(StockChanged)----&gt; [Kafka] ---+         |
[Payments]  ---(PaymentSettled)--&gt; [Kafka] ---+         v
                                              [Read Model DB / OpenSearch]
                                                        ^
                                      GET /admin/orders | (&lt; 50 ms, paginated)
                                                        |
                                                 [Admin Portal]</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Start with <strong>API Composition</strong> when volume is low and access is by primary key
  (<code>GET /orders/{id}</code>). Move to a <strong>CQRS Materialized View</strong> only when you
  need cross-domain filtering, aggregations, or decoupling read spikes from the transactional model;
  always design a <em>replay/backfill</em> mechanism to rebuild the projection when requirements
  evolve.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Accepting "a single shared schema just for reads" without decoupled replication, or proposing
  in-memory pagination by fetching every page from three REST microservices on each request.
</div>
""",
        },
        {
            "id": "sol-042",
            "q_id": "q-042",
            "num": "S42 (5.2):",
            "short_num": "S42",
            "title": "Distributed Transactions: Why to Avoid 2PC (XA) and How to Design the Saga Pattern",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In microservices, <strong>2PC / XA</strong> is ruled out
because it violates the scalability and resilience of modern distributed systems: it holds database
<em>locks</em> open across multiple network round-trips (collapsing throughput), turns the
transaction coordinator into a blocking single point of failure (leaving transactions
<em>in-doubt</em>), and lacks native support across most NoSQL engines, message brokers, and
third-party SaaS APIs (such as payment gateways).</p>

<p>The standard replacement is the <strong>Saga pattern</strong>: a sequence of local ACID
transactions where each step publishes an event or command and, upon a downstream failure, executes
semantic <strong>compensating actions</strong> (for example, issuing a refund or releasing an
inventory hold). For a 4-service flow with high financial impact (Order, Payment, Inventory,
Shipping), choose an <strong>Orchestration Saga</strong> over Choreography:</p>

<ul>
  <li><strong>Choreography:</strong> Each service reacts to the previous service's events. Good for
  2–3 step flows; with 4+ steps it breeds cyclic dependencies that are hard to debug and lacks
  central visibility into order state.</li>
  <li><strong>Orchestration:</strong> An <code>OrderSagaOrchestrator</code> (a DB-persisted state
  machine or durable workflow engine like Temporal/Camunda) sends commands, enforces timeouts, and
  triggers compensations in reverse order.</li>
  <li><strong>Isolation countermeasures (ACD without I):</strong> Because Sagas expose intermediate
  states, apply semantic locks (<code>status = APPROVAL_PENDING</code>), commutative steps, and step
  ordering around a <em>pivot transaction</em> (the charge or final confirmation that decides
  success vs compensation).</li>
</ul>

<pre><code>// Persisted Saga state in Spring Boot + Java 21
public sealed interface SagaStep permits ReserveStock, ChargePayment,
    CreateShipment, CompensateStock, RefundPayment {}

@Transactional
public void onStockReservationFailed(String sagaId, String reason) {
  SagaInstance saga = sagaRepo.findByIdForUpdate(sagaId).orElseThrow();
  if (saga.status() == SagaStatus.COMPENSATING) return; // Idempotent
  saga.transitionTo(SagaStatus.COMPENSATING);
  outbox.saveCommand("payment.commands",
      new RefundPaymentCommand(saga.orderId(), saga.paymentId(), reason));
  outbox.saveCommand("order.commands",
      new CancelOrderCommand(saga.orderId(), reason));
}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Order Saga steps so the most expensive or irreversible operation sits at the end as the
  <em>pivot</em> (e.g., reserve inventory before capturing payment, using pre-authorization). Every
  compensating action must be <strong>idempotent and retriable</strong> until it succeeds.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Treating a compensation like an invisible SQL <code>ROLLBACK</code>: once an email is sent or a
  payment is captured, you cannot "undo" the past; you must explicitly model the compensating
  business action (refund, credit memo, cancellation notification).
</div>
""",
        },
        {
            "id": "sol-043",
            "q_id": "q-043",
            "num": "S43 (5.3):",
            "short_num": "S43",
            "title": "The Dual-Write Problem and Its Solution with Transactional Outbox (Polling vs CDC)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Calling <code>repository.save(invoice)</code> and
<code>kafkaTemplate.send(...)</code> inside the same <code>@Transactional</code> method suffers from
the <strong>Dual-Write problem</strong> because PostgreSQL and Kafka do not share an atomic
transaction. Two classic failure modes occur: (1) the Kafka publish happens before the final
<code>COMMIT</code> and the DB fails on a constraint/deadlock, leaving a phantom event published; or
(2) the DB commits, but the JVM crashes or Kafka times out, losing the event forever. Even
<code>@TransactionalEventListener(AFTER_COMMIT)</code> does not solve this: if the pod dies right
after the DB commit, the in-memory event disappears.</p>

<p>The definitive solution is the <strong>Transactional Outbox</strong> pattern: within the same
PostgreSQL ACID transaction, you insert both the business entity and a row in an
<code>outbox_events</code> table. An asynchronous relay then guarantees
<strong>At-Least-Once</strong> delivery to Kafka:</p>

<pre><code>@Transactional
public Invoice issueInvoice(CreateInvoiceCmd cmd) {
  Invoice invoice = invoiceRepo.save(Invoice.create(cmd));
  OutboxEvent event = OutboxEvent.of(
      "Invoice", invoice.getId().toString(),
      "InvoiceIssued", objectMapper.writeValueAsString(invoice));
  outboxRepo.save(event); // Same ACID transaction as Invoice
  return invoice;
}
// Safe Polling Publisher across multiple replicas (PostgreSQL):
// SELECT * FROM outbox_events WHERE status = 'PENDING'
// ORDER BY created_at LIMIT 100 FOR UPDATE SKIP LOCKED;</code></pre>

<table>
  <thead>
    <tr>
      <th>Relay Strategy</th>
      <th>Pros</th>
      <th>Cons</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Polling Publisher</strong> (<code>SKIP LOCKED</code>)</td>
      <td>No extra infrastructure; easy to deploy in Spring Boot and straightforward to monitor.</td>
      <td>Latency bounded by polling interval; adds read/write load to the DB at high volume.</td>
    </tr>
    <tr>
      <td><strong>CDC with Debezium</strong> (WAL / binlog)</td>
      <td>Sub-second latency, minimal DB impact, preserves commit order, and scales to millions of events.</td>
      <td>Requires operating Kafka Connect + Debezium, managing replication slots, and monitoring WAL growth.</td>
    </tr>
  </tbody>
</table>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Start with a <strong>Polling Publisher</strong> (<code>FOR UPDATE SKIP LOCKED</code>) if you handle
  tens to a few hundred events/second and do not already run Kafka Connect in production. Adopt
  <strong>Debezium Outbox Event Router</strong> when you need low latency, high throughput, or a
  uniform standard across dozens of microservices. In both cases, consumers must be idempotent
  (At-Least-Once delivery).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing <code>@TransactionalEventListener(phase = AFTER_COMMIT)</code> as a fix for Dual-Write.
  It only prevents publishing on rollback; it cannot prevent losing the event if the instance
  crashes or the broker is unreachable after the commit.
</div>
""",
        },
        {
            "id": "sol-044",
            "q_id": "q-044",
            "num": "S44 (5.4):",
            "short_num": "S44",
            "title": "API Gateway (Spring Cloud Gateway) vs Backend for Frontend (BFF) and Their Boundaries",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The <strong>API Gateway</strong> (such as Netty/WebFlux-based
Spring Cloud Gateway) must remain a thin, domain-agnostic edge component (<em>dumb pipes, smart
endpoints</em>). Putting discount rules, mobile-screen-specific transformations, and 5-service
orchestration inside Gateway filters recreates the <strong>monolithic ESB</strong> antipattern:
every team contends to modify and deploy the same single point of failure, debugging becomes
painful, and a bug in mobile logic can take down web and operations traffic.</p>

<ul>
  <li><strong>Valid API Gateway responsibilities:</strong> TLS termination, L7 routing, OAuth2/JWT
  token validation (<em>Auth Offload</em>), distributed rate limiting (Redis), CORS, security
  headers, Correlation ID / trace injection, and edge metrics.</li>
  <li><strong>BFF (Backend for Frontend) responsibilities:</strong> A dedicated service per client
  experience (<code>mobile-bff</code>, <code>web-bff</code>, <code>ops-bff</code>), owned by the
  channel team, responsible for composing responses, trimming payloads for mobile networks, and
  managing secure sessions (e.g., OAuth2 Token Handler / HttpOnly cookies for SPAs).</li>
  <li><strong>Domain microservice responsibilities:</strong> Channel-specific discount rules belong
  in the <em>Pricing/Promotions</em> service—never in the Gateway or the BFF.</li>
</ul>

<pre><code>[iOS/Android] -&gt; [API Gateway] -&gt; [Mobile BFF] --+
[Web SPA]     -&gt; [TLS, JWT,   ] -&gt; [Web BFF]    --+--&gt; [Domain Services]
[Ops Portal]  -&gt; [RateLimit   ] -&gt; [Ops BFF]    --+    (Orders, Pricing)</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Do not create a BFF by default if all clients consume the exact same REST/JSON contracts.
  Introduce separate BFFs when payload requirements, release cadences (slow mobile versioning), or
  authentication models (browser BFF cookies vs native bearer tokens) diverge.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Making blocking JDBC/RestTemplate calls inside custom Spring Cloud Gateway filters (blocking the
  Netty event loop) or coupling pricing business rules inside a <code>GlobalFilter</code>.
</div>
""",
        },
        {
            "id": "sol-045",
            "q_id": "q-045",
            "num": "S45 (5.5):",
            "short_num": "S45",
            "title": "Service Discovery and Distributed Configuration: Native Kubernetes vs Spring Cloud",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In a standard Kubernetes cluster, deploying
<strong>Spring Cloud Netflix Eureka</strong> is redundant and counterproductive. Kubernetes already
provides native service discovery via <code>Service</code> objects + <strong>CoreDNS</strong>,
health checks (<code>readinessProbe</code>/<code>livenessProbe</code>), and L4 load balancing
(<code>kube-proxy</code>/IPVS/eBPF) or L7 routing via Ingress/Gateway API or a Service Mesh.
Keeping Eureka introduces a second source of truth, extra staleness from registry caches (up to
90 s of dead endpoints), and additional JVM infrastructure to operate.</p>

<table>
  <thead>
    <tr>
      <th>Capability</th>
      <th>Legacy Approach (VMs)</th>
      <th>Cloud-Native Approach (Kubernetes)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Service Discovery</strong></td>
      <td>Eureka Server + client</td>
      <td>Kubernetes <code>Service</code> + DNS (<code>http://orders.sales.svc.cluster.local</code>).</td>
    </tr>
    <tr>
      <td><strong>Configuration</strong></td>
      <td>Spring Cloud Config Server</td>
      <td><code>ConfigMap</code> mounted as files + Spring Boot <code>spring.config.import</code>.</td>
    </tr>
    <tr>
      <td><strong>Secrets</strong></td>
      <td>Encrypted Config Server</td>
      <td>External Secrets Operator / Vault CSI synced with AWS/GCP Secret Manager.</td>
    </tr>
    <tr>
      <td><strong>Config Reload</strong></td>
      <td>Spring Cloud Bus + <code>@RefreshScope</code></td>
      <td>Immutable rolling update (GitOps / ArgoCD + Reloader) for full traceability.</td>
    </tr>
  </tbody>
</table>

<pre><code># application.yaml in Spring Boot 3.3+ on K8s (no Eureka or Config Server)
spring:
  application:
    name: order-service
  config:
    import:
      - "optional:configtree:/etc/config/"
      - "optional:configtree:/etc/secrets/"
clients:
  inventory:
    base-url: ${INVENTORY_BASE_URL:http://inventory-service:8080}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  <strong>When should you still keep Spring Cloud Config Server or Discovery?</strong> In hybrid
  architectures (microservices spanning on-premise VMs and Kubernetes), when serving Git-versioned
  dynamic config to non-containerized apps, or when performing advanced <em>client-side load
  balancing</em> without a Service Mesh over <em>headless</em> services (gRPC). For 100% K8s,
  prefer immutable deployments with ConfigMaps + External Secrets.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Overusing <code>@RefreshScope</code> in Kubernetes instead of GitOps-controlled rolling restarts:
  mutating configuration live without restarting pods causes inconsistent state across replicas and
  breaks deterministic rollbacks.
</div>
""",
        },
        {
            "id": "sol-046",
            "q_id": "q-046",
            "num": "S46 (5.6):",
            "short_num": "S46",
            "title": "Distributed Locking and `@Scheduled` Tasks Across Multiple Replicas: ShedLock, Redis, and Fencing Tokens",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Annotating a method with <code>@Scheduled</code> in a
replicated microservice causes every replica to fire the task simultaneously. To coordinate
periodic jobs without heavy infrastructure, <strong>ShedLock</strong> (backed by PostgreSQL or
Redis) ensures only one replica acquires the lock record per execution window—or you can offload
scheduling entirely to a <strong>Kubernetes CronJob</strong>.</p>

<pre><code>@Scheduled(cron = "0 0 2 * * *")
@SchedulerLock(name = "dailySettlementJob",
    lockAtLeastFor = "PT2M", lockAtMostFor = "PT25M")
public void runDailySettlement() {
  // Enforce batch sizing and idempotency per (merchantId, settlementDate)
  settlementService.processPendingBatches(LocalDate.now());
}</code></pre>

<p>However, you must distinguish between <strong>efficiency locks</strong> (avoiding duplicate
work) and <strong>correctness locks</strong> (preventing duplicate bank transfers). A TTL-based
distributed lock (Redis/Redisson or even ShedLock) <strong>does not guarantee absolute mutual
exclusion</strong>: if Pod A acquires the lock, hits a 30 s <em>Stop-The-World</em> GC pause, the
TTL expires and Pod B acquires the lock; upon waking, Pod A still believes it holds the lock and
both pods initiate concurrent transfers.</p>

<ul>
  <li><strong>Fencing Tokens:</strong> The lock service (e.g., ZooKeeper, etcd, or a SQL sequence)
  issues a strictly increasing numeric token (<code>token = 34</code>). The target storage rejects
  any write carrying a token lower than the last seen value (<code>33 &lt; 34</code>).</li>
  <li><strong>Destination idempotency (primary defense):</strong> For bank settlements, generate a
  deterministic <code>Idempotency-Key</code> (e.g., <code>settlement-2026-05-12-m42</code>)
  persisted in the DB with a <code>UNIQUE</code> constraint and sent in the HTTP header to the bank.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Use <strong>ShedLock on your existing database</strong> to avoid introducing Redis solely for
  cron jobs, always setting <code>lockAtMostFor</code> longer than the real worst-case runtime and
  <code>lockAtLeastFor</code> long enough to absorb clock skew across nodes. For heavy or
  long-running batch jobs, prefer a <strong>Kubernetes CronJob</strong> decoupled from API pods.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Claiming that Redisson/Redlock makes duplicate financial execution impossible without idempotency
  or fencing tokens, or relying on an infinite renewal watchdog without accounting for network
  partitions and JVM pauses.
</div>
""",
        },
        {
            "id": "sol-047",
            "q_id": "q-047",
            "num": "S47 (5.7):",
            "short_num": "S47",
            "title": "Idempotent Consumer / Inbox Pattern Against Duplicate Deliveries and Retries",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In distributed systems with <em>At-Least-Once</em>
delivery (Kafka, RabbitMQ, HTTP webhooks), duplicates are inevitable. Real protection requires the
<strong>Idempotent Consumer / Inbox</strong> pattern: recording the unique event identifier
(<code>event_id</code> or natural business key) within the <strong>same local ACID
transaction</strong> that updates domain state.</p>

<p>Never rely on a <em>check-then-act</em> pattern in Redis (<code>if (!redis.exists)</code>) or a
non-locking <code>SELECT</code>: two concurrent threads or a crash between updating the DB and
writing to Redis will break idempotency. The robust PostgreSQL implementation leverages a
<code>UNIQUE</code> constraint and <code>ON CONFLICT DO NOTHING</code>:</p>

<pre><code>@Service
public class PaymentCapturedHandler {
  @Transactional
  public void handle(PaymentCapturedEvent evt) {
    // Atomic insert: returns 0 if another thread/delivery already processed eventId
    int inserted = processedMsgRepo.insertIfAbsent(
        evt.eventId(), "PaymentCaptured", Instant.now());
    if (inserted == 0) {
      log.info("Duplicate event ignored: {}", evt.eventId());
      return;
    }
    subscriptionRepo.extendPeriod(evt.subscriptionId(), evt.months());
    // External side effects (email) go to Outbox in the same transaction
    outboxRepo.enqueueEmail(evt.subscriptionId(), evt.eventId());
  }
}</code></pre>

<ul>
  <li><strong>Full Inbox variant:</strong> If the webhook or consumer must return quickly (200 OK)
  and process asynchronously, persist the raw payload in an <code>inbox_messages</code> table (with
  <code>UNIQUE(event_id)</code>) and let a transactional worker mark it <code>PROCESSED</code>
  while applying the state change.</li>
  <li><strong>Retention management:</strong> Partition <code>processed_messages</code> by month or
  day (<code>RANGE (processed_at)</code>) and run <code>DROP PARTITION</code> past the broker's
  maximum retention/retry window (e.g., 14–30 days) so index growth does not degrade writes.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  When the producer cannot guarantee a stable <code>event_id</code> across retries, derive a
  <strong>domain idempotency key</strong> (e.g., <code>provider_charge_id</code>) or enforce strict
  state machines (<code>WHERE status = 'PENDING'</code>) so the transition is naturally idempotent.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Calling an external email provider or REST API directly inside the <code>@Transactional</code>
  method after inserting into <code>processed_messages</code>: if the email sends but the
  transaction fails on commit, the retry will send a duplicate email. Side effects must go through
  an Outbox or be idempotent themselves.
</div>
""",
        },
        {
            "id": "sol-048",
            "q_id": "q-048",
            "num": "S48 (5.8):",
            "short_num": "S48",
            "title": "CAP and PACELC Theorems Applied to Real-World Spring Boot Decisions",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The CTO's demand for "strong consistency, 99.999%
availability, and &lt; 10 ms latency across all multi-AZ services" is physically impossible. Under
<strong>CAP</strong>, when a network partition (<strong>P</strong>) occurs between zones, you must
sacrifice either linearizable consistency (<strong>C</strong>) or availability (<strong>A</strong>).
In day-to-day engineering, however, <strong>PACELC</strong> is even more useful: <em>if there is a
partition (P), you choose A or C; else (E), during normal operation with no failures, you still
must choose between <strong>Latency (L)</strong> and <strong>Consistency (C)</strong></em>, because
synchronous cross-AZ replication adds unavoidable network RTT.</p>

<table>
  <thead>
    <tr>
      <th>Subdomain</th>
      <th>PACELC Profile</th>
      <th>Spring Boot &amp; Data Design</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Wallet / Payments</strong></td>
      <td><strong>PC / EC</strong> (CP)</td>
      <td>Synchronous PostgreSQL / Spanner, <code>SERIALIZABLE</code> or pessimistic locking, no stale reads. Better to reject (503) than allow double spend.</td>
    </tr>
    <tr>
      <td><strong>2. Flash Inventory</strong></td>
      <td><strong>PC / EL</strong> hybrid</td>
      <td>Atomic holds on hot partitions (Redis Lua / partitioned counters) with DB reconciliation; accepts controlled 0.1% oversell or strict per-SKU reservation.</td>
    </tr>
    <tr>
      <td><strong>3. Catalog / Reviews</strong></td>
      <td><strong>PA / EL</strong> (AP)</td>
      <td>Local Caffeine cache + Redis + async read replicas / OpenSearch. Sub-10 ms latency tolerating seconds of lag.</td>
    </tr>
    <tr>
      <td><strong>4. Cart / Sessions</strong></td>
      <td><strong>PA / EL</strong> (AP)</td>
      <td>Multi-AZ Redis Cluster / DynamoDB with conflict resolution (CRDT / LWW). Prioritizes never blocking checkout conversion.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Consistency routing per use case in Spring Boot
@Transactional(readOnly = true) // Routed to Read Replica (EL: low latency)
public ProductView getCatalogItem(String sku) { ... }

@Transactional(isolation = Isolation.REPEATABLE_READ) // Routed to Primary (EC)
public WalletReceipt debitWallet(UUID walletId, Money amount) { ... }</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Never apply a single CAP/PACELC profile across the entire company. Segregate by <strong>Bounded
  Context</strong> and even by operation (balance writes on synchronous Primary; transaction
  history on an async replica or cache with <em>read-your-own-writes</em> via a session token).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Saying "our database is CA because partitions do not happen in AWS." In distributed systems, the
  network can always partition (AZ outage, congestion, GC pause): CA does not exist in a real
  distributed cluster.
</div>
""",
        },
        {
            "id": "sol-049",
            "q_id": "q-049",
            "num": "S49 (5.9):",
            "short_num": "S49",
            "title": "Synchronous vs Asynchronous Communication: Avoiding the Distributed Monolith and Deep Chains",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Chaining 6 synchronous REST calls in a critical flow is
the textbook symptom of a <strong>Distributed Monolith</strong>: you inherit all the network
complexity of microservices while keeping the temporal coupling of a monolith. Serial systems math
shows why this topology collapses in production:</p>

<ul>
  <li><strong>Availability multiplication:</strong> With 6 independent services at 99.5% in series,
  effective availability drops to <code>0.995^6 = 97.04%</code> (over 21 hours of downtime per
  month vs 3.6 hours for a single service).</li>
  <li><strong>Tail latency amplification:</strong> If each hop has a 1% chance of taking &gt; 180 ms
  (P99), across 6 sequential calls the probability of hitting at least one slow hop rises to
  <code>1 - 0.99^6 = 5.85%</code>, and latencies add up.</li>
  <li><strong>Cascading failure:</strong> A latency spike in <em>Customer Tier</em> exhausts the
  thread pools of <em>Promotions</em>, <em>Pricing</em>, and ultimately <em>Orders</em>.</li>
</ul>

<pre><code>BEFORE (Fragile sync chain, 6 hops, 97.0% availability):
Orders -&gt; Pricing -&gt; Promotions -&gt; CustomerTier
   +--&gt; Risk -&gt; Loyalty -&gt; Notifications

AFTER (Minimal sync boundary + async events):
POST /orders -&gt; [Orders] --(sync only if blocking checkout)--&gt; [Risk]
                   | (Outbox -&gt; OrderPlaced)
                   +--&gt; Kafka --&gt; [Loyalty]       (async)
                              --&gt; [Notifications] (async)
* Pricing uses a local cached replica of Promotions/CustomerTier (ECST).</code></pre>

<p><strong>Refactoring criteria:</strong></p>
<ul>
  <li><strong>Keep synchronous:</strong> Only validations the user must know before receiving a
  response (e.g., blocking fraud check or immediate reservation), capping depth at 1–2 hops with
  strict timeouts and circuit breakers.</li>
  <li><strong>Move to asynchronous (events):</strong> Non-blocking side effects (<em>Loyalty</em>,
  <em>Notifications</em>, analytics, downstream billing).</li>
  <li><strong>Replicate reference data:</strong> <em>Pricing</em> subscribes to promotion and
  customer-tier change events into a local cache/DB, eliminating 2 synchronous hops from the
  critical path.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  If two services are always deployed together and call each other synchronously on every operation,
  question the service boundary: merging them into a single cohesive service (or module inside a
  modular monolith) often yields higher reliability than forcing artificial asynchrony.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing "make everything asynchronous with Kafka" even for simple queries where the client needs
  immediate confirmation (creating needlessly complex request-reply over Kafka), or ignoring
  cumulative timeout budgets (deadline propagation).
</div>
""",
        },
        {
            "id": "sol-050",
            "q_id": "q-050",
            "num": "S50 (5.10):",
            "short_num": "S50",
            "title": "Service Mesh (Istio/Linkerd) vs Application Libraries (Spring Cloud / Resilience4j)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Stripping Resilience4j completely when adopting Istio is
a common architectural mistake. A <strong>Service Mesh</strong> operates at the network layer
(L4/L7) with zero awareness of business domain semantics or internal JVM state, whereas libraries
inside Spring Boot govern business degradation and internal application resources. In a polyglot
ecosystem (Spring Boot + Go + Python), the right division of responsibilities is:</p>

<table>
  <thead>
    <tr>
      <th>Capability</th>
      <th>Best Owner</th>
      <th>Technical Justification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>mTLS, SPIFFE identity, L7 authz</strong></td>
      <td>Service Mesh</td>
      <td>Automatic certificate rotation and uniform zero-trust policy across Java, Go, and Python.</td>
    </tr>
    <tr>
      <td><strong>Canary, traffic mirroring, L7 LB</strong></td>
      <td>Service Mesh</td>
      <td>Declarative control in Kubernetes without recompiling services.</td>
    </tr>
    <tr>
      <td><strong>Business fallbacks / caching</strong></td>
      <td>Spring Boot (Resilience4j)</td>
      <td>Envoy can only return an HTTP error; only the app knows how to serve a cached price or graceful degradation.</td>
    </tr>
    <tr>
      <td><strong>Per-endpoint Bulkhead / Rate Limit</strong></td>
      <td>Spring Boot (Resilience4j)</td>
      <td>Protects internal JVM thread and JDBC connection pools per use case.</td>
    </tr>
    <tr>
      <td><strong>Retries and Timeouts</strong></td>
      <td><strong>Single layer</strong> (coordinated)</td>
      <td>The app knows which <code>POST</code> is idempotent; the mesh should only retry connection failures (<code>connect-failure</code>) or safe methods.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Retry Storm hazard if both layers are stacked:
// App (Resilience4j: 3 attempts) x Mesh (Istio: 3 attempts) = 9 attempts
// Across a 3-service chain: 9^3 = 729 requests per initial failure!

// Healthy strategy:
// 1) Istio: retryOn: "connect-failure,refused-stream,reset" (network errors)
// 2) Spring Boot: Resilience4j for fallbacks, bulkheads, and idempotent retries
//    with timeout_app &lt; timeout_mesh (avoids abrupt cutoffs without fallback).</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Also weigh the operational and resource cost of a Service Mesh (Envoy sidecars consume CPU and
  memory and add 1–3 ms per hop, though modes like <em>Istio Ambient</em> reduce overhead). If your
  org runs a small all-Spring-Boot fleet, you may not need a full Mesh; with 40+ polyglot services
  requiring strict mTLS and canary rollouts, the Mesh shines by owning the network while Spring Boot
  keeps domain degradation logic.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Enabling automatic Istio retries on <code>POST /payments</code> requests without verifying
  idempotency, or setting shorter timeouts in the Envoy proxy than in the Spring Boot client,
  preventing business fallbacks from ever executing.
</div>
""",
        },
    ],
}

MODULE_EVENT_DRIVEN = {
    "id": "event-driven-messaging",
    "num": "6",
    "name": "Event-Driven Architecture and Messaging (Kafka / RabbitMQ)",
    "tag": "Q51–Q60 · EDA & Messaging",
    "description": (
        "Go deep into event-driven architectures with Apache Kafka, RabbitMQ, and "
        "Spring Cloud Stream: delivery semantics, key-based ordering, poison pill "
        "handling, and safe schema evolution. Learn to design high-volume systems while "
        "controlling consumer lag, backpressure, Event Sourcing, and large payloads."
    ),
    "questions": [
        {
            "id": "q-051",
            "sol_id": "sol-051",
            "num": "Q51 (6.1):",
            "short_num": "Q51",
            "title": "Apache Kafka vs RabbitMQ: Internal Architecture and Selection Criteria",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Your company is kicking off two new Spring Boot projects: (A) a telemetry and "
                "financial audit platform processing 40,000 events/second with multiple "
                "independent consumers and a requirement to replay the last 7 days; and (B) a "
                "task queue for generating PDF invoices and sending notifications with complex "
                "priority routing and immediate deletion after ACK. Why do Kafka and RabbitMQ "
                "represent different paradigms, and which would you assign to each project?"
            ),
            "focus_points": [
                "Architectural difference: pull-based distributed commit log (dumb broker / smart consumer) in Kafka vs push-based queues with AMQP exchanges (smart broker / dumb consumer) in RabbitMQ.",
                "Retention, event replay, and fan-out via Consumer Groups vs dynamic routing, priority queues, and per-message ACK.",
                "Operational cost and the risk of forcing a single broker for every workload without evaluating the messaging pattern."
            ],
            "interviewer_signal": (
                "Evaluates whether the candidate selects a broker based on consumption semantics, "
                "retention, and routing rather than hype ('put everything on Kafka')."
            ),
        },
        {
            "id": "q-052",
            "sol_id": "sol-052",
            "num": "Q52 (6.2):",
            "short_num": "Q52",
            "title": "Delivery Semantics in Spring Kafka: At-Most-Once, At-Least-Once, and the Myth of EOS with an External DB",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "A Spring Kafka team configures `enable.idempotence=true`, `transactional.id`, and "
                "`isolation.level=read_committed`, claiming their payments microservice now has "
                "end-to-end Exactly-Once Semantics (EOS) when reading from Kafka, updating "
                "PostgreSQL, and publishing another event to Kafka. What does Kafka EOS actually "
                "guarantee, where does that illusion break when PostgreSQL is involved, and how "
                "do you achieve effectively-once processing in production?"
            ),
            "focus_points": [
                "Configuration and trade-offs of At-Most-Once vs At-Least-Once vs Kafka EOS (`read-process-write` Kafka-to-Kafka).",
                "Why Kafka Transactions do not span an external database (PostgreSQL) and what happens if the offset commit fails after the SQL commit.",
                "Combining At-Least-Once + Idempotent Consumer (Inbox) + Transactional Outbox to achieve end-to-end effectively-once semantics."
            ],
            "interviewer_signal": (
                "A Staff-level filter question: separates someone repeating Kafka EOS marketing "
                "from an engineer who understands the limits of distributed transactions with external stores."
            ),
        },
        {
            "id": "q-053",
            "sol_id": "sol-053",
            "num": "Q53 (6.3):",
            "short_num": "Q53",
            "title": "Partitioning, `message key`, Ordering Guarantees, and Consumer Group Rebalances",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A Spring Kafka consumer processes order lifecycle events (`OrderCreated`, "
                "`OrderPaid`, `OrderCancelled`). After scaling the topic to 12 partitions and "
                "deploying 6 service replicas, production sees `OrderCancelled` processed before "
                "`OrderCreated`, along with 20-second processing pauses every time Kubernetes "
                "performs a rolling restart. How do you guarantee strict per-entity ordering, "
                "size partitions/instances properly, and minimize rebalance disruption?"
            ),
            "focus_points": [
                "Ordering is guaranteed only within a single partition: choosing the right `message key` (e.g., `orderId`) and preventing hot partitions.",
                "Relationship between partition count, Spring Kafka `concurrency`, and maximum active replicas in a Consumer Group.",
                "`CooperativeStickyAssignor` rebalancing, static group membership (`group.instance.id`), and the hazard of changing partition counts on keyed topics."
            ],
            "interviewer_signal": (
                "Tests practical mastery of Kafka partitioning, consumer scaling in Spring Boot, "
                "and modern rebalance tuning without stop-the-world Consumer Group pauses."
            ),
        },
        {
            "id": "q-054",
            "sol_id": "sol-054",
            "num": "Q54 (6.4):",
            "short_num": "Q54",
            "title": "Poison Pills and Error Handling in Spring Kafka: Blocking Retries vs `@RetryableTopic` and DLT",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A producer sent one malformed JSON event and another with an unexpected null "
                "field to a critical Spring Kafka topic. The consumer entered an infinite retry "
                "loop on that single message (Poison Pill), blocking the entire partition and "
                "spiking Consumer Lag for thousands of legitimate customers. How do you separate "
                "transient from permanent errors, when do you use blocking retries vs "
                "`@RetryableTopic` (Non-Blocking Retries), and how do you design the Dead Letter "
                "Topic (DLT) for safe reprocessing?"
            ),
            "focus_points": [
                "Handling deserialization errors (`ErrorHandlingDeserializer`) vs transient exceptions (network/503) and non-recoverable errors (validation/business).",
                "Core trade-off: blocking `DefaultErrorHandler` preserves strict order but stalls the partition; `@RetryableTopic` avoids stalling but can alter relative order.",
                "Observability, diagnostic metadata in DLT headers, and a controlled replay workflow after deploying the fix."
            ],
            "interviewer_signal": (
                "Evaluates whether the architect knows `ErrorHandlingDeserializer`, understands "
                "`@RetryableTopic`'s impact on ordering, and designs real operational processes for DLTs."
            ),
        },
        {
            "id": "q-055",
            "sol_id": "sol-055",
            "num": "Q55 (6.5):",
            "short_num": "Q55",
            "title": "Event Contract Evolution: Schema Registry and Compatibility Modes",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "In an EDA platform with 15 Spring Kafka producer and consumer microservices, "
                "one team renamed `totalAmount` to `grossAmount` in the `OrderCreated` JSON "
                "event and broke three downstream consumers in production. Leadership decides to "
                "adopt a Schema Registry with Avro or Protobuf. How do `BACKWARD`, `FORWARD`, and "
                "`FULL` compatibility modes work, what deployment order does each require, and "
                "how do you handle an unavoidable breaking change without halting the platform?"
            ),
            "focus_points": [
                "Schema Registry benefits (Avro/Protobuf/JSON Schema): publish-time validation, smaller payloads, and CI/CD governance.",
                "Concrete rules for `BACKWARD`, `FORWARD`, and `FULL` (plus `*_TRANSITIVE` variants) alongside safe producer/consumer deployment order.",
                "Expand-and-Contract strategy or versioned topics when a breaking change is unavoidable."
            ],
            "interviewer_signal": (
                "Measures whether the candidate knows the exact relationship between registry "
                "compatibility mode and production deployment order (consumers first vs producers first)."
            ),
        },
        {
            "id": "q-056",
            "sol_id": "sol-056",
            "num": "Q56 (6.6):",
            "short_num": "Q56",
            "title": "Event Types in EDA: Event Notification vs ECST vs Domain Event",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "While defining `Customer` domain events in Kafka, two architects disagree: one "
                "wants to publish only `{ \"customerId\": \"123\", \"type\": \"UPDATED\" }` to "
                "keep messages tiny; the other wants to embed the entire customer profile "
                "(addresses, tax details, preferences, and status) in every event so nobody has "
                "to call the `Customer` service. How do you analyze Event Notification, "
                "Event-Carried State Transfer (ECST), and Domain Event under Martin Fowler's "
                "taxonomy, and what criteria do you apply?"
            ),
            "focus_points": [
                "Event Notification: low data coupling, but triggers synchronous callback storms (chatty callbacks / thundering herd) and availability coupling.",
                "ECST (Event-Carried State Transfer): maximum consumer autonomy with a local replica, at the cost of larger payloads, duplicated PII, and eventual consistency.",
                "Domain Event: expresses business intent and a semantic fact (`CustomerAddressChanged`), avoiding generic CRUD events (`CustomerUpdated`)."
            ],
            "interviewer_signal": (
                "Looks for the ability to balance temporal coupling, privacy/PII, data volume, "
                "and domain semantics when designing event contracts."
            ),
        },
        {
            "id": "q-057",
            "sol_id": "sol-057",
            "num": "Q57 (6.7):",
            "short_num": "Q57",
            "title": "Event Sourcing + CQRS: When It Delivers Real Value vs When It Is Overengineering",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "A team enthusiastic about DDD proposes implementing full Event Sourcing with "
                "CQRS across every new microservice in the company (including user profile "
                "management, a CRUD catalog, and a regulated accounting ledger). As Principal "
                "Architect, you must review the proposal. In which subdomains does Event Sourcing "
                "deliver differentiated value, what operational challenges does it introduce "
                "(snapshots, upcasting, GDPR, eventual consistency), and where would you "
                "recommend traditional state-oriented persistence?"
            ),
            "focus_points": [
                "High-value use cases: financial ledger, immutable regulatory audit trail, temporal queries (state at time T), and complex conflict resolution.",
                "Real costs: hydrating long-lived aggregates (snapshots), evolving historical events (upcasting), GDPR erasure (crypto-shredding), and team learning curve.",
                "Decoupling concepts: you can use CQRS or publish Domain Events without adopting Event Sourcing as the primary store."
            ],
            "interviewer_signal": (
                "Evaluates senior/staff judgment to push back on overengineering (resume-driven "
                "development) and apply Event Sourcing surgically only where history is a core business asset."
            ),
        },
        {
            "id": "q-058",
            "sol_id": "sol-058",
            "num": "Q58 (6.8):",
            "short_num": "Q58",
            "title": "Spring Cloud Stream (Functional Model) vs Native Spring Kafka",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Your company standardizes its messaging platform on Apache Kafka with Spring "
                "Boot 3. An architect suggests mandating Spring Cloud Stream with functional "
                "beans (`Function<I, O>`, `Consumer<T>`, `Supplier<T>`) for every team on the "
                "grounds that 'tomorrow we can swap Kafka for RabbitMQ without touching code.' "
                "What real benefits does Spring Cloud Stream provide, how realistic is broker "
                "portability, and when should you use Spring Kafka directly?"
            ),
            "focus_points": [
                "Spring Cloud Stream functional model: clean business code without messaging boilerplate, simple unit testing, and declarative binding.",
                "The myth of transparent portability: distinct broker semantics (partitions, compaction, consumer groups vs exchanges/routing keys) always leak into configuration and design.",
                "When to prefer native Spring Kafka: fine-grained control over batch listeners, manual `Acknowledgment`, seek/assign, `@RetryableTopic`, transactions, and advanced tuning."
            ],
            "interviewer_signal": (
                "Measures technological pragmatism: recognizing that 'in case we switch brokers' "
                "abstractions rarely pay off when they obscure core capabilities of the chosen broker."
            ),
        },
        {
            "id": "q-059",
            "sol_id": "sol-059",
            "num": "Q59 (6.9):",
            "short_num": "Q59",
            "title": "Backpressure, `max.poll.records`, `max.poll.interval.ms`, and Managing Consumer Lag in Spring Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "During a Black Friday campaign, a Spring Kafka consumer calling a database and "
                "a slow external service (~400 ms per message) enters a continuous cycle of "
                "`CommitFailedException` and Consumer Group evictions, spiking Consumer Lag and "
                "reprocessing messages without making forward progress. With "
                "`max.poll.records=500` and `max.poll.interval.ms=300000`, why does this collapse "
                "happen, how do you tune backpressure, and what architecture do you apply to "
                "drain spikes without triggering rebalances?"
            ),
            "focus_points": [
                "Exact math: 500 records x 400 ms = 200 s (and any degradation to 700 ms exceeds the 300 s `max.poll.interval.ms`), triggering group eviction.",
                "Separation of `session.timeout.ms`/`heartbeat.interval.ms` (heartbeat thread) vs `max.poll.interval.ms` (processing thread).",
                "Control techniques: lowering `max.poll.records`, bulk DB writes via batch listeners, container `pause()`/`resume()`, lag-based autoscaling with KEDA, and controlled concurrency."
            ],
            "interviewer_signal": (
                "Evaluates hands-on experience debugging Kafka consumers under load: mastering "
                "poll-loop arithmetic and distinguishing liveness (heartbeat) from business progress."
            ),
        },
        {
            "id": "q-060",
            "sol_id": "sol-060",
            "num": "Q60 (6.10):",
            "short_num": "Q60",
            "title": "Claim Check Pattern for Large Payloads in Kafka and RabbitMQ",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A Spring Boot customer onboarding flow must propagate dossiers containing "
                "scanned PDFs and high-resolution images (8 MB to 35 MB per submission) to "
                "three microservices (OCR, Anti-Fraud, and Legal Archive). A developer proposes "
                "raising Kafka's `message.max.bytes` to 50 MB and sending Base64-encoded binaries "
                "inside the event. Why is this an antipattern, and how do you implement the "
                "Claim Check pattern with Object Storage (S3/GCS), security, and lifecycle "
                "management?"
            ),
            "focus_points": [
                "Impact of oversized messages on brokers: GC/memory pressure, inter-broker replication saturation, head-of-line blocking, and disk bloat.",
                "Claim Check mechanics: upload binary to S3/GCS, emit a lightweight event with URI, SHA-256 checksum, metadata, and MIME type; consumers download on demand.",
                "Governance: SSE-KMS encryption, least-privilege IAM or short-lived presigned URLs, retention/lifecycle policies, and handling orphaned blobs."
            ],
            "interviewer_signal": (
                "Checks whether the candidate protects broker stability and covers production "
                "Claim Check details: integrity (checksum), orphan cleanup, and access security."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-051",
            "q_id": "q-051",
            "num": "S51 (6.1):",
            "short_num": "S51",
            "title": "Apache Kafka vs RabbitMQ: Internal Architecture and Selection Criteria",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Although both transport messages asynchronously, they
embody opposite architectures: <strong>Apache Kafka</strong> is an <em>immutable distributed commit
log</em> (dumb broker / smart consumer, <em>pull</em> model), whereas <strong>RabbitMQ</strong> is a
<em>traditional AMQP message broker</em> built around queues and rich routing (smart broker / dumb
consumer, <em>push</em> model with prefetch).</p>

<table>
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Apache Kafka</th>
      <th>RabbitMQ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Data Model</strong></td>
      <td>Partitioned topics persisted by time/size (7-day or indefinite retention).</td>
      <td>Exchanges (direct, topic, headers) + queues; message deleted on ACK (except Streams).</td>
    </tr>
    <tr>
      <td><strong>Consumption &amp; Replay</strong></td>
      <td>Multiple Consumer Groups read the same log at their own pace; native replay by resetting offsets.</td>
      <td>Ideal for work queues (competing consumers); not designed for massive historical replay.</td>
    </tr>
    <tr>
      <td><strong>Throughput &amp; Ordering</strong></td>
      <td>Tens/hundreds of thousands msg/s; strict ordering per partition.</td>
      <td>Excellent low latency at moderate volume; supports priority queues and per-message ACK.</td>
    </tr>
    <tr>
      <td><strong>Routing</strong></td>
      <td>Simple (by topic and key).</td>
      <td>Very rich (wildcard routing keys, headers, per-queue TTL, and DLX).</td>
    </tr>
  </tbody>
</table>

<pre><code>Project A (40k evt/s, multi-consumer, 7d replay) --&gt; Apache Kafka
  [Producer] -&gt; [Topic: telemetry (N partitions, 7d)]
                   |--&gt; Consumer Group 1 (Audit)
                   +--&gt; Consumer Group 2 (Real-Time Alerts)

Project B (PDFs, priorities, delete on ACK) --&gt; RabbitMQ
  [Producer] -&gt; [Topic Exchange] -(pdf.high)-&gt; [Q Priority] -&gt; [Workers]
                                 -(email.*)---&gt; [Q Notify]   -&gt; [Workers]</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  In smaller organizations where operating two messaging platforms creates excessive operational
  overhead, standardizing on one broker can be a pragmatic decision (even leveraging <em>RabbitMQ
  Streams</em> for logs, or separate Kafka topics per priority)—provided you explicitly document the
  accepted limitations.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Treating Kafka like a per-message priority job queue or attempting to selectively ACK out-of-order
  messages inside a partition (Kafka commits a cumulative offset, not individual out-of-sequence
  messages).
</div>
""",
        },
        {
            "id": "sol-052",
            "q_id": "q-052",
            "num": "S52 (6.2):",
            "short_num": "S52",
            "title": "Delivery Semantics in Spring Kafka: At-Most-Once, At-Least-Once, and the Myth of EOS with an External DB",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The team is making one of the most common conceptual
mistakes in Kafka architectures: Kafka's <strong>Exactly-Once Semantics (EOS)</strong> only
guarantees end-to-end atomicity in <strong>Kafka-to-Kafka</strong> flows
(<em>consume-transform-produce</em>: reading from one topic, producing to another, and committing
consumer offsets inside the same Kafka transaction). The moment the consumer writes to an external
database like <strong>PostgreSQL</strong>, Kafka transactions <strong>do not span PostgreSQL</strong>.</p>

<ul>
  <li><strong>At-Most-Once:</strong> Offset is committed before processing (or <code>acks=0</code>).
  Fast, but drops messages if the consumer crashes. Acceptable only for non-critical metrics.</li>
  <li><strong>At-Least-Once (practical standard):</strong> Producer uses <code>acks=all</code> +
  <code>enable.idempotence=true</code> and the consumer commits the offset <em>after</em>
  processing. Never loses messages, but can deliver duplicates if the pod crashes between the
  PostgreSQL <code>COMMIT</code> and the Kafka offset commit.</li>
  <li><strong>Where EOS fails with an external DB:</strong> Even if you synchronize with
  <code>ChainedKafkaTransactionManager</code> (deprecated in Spring Kafka), a failure window still
  exists between the two commits (it is not 2PC). The message will be redelivered on restart and
  applied twice in PostgreSQL without deduplication.</li>
</ul>

<pre><code>// Effectively-Once with PostgreSQL + Kafka:
// 1) At-Least-Once consumer (AckMode.RECORD / MANUAL_IMMEDIATE)
// 2) Atomic deduplication in PostgreSQL (Inbox / processed_events UNIQUE)
// 3) Downstream publish via Transactional Outbox in the same SQL TX
@KafkaListener(topics = "payment.requests")
@Transactional
public void onPayment(ConsumerRecord&lt;String, PaymentReq&gt; rec) {
  if (inboxRepo.insertIfAbsent(rec.value().eventId()) == 0) return;
  paymentRepo.applyCharge(rec.value());
  outboxRepo.save("payment.completed", rec.value().toCompletedEvent());
} // Upon successful return, Spring Kafka commits the offset.</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Use <strong>Kafka EOS</strong> for pure Kafka-to-Kafka pipelines (Kafka Streams, enrichment, or
  event aggregation). For transactional microservices backed by an external DB, assume
  <strong>At-Least-Once</strong> transport and guarantee <strong>Effectively-Once</strong> via
  <em>Idempotent Consumer + Transactional Outbox</em>; it is simpler, faster (no Kafka transaction
  overhead), and genuinely crash-safe.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing <code>ChainedKafkaTransactionManager</code> or believing that setting
  <code>enable.idempotence=true</code> on the producer eliminates consumer duplicates: the
  idempotent producer only deduplicates network retries within a single producer session.
</div>
""",
        },
        {
            "id": "sol-053",
            "q_id": "q-053",
            "num": "S53 (6.3):",
            "short_num": "S53",
            "title": "Partitioning, `message key`, Ordering Guarantees, and Consumer Group Rebalances",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Apache Kafka guarantees strict ordering <strong>only
within a single partition</strong>, never across an entire topic. If order events were sent without
a key (<em>sticky/round-robin partitioner</em>) or with a different key per event,
<code>OrderCreated</code> and <code>OrderCancelled</code> land on different partitions and parallel
consumers process them out of order.</p>

<ul>
  <li><strong>Per-entity ordering:</strong> Always use <code>orderId</code> as the
  <code>message key</code> (<code>kafkaTemplate.send("orders", orderId, event)</code>). The
  deterministic partitioner (<code>murmur2(key) % numPartitions</code>) routes the entire lifecycle
  of an order to the same partition. Also enable <code>enable.idempotence=true</code> (allows
  <code>max.in.flight.requests.per.connection &lt;= 5</code> while preserving order across retries).</li>
  <li><strong>Consumer scaling:</strong> A partition can be read by at most one consumer thread
  within a Consumer Group. With 12 partitions and 6 pods, setting <code>concurrency = 2</code>
  saturates all 12 partitions (6 x 2 = 12). Adding a 7th pod leaves threads idle.</li>
  <li><strong>Rebalances without 20 s pauses:</strong> Replace the classic eager protocol with
  <code>CooperativeStickyAssignor</code> (incremental rebalancing that does not stop partitions
  whose owner does not change) and configure <em>Static Group Membership</em>
  (<code>group.instance.id</code> with a StatefulSet or a tuned <code>session.timeout.ms</code>) to
  avoid unnecessary rebalances during brief pod restarts.</li>
</ul>

<pre><code># application.yaml (Spring Boot 3.3+ / Spring Kafka)
spring:
  kafka:
    listener:
      concurrency: 2 # 6 pods x 2 threads = 12 active partitions
    consumer:
      properties:
        partition.assignment.strategy: &gt;
          org.apache.kafka.clients.consumer.CooperativeStickyAssignor
        session.timeout.ms: 45000
        heartbeat.interval.ms: 3000</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  <strong>Never casually increase partitions on topics requiring strict per-key ordering:</strong>
  changing the partition count alters the hash modulus, routing new events for an
  <code>orderId</code> to a different partition while older events still sit in the previous one.
  Slightly over-provision partitions at topic creation (e.g., 12 or 24) and watch for <em>hot
  keys</em> (high-volume customers saturating a single partition).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Assuming that adding more Spring Boot replicas than partitions increases parallelism, or spawning
  an <code>@Async</code> / custom thread pool inside <code>@KafkaListener</code>, which breaks both
  per-partition ordering and safe offset commits.
</div>
""",
        },
        {
            "id": "sol-054",
            "q_id": "q-054",
            "num": "S54 (6.4):",
            "short_num": "S54",
            "title": "Poison Pills and Error Handling in Spring Kafka: Blocking Retries vs `@RetryableTopic` and DLT",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> A <strong>Poison Pill</strong> (a corrupt or invalid
message that always throws an exception) stalls an entire partition if the consumer retries it in
place indefinitely. The solution combines three defensive layers in Spring Kafka:</p>

<ol>
  <li><strong>Isolate deserialization failures:</strong> Wrap the deserializer with
  <code>ErrorHandlingDeserializer</code> so malformed JSON does not crash <code>poll()</code> in an
  infinite loop before reaching the error handler, routing it straight to the DLT instead.</li>
  <li><strong>Classify exceptions:</strong> Mark non-recoverable exceptions
  (<code>DeserializationException</code>, <code>ValidationException</code>,
  <code>IllegalArgumentException</code>) to bypass retries and go directly to the <strong>Dead
  Letter Topic (DLT)</strong>; retry with exponential backoff only on transient failures (timeouts,
  503s, deadlocks).</li>
  <li><strong>Pick the retry strategy based on ordering needs:</strong>
    <ul>
      <li><strong>Blocking (<code>DefaultErrorHandler</code>):</strong> Retries in memory while
      pausing the partition before sending to DLT. Use when <strong>strict per-key ordering</strong>
      is non-negotiable (e.g., account balance sequence).</li>
      <li><strong>Non-blocking (<code>@RetryableTopic</code>):</strong> Forwards failed records to
      delayed retry topics (<code>orders-retry-0</code>, <code>orders-retry-1</code>,
      <code>orders-dlt</code>), freeing the main partition for other customers. Accepts potential
      relative reordering between the failed message and newer events for the same key.</li>
    </ul>
  </li>
</ol>

<pre><code>@RetryableTopic(
    attempts = "4",
    backoff = @Backoff(delay = 2000, multiplier = 2.0, maxDelay = 30000),
    exclude = {ValidationException.class, DeserializationException.class},
    dltStrategy = DltStrategy.FAIL_ON_ERROR
)
@KafkaListener(topics = "orders.events")
public void consume(OrderEvent event) {
  orderProcessor.process(event);
}

@DltHandler
public void handleDlt(OrderEvent event,
    @Header(KafkaHeaders.EXCEPTION_MESSAGE) String error,
    @Header(KafkaHeaders.ORIGINAL_OFFSET) long offset) {
  metrics.incrementDlt("orders.events");
  log.error("Message routed to DLT offset={} error={}", offset, error);
}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  A DLT without alerts or a replay runbook is a "data graveyard." Trigger alerts as soon as
  <strong>even 1 message</strong> lands in the DLT, preserve original diagnostic headers
  (<code>original-topic</code>, <code>exception-stacktrace</code>), and provide an operational
  endpoint (or CLI tool) to replay messages after deploying the fix—always backed by idempotent
  consumers.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Using <code>@RetryableTopic</code> in a financial flow that requires strict per-account ordering
  without calling out that async retries can process a newer event ahead of the original failed
  event.
</div>
""",
        },
        {
            "id": "sol-055",
            "q_id": "q-055",
            "num": "S55 (6.5):",
            "short_num": "S55",
            "title": "Event Contract Evolution: Schema Registry and Compatibility Modes",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In EDA, events are <strong>public asynchronous APIs</strong>
that also remain persisted in the Kafka log for days or years. Using ungoverned JSON turns any
field rename into a production outage. Introducing a <strong>Schema Registry</strong> (Confluent /
Apicurio) with <strong>Avro</strong> or <strong>Protobuf</strong> automatically validates every new
schema version before publishing, shrinks payload size by sending a 4-byte <em>Schema ID</em>, and
enables automated compatibility checks in CI/CD pipelines.</p>

<table>
  <thead>
    <tr>
      <th>Mode</th>
      <th>What It Guarantees</th>
      <th>Allowed Changes</th>
      <th>Deployment Order</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>BACKWARD</strong></td>
      <td>New consumer reads old data.</td>
      <td>Delete fields; add fields <strong>with defaults</strong>.</td>
      <td><strong>Consumers first</strong>, then producers.</td>
    </tr>
    <tr>
      <td><strong>FORWARD</strong></td>
      <td>Old consumer reads new data.</td>
      <td>Add fields; delete optional fields with defaults.</td>
      <td><strong>Producers first</strong>, then consumers.</td>
    </tr>
    <tr>
      <td><strong>FULL</strong></td>
      <td>Both directions simultaneously.</td>
      <td>Only add/delete optional fields with default values.</td>
      <td><strong>Any order</strong> (ideal for independent microservices).</td>
    </tr>
  </tbody>
</table>

<p>To guarantee compatibility against all historical messages retained in Kafka (not just the
immediately preceding version), enable the transitive variants
(<strong><code>FULL_TRANSITIVE</code></strong> or <strong><code>BACKWARD_TRANSITIVE</code></strong>).</p>

<pre><code>// Renaming totalAmount -&gt; grossAmount (Expand &amp; Contract pattern):
// Phase 1 (Expand): Avro/Protobuf adds optional "grossAmount" with default;
//                   producer populates both (totalAmount + grossAmount).
// Phase 2 (Migrate): All consumers switch to reading "grossAmount".
// Phase 3 (Contract): Deprecate "totalAmount" and remove it in v2
//                     (or publish to a versioned topic orders.created.v2).</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Choose <strong>Protobuf</strong> if your ecosystem is polyglot and already uses gRPC (strong
  field-number-based evolution). Choose <strong>Avro</strong> if you integrate heavily with data
  lakes and analytics (Spark, BigQuery, Kafka Connect). In both cases, set
  <code>auto.register.schemas=false</code> in production and register schemas strictly through CI/CD.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Assuming that renaming a field or changing its type (from <code>int</code> to <code>string</code>)
  is compatible in Avro/Protobuf, or allowing microservices to auto-register schemas at runtime in
  production without contract review.
</div>
""",
        },
        {
            "id": "sol-056",
            "q_id": "q-056",
            "num": "S56 (6.6):",
            "short_num": "S56",
            "title": "Event Types in EDA: Event Notification vs ECST vs Domain Event",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Both extremes in the debate carry real risks. Martin
Fowler's taxonomy helps design event contracts intentionally rather than emitting blind minimal
pings or dumping entire database rows:</p>

<table>
  <thead>
    <tr>
      <th>Event Type</th>
      <th>Payload Contents</th>
      <th>Key Advantage</th>
      <th>Primary Risk</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Event Notification</strong></td>
      <td>Minimal: <code>customerId</code> + change type.</td>
      <td>No PII leakage or schema coupling; state is always fresh upon fetch.</td>
      <td>Causes <em>callback storms</em> (10 consumers simultaneously calling the origin via REST).</td>
    </tr>
    <tr>
      <td><strong>ECST</strong> (State Transfer)</td>
      <td>Snapshot of relevant aggregate attributes.</td>
      <td>Full consumer autonomy (maintains local copy with zero synchronous calls).</td>
      <td>Heavy payloads, PII/GDPR sprawl, and eventual consistency.</td>
    </tr>
    <tr>
      <td><strong>Domain Event</strong></td>
      <td>Specific semantic fact + necessary delta (<code>CustomerAddressChanged</code>).</td>
      <td>Expresses clear business intent; consumers do not have to guess what changed.</td>
      <td>Requires solid DDD modeling and discipline to avoid degrading into CRUD events.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Hybrid approach: rich, scoped Domain Event (avoid generic CRUD)
{
  "eventId": "evt-9f31c8",
  "eventType": "CustomerShippingAddressChanged",
  "occurredAt": "2026-05-12T10:15:00Z",
  "aggregateId": "cust-123",
  "payload": {
    "country": "ES",
    "postalCode": "28001",
    "addressRef": "/api/v1/customers/cust-123/addresses/addr-9"
  }
}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Avoid anemic events like <code>CustomerUpdated</code> that force consumers to infer what changed.
  Emit <strong>specific Domain Events</strong> enriched with the stable, high-frequency fields
  consumers actually need (bounded ECST), while keeping sensitive or bulky data (tax PII, documents)
  out of the broker and accessible on demand behind strict authorization (Event Notification).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Serializing and publishing the entire JPA entity as an ECST event: it leaks internal database
  models, spreads regulated personal data to consumers that do not need it, and couples every table
  change across the entire company.
</div>
""",
        },
        {
            "id": "sol-057",
            "q_id": "q-057",
            "num": "S57 (6.7):",
            "short_num": "S57",
            "title": "Event Sourcing + CQRS: When It Delivers Real Value vs When It Is Overengineering",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Applying <strong>Event Sourcing</strong> across the board
to user profiles and CRUD catalogs is a textbook case of <strong>overengineering</strong>. In Event
Sourcing, current state is not overwritten in a table; it is reconstructed by replaying every
immutable event from an <em>Event Store</em>. That multiplies data lifecycle complexity and is only
justified when the <strong>history of state transitions is a core business requirement</strong>.</p>

<ul>
  <li><strong>Where it DOES deliver value (Regulated accounting ledger):</strong> Cryptographically
  verifiable immutable audit trail, exact balance reconstruction at any past timestamp
  (<em>time-travel queries</em>), forensic dispute debugging, and retroactive creation of new
  financial projections.</li>
  <li><strong>Where NOT to use it (User profiles and CRUD catalog):</strong> Simple update
  workflows where current state is all that matters; standard relational persistence plus a
  lightweight audit table or Domain Events via Outbox is far superior.</li>
</ul>

<p><strong>Real operational costs you must plan for when adopting Event Sourcing:</strong></p>
<ul>
  <li><strong>Snapshots:</strong> Aggregates accumulating thousands of events (e.g., an active bank
  account over years) degrade hydration latency unless periodic snapshots are stored every N events.</li>
  <li><strong>Upcasting / Immutable evolution:</strong> Historical events are never mutated; your
  code must upcast older versions (<code>v1 -&gt; v2</code>) on read indefinitely.</li>
  <li><strong>GDPR / Right to erasure:</strong> You cannot simply run <code>DELETE</code> on an
  immutable log; it requires patterns like <em>Crypto-Shredding</em> (encrypting PII with a
  per-user key and destroying the key).</li>
  <li><strong>Eventual consistency on reads (CQRS):</strong> Users may issue a command and not
  immediately see the change in queries if the read projection lags behind.</li>
</ul>

<pre><code>// Event Sourcing flow (strictly for the Ledger subdomain):
Command (PostEntry) -&gt; Load Snapshot(v100) + Events(v101..v115)
                    -&gt; Validate Invariants (balance, currency, idempotency)
                    -&gt; Append Event v116 (expectedVersion=115)
                    -&gt; Async Projector -&gt; Read Model (BalanceView)</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Keep the three concepts decoupled: you can publish <strong>Domain Events</strong> without CQRS,
  and you can use <strong>CQRS</strong> (separate write/read models on PostgreSQL + OpenSearch)
  without Event Sourcing. Reserve Event Sourcing for the 5–10% of core subdomains where temporal
  traceability is irreplaceable.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Confusing "using Kafka as an event bus between microservices" with Event Sourcing, or proposing
  Kafka with default 7-day retention as an Event Store without optimistic concurrency control via
  the aggregate's <code>expectedVersion</code>.
</div>
""",
        },
        {
            "id": "sol-058",
            "q_id": "q-058",
            "num": "S58 (6.8):",
            "short_num": "S58",
            "title": "Spring Cloud Stream (Functional Model) vs Native Spring Kafka",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The argument "we can swap Kafka for RabbitMQ tomorrow
without touching code" rarely holds up in reality. Even though <strong>Spring Cloud Stream</strong>
abstracts send/receive behind Java functional interfaces (<code>Function</code>,
<code>Consumer</code>, <code>Supplier</code>), deep broker semantics (partitions, partition keys,
log compaction, transactions, DLQs, and rebalances vs AMQP exchanges) inevitably leak into
configuration and domain design.</p>

<table>
  <thead>
    <tr>
      <th>Criterion</th>
      <th>Spring Cloud Stream (Functional)</th>
      <th>Native Spring Kafka</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Ergonomics &amp; Testing</strong></td>
      <td>Excellent: pure logic in <code>Function&lt;I, O&gt;</code>, easy to unit test without a broker, supports function composition.</td>
      <td>More tied to <code>@KafkaListener</code> annotations, yet very explicit and straightforward.</td>
    </tr>
    <tr>
      <td><strong>Fine-Grained Kafka Control</strong></td>
      <td>Limited, or requires dropping down to binder-specific properties (<code>spring.cloud.stream.kafka.binder.*</code>).</td>
      <td>Complete: batch listeners, manual <code>Acknowledgment</code>, <code>@RetryableTopic</code>, seek/assign, Kafka Transactions.</td>
    </tr>
    <tr>
      <td><strong>Debugging Curve</strong></td>
      <td>Extra Spring Integration / channel layer complicates stack traces and advanced tuning.</td>
      <td>Thinner abstraction; near 1:1 mapping to the official Apache Kafka client.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Clean functional model in Spring Cloud Stream (simple transformation)
@Bean
public Function&lt;OrderCreatedEvent, InvoiceRequestedEvent&gt; orderToInvoice() {
  return order -&gt; new InvoiceRequestedEvent(
      order.orderId(), order.customerId(), order.total());
}
// Bound in application.yaml via orderToInvoice-in-0 and orderToInvoice-out-0</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  If your company has standardized strategically on <strong>Apache Kafka</strong> and requires high
  throughput, strict offset control, batch processing, and advanced error handling
  (<code>@RetryableTopic</code>), choose <strong>native Spring Kafka</strong>. Adopt <strong>Spring
  Cloud Stream</strong> when building simple micro-transformation pipelines, actively operating
  multiple brokers (e.g., Kafka + RabbitMQ + Pub/Sub in the same platform), or standardizing
  lightweight microservice templates.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Justifying Spring Cloud Stream solely for "vendor independence" when the team already relies on
  KTables, topic compaction, Schema Registry, and Kafka-specific headers.
</div>
""",
        },
        {
            "id": "sol-059",
            "q_id": "q-059",
            "num": "S59 (6.9):",
            "short_num": "S59",
            "title": "Backpressure, `max.poll.records`, `max.poll.interval.ms`, and Managing Consumer Lag in Spring Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The collapse is pure <code>poll()</code>-loop arithmetic.
Kafka maintains two independent timers: the background <strong>heartbeat</strong> thread
(<code>session.timeout.ms</code> / <code>heartbeat.interval.ms</code>, checking process liveness)
and the processing progress deadline (<strong><code>max.poll.interval.ms</code></strong>, the
maximum gap allowed between consecutive <code>poll()</code> calls). With
<code>max.poll.records=500</code> and 400 ms per record, a batch takes 200 s; on Black Friday, if
the external service degrades to just 650 ms, the batch takes <strong>325 s &gt; 300 s</strong>.
The broker evicts the consumer, triggers a mass rebalance, fails the offset commit
(<code>CommitFailedException</code>), and another pod reprocesses the exact same 500 records in an
endless loop.</p>

<p><strong>Mitigation and backpressure plan in Spring Kafka:</strong></p>
<ul>
  <li><strong>Immediate batch-size tuning:</strong> Drastically lower <code>max.poll.records</code>
  (e.g., from 500 down to <strong>20–50</strong>) so worst-case batch duration stays well below
  <code>max.poll.interval.ms</code> (rule of thumb:
  <code>max.poll.records * per_msg_timeout * 3 &lt; max.poll.interval.ms</code>).</li>
  <li><strong>Speed up batch processing:</strong> Use a <em>Batch Listener</em>
  (<code>batch-listener: true</code>) to execute bulk DB <code>INSERT/UPDATE</code> statements
  instead of 500 individual round-trips, and enforce strict timeouts on the external service.</li>
  <li><strong>Explicit backpressure:</strong> When downstream is saturated (Resilience4j Circuit
  Breaker open), call <code>registry.getListenerContainer(id).pause()</code> and
  <code>resume()</code> on recovery; the container keeps calling <code>poll()</code> without
  fetching records, preserving group membership with zero rebalances.</li>
  <li><strong>Lag-driven autoscaling:</strong> Configure <strong>KEDA</strong> in Kubernetes to
  scale pods based on Consumer Lag up to the available partition count.</li>
</ul>

<pre><code># Safe tuning for a consumer with external I/O (~400 ms/msg, 2 s timeout)
spring:
  kafka:
    consumer:
      max-poll-records: 25 # 25 x 2s worst case = 50s &lt;&lt; 300s
      properties:
        max.poll.interval.ms: 300000
        session.timeout.ms: 45000
    listener:
      ack-mode: BATCH</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Bumping <code>max.poll.interval.ms</code> to huge values (30 minutes) is a dangerous band-aid
  because it delays detecting genuinely stuck consumers. Always prefer <strong>lowering
  <code>max.poll.records</code></strong>, optimizing I/O with batching, and integrating
  <code>pause()</code>/<code>resume()</code> with your Circuit Breaker.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Confusing <code>session.timeout.ms</code> with <code>max.poll.interval.ms</code>, or offloading
  records to an unbounded async thread pool inside the listener and returning immediately to
  <code>poll()</code>—which commits offsets before processing completes and loses data on crash.
</div>
""",
        },
        {
            "id": "sol-060",
            "q_id": "q-060",
            "num": "S60 (6.10):",
            "short_num": "S60",
            "title": "Claim Check Pattern for Large Payloads in Kafka and RabbitMQ",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Raising <code>message.max.bytes</code> to 50 MB and
pushing Base64-encoded PDFs/images (which also adds +33% size bloat) through Kafka or RabbitMQ is a
serious antipattern. Brokers are engineered for streams of small messages (a few KB): multi-MB
payloads trigger GC spikes and OOMs in producers/consumers, saturate inter-broker ISR replication,
cause <em>head-of-line blocking</em> for smaller messages, and inflate fast broker disk costs.</p>

<p>The standard solution is the <strong>Claim Check</strong> pattern: store the heavy binary in
<strong>Object Storage</strong> (Amazon S3, Google Cloud Storage, or Azure Blob) and send only a
lightweight reference ("the coat-check ticket") through Kafka/RabbitMQ:</p>

<pre><code>[Onboarding Service]
   | 1) PUT s3://kyc-vault/2026/05/case-901.pdf (SSE-KMS + SHA-256)
   v
[Object Storage (S3/GCS)] &lt;--- 3) On-demand GET (least-privilege IAM) ---+
   |                                                                     |
   | 2) Lightweight event (~400 bytes) in Kafka                          |
   v                                                                     |
{                                                                        |
  "eventId": "evt-771", "caseId": "case-901",                            |
  "bucket": "kyc-vault", "objectKey": "2026/05/case-901.pdf",            |
  "sha256": "a94a8fe5...", "contentType": "application/pdf",             |
  "sizeBytes": 14820412                                                  |
} ---&gt; [OCR Service] / [Anti-Fraud] / [Legal Archive] -------------------+</code></pre>

<ul>
  <li><strong>Integrity and security:</strong> Always include the <code>sha256</code> hash and
  <code>contentType</code> in the event to verify integrity on download. Enforce encryption at rest
  (SSE-KMS) and least-privilege IAM per bucket/prefix (avoid embedding long-lived presigned URLs
  inside Kafka events retained for weeks).</li>
  <li><strong>Lifecycle and cleanup:</strong> Upload the object to S3/GCS first and, only if the PUT
  succeeds, persist/publish the event via Outbox. Configure bucket <em>Lifecycle</em> rules
  (transition to Glacier/Archive or automatic expiration) to reap orphaned blobs if the downstream
  transaction fails.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Set a clear organizational threshold (e.g., <strong>&gt; 256 KB or &gt; 512 KB</strong>) above
  which Claim Check is mandatory. Even if all three consumers need the file, three S3/GCS reads are
  cheap compared to multiplying internal Kafka replication traffic; moreover, <em>Legal Archive</em>
  can skip downloading altogether and simply copy metadata or apply WORM retention directly on the
  bucket.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Embedding temporary credentials or presigned URLs inside the Kafka message (they expire before a
  replay or DLT reprocessing, or leak access to every consumer of the topic) and forgetting to
  define expiration policies for orphaned blobs when event publication fails.
</div>
""",
        },
    ],
}

MODULES_DISTRIBUTED = [MODULE_MICROSERVICES, MODULE_EVENT_DRIVEN]
