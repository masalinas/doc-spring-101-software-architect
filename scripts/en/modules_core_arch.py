# =============================================================================
# scripts/en/modules_core_arch.py
# Modules 1 & 2: Spring Core, IoC & Internal Patterns (Q01-Q10) and
# Clean Architecture, Hexagonal, DDD & Modulith (Q11-Q20).
# =============================================================================

MODULE_CORE_IOC = {
    "id": "core-ioc",
    "num": "1",
    "name": "Spring Core, IoC & Internal Patterns",
    "tag": "Q01–Q10 · Core & Patterns",
    "description": (
        "Master the internal architecture of the Spring IoC container: bean lifecycle, "
        "proxy generation, auto-configuration, embedded GoF patterns, and AOT compilation. "
        "These questions evaluate whether you truly understand what happens under the hood "
        "when starting and operating a Spring Boot 3.x application in production."
    ),
    "questions": [
        {
            "id": "q-001",
            "sol_id": "sol-001",
            "num": "Q01 (1.1):",
            "short_num": "Q01",
            "title": "Bean Lifecycle and Container Extension Points",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "In a financial platform running on Spring Boot 3.3, you need to: (1) dynamically "
                "modify bean definitions before instantiation based on corporate metadata, (2) wrap "
                "specific beans with an auditing proxy after initialization, and (3) open messaging "
                "consumers only once the entire context is healthy and close them cleanly during "
                "graceful shutdown. At which exact lifecycle phase do you hook into each case?"
            ),
            "focus_points": [
                "Full phase order: BeanDefinition, BeanFactoryPostProcessor, instantiation, injection, Aware callbacks, BeanPostProcessor (before/after), @PostConstruct, and destruction.",
                "Critical distinction between BeanFactoryPostProcessor (operates on metadata) and BeanPostProcessor (operates on live instances and creates proxies).",
                "Using SmartLifecycle (phases, autoStartup, and stop callback) for ordered startup and shutdown.",
            ],
            "interviewer_signal": (
                "Evaluates whether you distinguish the metadata phase from the instance phase and "
                "whether you reach for SmartLifecycle instead of abusing @PostConstruct for heavy "
                "or stateful startup tasks."
            ),
        },
        {
            "id": "q-002",
            "sol_id": "sol-002",
            "num": "Q02 (1.2):",
            "short_num": "Q02",
            "title": "JDK vs. CGLIB Proxies and the Self-Invocation Problem",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A payment service has a public <code>processBatch()</code> method that internally "
                "calls <code>this.chargeItem()</code>, which is annotated with "
                "<code>@Transactional(propagation = REQUIRES_NEW)</code> and <code>@Cacheable</code>. "
                "In production, you discover that a new transaction is never created and the cache "
                "is never hit. Why does this happen in Spring AOP, and what is the right architectural fix?"
            ),
            "focus_points": [
                "How Spring Boot 3 chooses between CGLIB proxies (default since Spring Boot 2+) and JDK Dynamic Proxies.",
                "Why calls on <code>this</code> bypass the proxy interceptor (self-invocation) and what limitations apply to private or final methods under CGLIB.",
                "Design alternatives: extracting a collaborator (recommended), avoiding self-injection except as a last resort, or evaluating AspectJ weaving.",
            ],
            "interviewer_signal": (
                "Checks whether you understand the actual proxy-based interception mechanism and "
                "prefer refactoring responsibilities over brittle workarounds like AopContext.currentProxy()."
            ),
        },
        {
            "id": "q-003",
            "sol_id": "sol-003",
            "num": "Q03 (1.3):",
            "short_num": "Q03",
            "title": "Auto-Configuration Internals and Designing a Corporate Starter",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "You are leading the creation of an internal starter (<code>acme-audit-spring-boot-starter</code>) "
                "to be adopted by 40 Spring Boot 3.x microservices. It must auto-configure an audit "
                "client only when a specific library is on the classpath, allow consumers to override "
                "the bean cleanly without conflicts, and expose strongly typed configuration. How does "
                "auto-configuration work under the hood, and how would you structure this starter?"
            ),
            "focus_points": [
                "@EnableAutoConfiguration mechanics and discovery via META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports in Spring Boot 3.",
                "Disciplined use of @AutoConfiguration, ordering (after/before), and conditions (@ConditionalOnClass, @ConditionalOnMissingBean, @ConditionalOnProperty).",
                "Splitting into starter vs. autoconfigure modules, naming conventions, and preventing accidental @ComponentScan.",
            ],
            "interviewer_signal": (
                "Measures real Platform Engineering experience: designing non-invasive, easily "
                "overridable libraries aligned with Spring Boot 3's modern model (without spring.factories)."
            ),
        },
        {
            "id": "q-004",
            "sol_id": "sol-004",
            "num": "Q04 (1.4):",
            "short_num": "Q04",
            "title": "Bean Scopes and Injecting Prototype/Request Beans into a Singleton",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A developer injected a stateful <code>@Scope(\"prototype\")</code> bean (a calculation "
                "context accumulator) and a <code>@RequestScope</code> bean into a singleton "
                "<code>@Service</code>. Under load testing, data leaks across concurrent clients and "
                "erratic behavior appears. What happened, and how do you fix it?"
            ),
            "focus_points": [
                "Behavior of singleton, prototype, request, and session scopes in the IoC container.",
                "Why a prototype injected directly into a singleton is resolved only once and captured for the singleton's entire lifetime.",
                "Clean solutions: ObjectProvider&lt;T&gt;, Scoped Proxy (ScopedProxyMode.TARGET_CLASS), @Lookup, and preferring a stateless design whenever possible.",
            ],
            "interviewer_signal": (
                "Verifies concurrency discipline in singleton beans and judgment in choosing between "
                "ObjectProvider, scoped proxies, or eliminating mutable bean state altogether."
            ),
        },
        {
            "id": "q-005",
            "sol_id": "sol-005",
            "num": "Q05 (1.5):",
            "short_num": "Q05",
            "title": "GoF Patterns in Spring Framework and Strategy via Collection Injection",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A team has a 200-line <code>switch</code> statement calculating fees by payment "
                "method (card, bank transfer, instant wallet, SEPA). You are asked to explain which "
                "GoF patterns Spring uses internally and how to leverage Spring's collection injection "
                "to replace that conditional with an extensible Open/Closed design."
            ),
            "focus_points": [
                "Core GoF patterns inside Spring: Proxy (AOP/Tx), Factory (BeanFactory/FactoryBean), Template Method (JdbcTemplate/RestClient), Strategy (Resource/HandlerMapping), Observer (ApplicationEvent), and Decorator.",
                "Implementing the Strategy Pattern by injecting List&lt;Strategy&gt; or Map&lt;String, Strategy&gt;.",
                "Avoiding coupling to bean names and enforcing uniqueness validation at startup.",
            ],
            "interviewer_signal": (
                "Evaluates object-oriented design maturity and the ability to turn native Spring "
                "mechanisms into clean, maintainable architectures."
            ),
        },
        {
            "id": "q-006",
            "sol_id": "sol-006",
            "num": "Q06 (1.6):",
            "short_num": "Q06",
            "title": "Constructor Injection vs. Field Injection vs. Setter Injection",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "During an architecture standards review, you propose banning <code>@Autowired</code> "
                "on fields via an ArchUnit/SonarQube rule. Part of the team pushes back, arguing it "
                "adds boilerplate. What strong technical arguments do you present to defend Constructor "
                "Injection as a mandatory standard, and when would you accept Setter Injection?"
            ),
            "focus_points": [
                "Immutability (final fields), guaranteed valid state upon instantiation, and eliminating NullPointerExceptions in pure unit tests.",
                "Immediate visibility of code smells (classes with 8+ dependencies violating SRP).",
                "Early detection of circular dependencies and legitimate cases for optional dependencies (ObjectProvider or setter).",
            ],
            "interviewer_signal": (
                "Measures whether your architectural standards are grounded in solid engineering "
                "fundamentals (testability, SRP, thread safety) rather than dogma."
            ),
        },
        {
            "id": "q-007",
            "sol_id": "sol-007",
            "num": "Q07 (1.7):",
            "short_num": "Q07",
            "title": "Circular Dependencies in Spring Boot 3 and Architectural Refactoring",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "After upgrading a critical service to Spring Boot 3, the application fails at startup "
                "with <code>BeanCurrentlyInCreationException</code> because <code>OrderService</code> "
                "and <code>BillingService</code> reference each other. A teammate suggests enabling "
                "<code>spring.main.allow-circular-references=true</code> or adding <code>@Lazy</code>. "
                "Why would you reject those shortcuts, and how do you refactor the design?"
            ),
            "focus_points": [
                "Why Spring Boot 2.6+/3 disables circular references by default (fragile lifecycle and tight coupling).",
                "Real risks of @Lazy (hides technical debt and defers failures to runtime).",
                "Three refactoring strategies: extracting a third service/policy, dependency inversion (interface), and decoupling via domain events.",
            ],
            "interviewer_signal": (
                "Checks whether you treat a circular dependency as a symptom of poor responsibility "
                "boundaries rather than a Spring configuration problem."
            ),
        },
        {
            "id": "q-008",
            "sol_id": "sol-008",
            "num": "Q08 (1.8):",
            "short_num": "Q08",
            "title": "Typed Configuration with @ConfigurationProperties, Validation & PropertySources",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "A microservice has dozens of <code>@Value(\"${...}\")</code> annotations scattered "
                "across 15 classes; after deploying to production with a typo in an environment "
                "variable, the failure only surfaces two hours later on a rarely executed path. How do "
                "you redesign configuration management with Spring Boot 3 and Java 21, and how does "
                "property source precedence work?"
            ),
            "focus_points": [
                "Immutability and strong typing with @ConfigurationProperties on a Java record + @Validated (fail-fast at startup).",
                "Relaxed binding, IDE metadata (configuration-processor), and cohesive grouping versus scattered @Value.",
                "PropertySources precedence hierarchy (CLI args, environment variables, ConfigMaps, profiles, defaults).",
            ],
            "interviewer_signal": (
                "Evaluates Cloud-Native (12-Factor App) fail-fast configuration practices and exact "
                "understanding of property override ordering."
            ),
        },
        {
            "id": "q-009",
            "sol_id": "sol-009",
            "num": "Q09 (1.9):",
            "short_num": "Q09",
            "title": "Spring AOP vs. AspectJ Weaving: Limits, Performance, and Use Cases",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your team proposes using Spring AOP for audit trail logging, idempotency control, "
                "and also intercepting JPA entity constructors and private methods inside a low-latency "
                "calculation engine (50k req/s). Which parts are viable with Spring AOP, where do you "
                "need AspectJ (CTW/LTW), and where would you avoid AOP altogether?"
            ),
            "focus_points": [
                "Structural limits of Spring AOP: Spring-managed beans only, public/non-final method execution only, no field or constructor interception.",
                "Operational differences with AspectJ Compile-Time Weaving (CTW) and Load-Time Weaving (LTW).",
                "Architectural judgment: separating legitimate cross-cutting concerns (metrics, security, auditing) from hidden business logic (hard-to-debug 'magic').",
            ],
            "interviewer_signal": (
                "Looks for pragmatism: knowing when an aspect simplifies cross-cutting code and when "
                "implicit control flow destroys readability or performance."
            ),
        },
        {
            "id": "q-010",
            "sol_id": "sol-010",
            "num": "Q10 (1.10):",
            "short_num": "Q10",
            "title": "Spring AOT and GraalVM Native Image: Trade-offs vs. JVM JIT",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "The CTO suggests compiling all 30 of the company's Spring Boot 3.3 microservices to "
                "GraalVM Native Image 'to cut the cloud bill and start in milliseconds.' As Principal "
                "Architect, you must prepare an evidence-based technical recommendation: for which "
                "workloads is it worth it, what do you trade away compared to JVM JIT, and what "
                "technical constraints does it impose?"
            ),
            "focus_points": [
                "How Spring AOT shifts bean resolution, condition evaluation, and proxy generation to build time.",
                "Measurable trade-offs: cold start (&lt;100 ms) and lower RSS in Native vs. higher peak throughput, advanced GC (ZGC/G1), and PGO/JIT optimization on the traditional JVM (plus alternatives like CRaC / CDS).",
                "Closed-world assumption constraints: dynamic reflection, JDK proxies, resources, and RuntimeHints.",
            ],
            "interviewer_signal": (
                "Distinguishes a Staff/Principal Architect: resists hype-driven adoption, weighs "
                "CI/build costs and traffic profiles, and compares alternatives like AppCDS or Project Leyden/CRaC."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-001",
            "q_id": "q-001",
            "num": "S01 (1.1):",
            "short_num": "S01",
            "title": "Bean Lifecycle and Container Extension Points",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The Spring IoC container strictly separates the <strong>metadata phase</strong> (bean definitions) from the <strong>instantiation and initialization phase</strong>, and adds a <strong>context lifecycle management layer</strong> for coordinated startup and shutdown. Each of the three requirements maps to a distinct extension point:</p>
<table>
  <thead>
    <tr><th>Requirement</th><th>Extension Point</th><th>Exact Execution Timing</th></tr>
  </thead>
  <tbody>
    <tr><td>1. Alter metadata before creating instances</td><td><code>BeanFactoryPostProcessor</code> / <code>BeanDefinitionRegistryPostProcessor</code></td><td>After all <code>BeanDefinition</code>s are loaded, before any regular bean is instantiated.</td></tr>
    <tr><td>2. Wrap beans with an audit proxy</td><td><code>BeanPostProcessor.postProcessAfterInitialization()</code></td><td>After dependency injection and <code>@PostConstruct</code>; this is where <code>AbstractAutoProxyCreator</code> runs.</td></tr>
    <tr><td>3. Start/stop consumers in order</td><td><code>SmartLifecycle</code> (<code>getPhase()</code>, <code>start()</code>, <code>stop(Runnable)</code>)</td><td><code>start()</code> after all singletons are ready; <code>stop()</code> on SIGTERM before beans are destroyed.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Instance lifecycle summary:</strong> Instantiation (constructor) &rarr; Populate properties (DI) &rarr; <code>*Aware</code> interfaces (<code>BeanNameAware</code>, <code>ApplicationContextAware</code>) &rarr; <code>BPP.postProcessBeforeInitialization</code> &rarr; <code>@PostConstruct</code> / <code>InitializingBean.afterPropertiesSet</code> / <code>initMethod</code> &rarr; <code>BPP.postProcessAfterInitialization</code> (proxying) &rarr; Bean ready &rarr; <code>SmartLifecycle.stop()</code> &rarr; <code>@PreDestroy</code> / <code>DisposableBean</code>.</li>
</ul>
<pre><code>@Component
public class AuditConsumerLifecycle implements SmartLifecycle {
  private volatile boolean running = false;

  @Override
  public void start() {
    // Open channels only after the full ApplicationContext is validated
    running = true;
  }

  @Override
  public void stop(Runnable callback) {
    // Drain in-flight messages before shutting down pools
    running = false;
    callback.run();
  }

  @Override public boolean isRunning() { return running; }
  @Override public int getPhase() { return Integer.MAX_VALUE - 100; }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Reserve <code>@PostConstruct</code> for lightweight validation or local non-network initialization. Opening Kafka/RabbitMQ consumers or spawning threads inside <code>@PostConstruct</code> can start processing traffic before other beans or the HTTP layer are ready; <code>SmartLifecycle</code> controls ordering via <code>getPhase()</code> (lower phases start first and stop last).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Calling <code>beanFactory.getBean(...)</code> inside a <code>BeanFactoryPostProcessor</code> triggers <strong>premature instantiation</strong>, bypassing <code>BeanPostProcessor</code>s (including <code>@Transactional</code> and <code>@Async</code>) for that bean and causing silent, notoriously hard-to-diagnose failures.
</div>
""",
        },
        {
            "id": "sol-002",
            "q_id": "q-002",
            "num": "S02 (1.2):",
            "short_num": "S02",
            "title": "JDK vs. CGLIB Proxies and the Self-Invocation Problem",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Spring AOP works by wrapping the actual bean (the <em>target</em>) in a runtime-generated <strong>proxy</strong>. When an external caller invokes <code>proxy.chargeItem()</code>, the call passes through the interceptor chain (<code>TransactionInterceptor</code>, <code>CacheInterceptor</code>). However, when <code>processBatch()</code> internally calls <code>this.chargeItem()</code>, the <code>this</code> reference points directly to the target instance, <strong>completely bypassing the proxy</strong>.</p>
<table>
  <thead>
    <tr><th>Mechanism</th><th>How It Works</th><th>Key Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>CGLIB (Default in Spring Boot 3)</strong></td><td>Generates a dynamic subclass of the bean at runtime (<code>proxyTargetClass=true</code>).</td><td>Cannot intercept <code>final</code> classes, <code>final</code> methods, or <code>private</code> methods.</td></tr>
    <tr><td><strong>JDK Dynamic Proxy</strong></td><td>Implements the bean's Java interfaces via <code>java.lang.reflect.Proxy</code>.</td><td>Only intercepts methods declared on interfaces; fails if you inject by concrete class.</td></tr>
  </tbody>
</table>
<p><strong>Recommended architectural solution:</strong> Extract the method with a separate transactional/caching boundary into a dedicated collaborator (<code>PaymentItemProcessor</code>). This honors the Single Responsibility Principle (SRP) and makes the transactional boundary explicit.</p>
<pre><code>@Service
public class PaymentBatchService {
  private final PaymentItemProcessor itemProcessor;

  public PaymentBatchService(PaymentItemProcessor itemProcessor) {
    this.itemProcessor = itemProcessor;
  }

  public void processBatch(List&lt;PaymentItem&gt; items) {
    items.forEach(itemProcessor::chargeItem); // Goes through the proxy
  }
}

@Service
public class PaymentItemProcessor {
  @Transactional(propagation = Propagation.REQUIRES_NEW)
  @Cacheable(cacheNames = "charges", key = "#item.id()")
  public ChargeResult chargeItem(PaymentItem item) {
    return executeCharge(item);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Extracting a dedicated class is the cleanest, most testable solution. Only when you need fine-grained programmatic transaction control inside the same method (e.g., loops with short-lived transactions) should you use <code>TransactionTemplate</code> instead of <code>@Transactional</code>. If the requirement truly demands intercepting self-invocation without extracting classes, evaluate AspectJ weaving (CTW/LTW).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing <code>((PaymentBatchService) AopContext.currentProxy()).chargeItem()</code> or self-injection with <code>@Lazy</code> as a first choice is an anti-pattern: it couples domain code to framework internals and masks poor service cohesion.
</div>
""",
        },
        {
            "id": "sol-003",
            "q_id": "q-003",
            "num": "S03 (1.3):",
            "short_num": "S03",
            "title": "Auto-Configuration Internals and Designing a Corporate Starter",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In Spring Boot 3.x, <code>@SpringBootApplication</code> includes <code>@EnableAutoConfiguration</code>, which uses <code>AutoConfigurationImportSelector</code> to read <code>META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports</code> files across all JARs on the classpath (replacing the removed <code>spring.factories</code> mechanism). Each listed class is evaluated lazily through its <code>@ConditionalOn*</code> annotations after user-defined beans are registered.</p>
<ul>
  <li><strong>Recommended modular split:</strong> Divide the project into two artifacts: <code>acme-audit-spring-boot-autoconfigure</code> (holds <code>@AutoConfiguration</code>, properties, and wiring logic) and <code>acme-audit-spring-boot-starter</code> (a code-free POM/Gradle aggregator that pulls in the autoconfigure module and required dependencies).</li>
  <li><strong>Official naming convention:</strong> Third-party/corporate starters must be named <code>&lt;name&gt;-spring-boot-starter</code>, never <code>spring-boot-starter-&lt;name&gt;</code> (reserved for the official Spring team).</li>
  <li><strong>Non-invasive design:</strong> Use <code>@AutoConfiguration(after = ...)</code>, enable typed properties via <code>@EnableConfigurationProperties</code>, and guard all default beans with <code>@ConditionalOnMissingBean</code> so any microservice can override them cleanly.</li>
</ul>
<pre><code>@AutoConfiguration(after = JacksonAutoConfiguration.class)
@ConditionalOnClass(AuditClient.class)
@ConditionalOnProperty(
    prefix = "acme.audit", name = "enabled", matchIfMissing = true)
@EnableConfigurationProperties(AuditProperties.class)
public class AcmeAuditAutoConfiguration {

  @Bean
  @ConditionalOnMissingBean
  public AuditClient auditClient(AuditProperties props) {
    return new HttpAuditClient(props.endpoint(), props.timeout());
  }
}</code></pre>
<p>Register the FQCN in <code>src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports</code>. Additionally, write fast unit tests with <code>ApplicationContextRunner</code> to verify every conditional combination without booting a full application.</p>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  A strong corporate starter provides <em>sensible defaults</em>, fails fast on invalid configuration, and can be disabled with a single property (<code>enabled=false</code>) for isolated testing. Generating configuration metadata with <code>spring-boot-configuration-processor</code> dramatically improves developer experience (DX).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Citing <code>META-INF/spring.factories</code> for auto-configuration in Spring Boot 3 (removed in 3.0) or placing <code>@ComponentScan</code> inside an auto-configuration class (which drags in unintended beans and breaks both conditional loading and AOT processing).
</div>
""",
        },
        {
            "id": "sol-004",
            "q_id": "q-004",
            "num": "S04 (1.4):",
            "short_num": "S04",
            "title": "Bean Scopes and Injecting Prototype/Request Beans into a Singleton",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> By default, every Spring bean is a <code>singleton</code> (one instance per <code>ApplicationContext</code>). When you inject a <code>prototype</code> bean directly into a <code>singleton</code> via its constructor, Spring resolves that dependency <strong>once when constructing the singleton</strong>. From that point on, all concurrent requests share the same "prototype" instance, causing race conditions and cross-client data leaks.</p>
<p>For <code>@RequestScope</code>, the annotation defaults to <code>proxyMode = ScopedProxyMode.TARGET_CLASS</code>, so Spring injects a CGLIB proxy that delegates to <code>RequestContextHolder</code> (backed by <code>ThreadLocal</code>). Failures occur if the developer disables the proxy or if the singleton hands work off to child threads (<code>@Async</code> / <code>CompletableFuture</code>) where the request's <code>ThreadLocal</code> no longer exists.</p>
<table>
  <thead>
    <tr><th>Strategy</th><th>When to Use</th><th>Pros / Risks</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Stateless Design (Preferred)</strong></td><td>When the "accumulator" is really per-operation state.</td><td>Zero scope complexity; instantiate a plain Java object (<code>new</code>) or pass it as a parameter.</td></tr>
    <tr><td><strong><code>ObjectProvider&lt;T&gt;</code></strong></td><td>You need on-demand <code>prototype</code> instances that require Spring DI.</td><td>Explicit, no hidden proxies, safe, and AOT-friendly.</td></tr>
    <tr><td><strong>Scoped Proxy (<code>TARGET_CLASS</code>)</strong></td><td>HTTP context (<code>@RequestScope</code> / <code>@SessionScope</code>) used synchronously.</td><td>Transparent to the caller, but breaks on async threads unless context is propagated.</td></tr>
  </tbody>
</table>
<pre><code>@Service
public class RiskCalculationService {
  private final ObjectProvider&lt;CalculationAccumulator&gt; accProvider;

  public RiskCalculationService(
      ObjectProvider&lt;CalculationAccumulator&gt; accProvider) {
    this.accProvider = accProvider;
  }

  public RiskScore calculate(RiskRequest req) {
    CalculationAccumulator acc = accProvider.getObject(); // Fresh instance
    acc.addFactors(req.factors());
    return acc.computeScore();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  As an architectural rule, first question why a per-execution stateful object needs to be a Spring bean at all. If it doesn't require dependency injection or AOP, creating it with <code>new</code> or a plain factory is faster, avoids lifecycle pitfalls (Spring <strong>does not invoke</strong> <code>@PreDestroy</code> on <code>prototype</code> beans), and eliminates concurrency hazards.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Claiming that Spring manages the full lifecycle of a <code>prototype</code> bean (false: Spring hands it to the caller and <strong>never calls</strong> <code>@PreDestroy</code>) or assuming a <code>@RequestScope</code> bean works automatically inside an <code>@Async</code> method.
</div>
""",
        },
        {
            "id": "sol-005",
            "q_id": "q-005",
            "num": "S05 (1.5):",
            "short_num": "S05",
            "title": "GoF Patterns in Spring Framework and Strategy via Collection Injection",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Spring Framework is essentially a living catalog of GoF patterns designed to cut boilerplate and decouple components:</p>
<ul>
  <li><strong>Factory / Abstract Factory:</strong> <code>BeanFactory</code>, <code>ApplicationContext</code>, and <code>FactoryBean&lt;T&gt;</code>.</li>
  <li><strong>Proxy:</strong> Spring AOP, <code>@Transactional</code>, <code>@Cacheable</code>, <code>@Async</code>, and Spring Data repositories.</li>
  <li><strong>Template Method:</strong> <code>JdbcTemplate</code>, <code>TransactionTemplate</code>, <code>AbstractApplicationContext.refresh()</code>.</li>
  <li><strong>Strategy:</strong> <code>Resource</code> (classpath/file/url), <code>HandlerMapping</code>, <code>ViewResolver</code>, <code>PasswordEncoder</code>.</li>
  <li><strong>Observer:</strong> <code>ApplicationEventPublisher</code> and <code>@EventListener</code> / <code>@TransactionalEventListener</code>.</li>
  <li><strong>Decorator / Adapter:</strong> <code>BeanWrapper</code>, <code>HttpServletRequestWrapper</code>, <code>HandlerAdapter</code>.</li>
</ul>
<p>To eliminate the fee <code>switch</code> while honoring the <strong>Open/Closed Principle (OCP)</strong>, declare a <code>CommissionStrategy</code> interface with a typed discriminator (<code>PaymentMethod</code>) and inject <code>List&lt;CommissionStrategy&gt;</code> into a registry/facade that builds a map in the constructor (far safer than injecting <code>Map&lt;String, CommissionStrategy&gt;</code>, which couples to bean names).</p>
<pre><code>public interface CommissionStrategy {
  PaymentMethod supports();
  Money calculate(Money amount);
}

@Service
public class CommissionCalculator {
  private final Map&lt;PaymentMethod, CommissionStrategy&gt; strategies;

  public CommissionCalculator(List&lt;CommissionStrategy&gt; list) {
    this.strategies = list.stream().collect(Collectors.toMap(
        CommissionStrategy::supports, Function.identity()));
  }

  public Money calculate(PaymentMethod method, Money amount) {
    var strategy = Optional.ofNullable(strategies.get(method))
        .orElseThrow(() -&gt; new UnsupportedPaymentException(method));
    return strategy.calculate(amount);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Injecting <code>List&lt;Strategy&gt;</code> and indexing by a domain <code>enum</code> fails fast at startup (<code>IllegalStateException</code> from <code>toMap</code>) if two strategies accidentally claim the same payment method, and lets you add new payment methods simply by introducing a new <code>@Component</code> without touching <code>CommissionCalculator</code>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Using <code>Map&lt;String, CommissionStrategy&gt;</code> and coupling business logic to exact bean names (e.g., <code>"walletCommissionStrategy"</code>): a routine class rename silently breaks production.
</div>
""",
        },
        {
            "id": "sol-006",
            "q_id": "q-006",
            "num": "S06 (1.6):",
            "short_num": "S06",
            "title": "Constructor Injection vs. Field Injection vs. Setter Injection",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The Spring team itself officially recommends <strong>Constructor Injection</strong> for all mandatory dependencies and discourages field-level <code>@Autowired</code>. As an architect, banning Field Injection rests on five objective engineering guarantees:</p>
<ul>
  <li><strong>Immutability and thread safety:</strong> Allows marking dependencies <code>private final</code>, guaranteeing safe publication under the Java Memory Model (JMM) and preventing accidental mutation.</li>
  <li><strong>Always-valid object state:</strong> It becomes impossible to instantiate the service with missing mandatory dependencies; the compiler enforces the contract.</li>
  <li><strong>Container-free testability:</strong> Unit tests instantiate the class with <code>new OrderService(repoMock, clock)</code> in milliseconds, with no reflection or <code>@SpringBootTest</code>.</li>
  <li><strong>Surfacing SRP violations:</strong> A constructor with 7 or 8 parameters makes it painfully obvious that the class has too many responsibilities and should be decomposed; Field Injection hides that smell.</li>
  <li><strong>Fail-fast on circular dependencies:</strong> Constructor injection exposes dependency cycles immediately at startup instead of masking them.</li>
</ul>
<pre><code>@Service
public class InvoiceService {
  private final InvoiceRepository repository;
  private final TaxCalculator taxCalculator;
  private final ObjectProvider&lt;AuditHook&gt; optionalAudit;

  // No @Autowired needed when there is a single constructor
  public InvoiceService(InvoiceRepository repository,
      TaxCalculator taxCalculator,
      ObjectProvider&lt;AuditHook&gt; optionalAudit) {
    this.repository = repository;
    this.taxCalculator = taxCalculator;
    this.optionalAudit = optionalAudit;
  }
}</code></pre>
<p><strong>When is Setter Injection acceptable?</strong> Strictly for genuinely optional dependencies with a sensible default or dependencies that may be reconfigured at runtime (though even for optional collaborators, injecting <code>Optional&lt;T&gt;</code> or <code>ObjectProvider&lt;T&gt;</code> via the constructor is usually preferred to preserve immutability).</p>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  To address the team's "boilerplate" concern, adopt a clean policy with Lombok (<code>@RequiredArgsConstructor</code>, with care around inheritance and qualifiers) or rely on IDE-generated constructors and Java <code>record</code>s for simple immutable components. Enforce the rule automatically in CI with ArchUnit (<code>GeneralCodingRules.NO_CLASSES_SHOULD_USE_FIELD_INJECTION</code>).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Saying Field Injection "is faster" or "is just as testable with <code>@InjectMocks</code>." Relying on <code>@InjectMocks</code> depends on fragile reflection that silently leaves new dependencies <code>null</code> when the service evolves.
</div>
""",
        },
        {
            "id": "sol-007",
            "q_id": "q-007",
            "num": "S07 (1.7):",
            "short_num": "S07",
            "title": "Circular Dependencies in Spring Boot 3 and Architectural Refactoring",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Since Spring Boot 2.6 and by default in Spring Boot 3.x, <code>spring.main.allow-circular-references=false</code>. This is deliberate: a cycle between <code>OrderService</code> and <code>BillingService</code> signals <strong>bidirectional coupling</strong> that breaks the directed acyclic graph (DAG) of modules, complicates isolated testing, and forces Spring to expose half-initialized early references that can collide with AOP proxies.</p>
<p>Setting <code>allow-circular-references=true</code> or placing <code>@Lazy</code> on a constructor does not fix the design—it merely hides the architectural defect and, with <code>@Lazy</code>, defers failures to first invocation in production. The three real architectural ways to break the cycle are:</p>
<ol>
  <li><strong>Extract a collaborator / coordinator (Structural refactoring):</strong> Pull shared logic into a third service (<code>PricingPolicy</code> or <code>OrderCheckoutFacade</code>) that orchestrates both without them knowing about each other.</li>
  <li><strong>Dependency Inversion (DIP):</strong> Define a narrow interface in the consuming module and implement it outside, breaking the package/module cycle.</li>
  <li><strong>Decouple via Domain Events:</strong> <code>OrderService</code> publishes <code>OrderConfirmedEvent</code>, and <code>BillingService</code> reacts as a listener without <code>OrderService</code> ever depending on <code>BillingService</code>.</li>
</ol>
<pre><code>// Before: OrderService &lt;-&gt; BillingService (cycle)
// After: OrderService publishes an event; BillingService listens
@Service
public class OrderService {
  private final OrderRepository orders;
  private final ApplicationEventPublisher events;

  public OrderService(OrderRepository orders,
      ApplicationEventPublisher events) {
    this.orders = orders;
    this.events = events;
  }

  @Transactional
  public OrderId confirm(OrderId id) {
    Order order = orders.findByIdOrThrow(id);
    order.confirm();
    events.publishEvent(new OrderConfirmedEvent(id, order.total()));
    return id;
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Choose <strong>service/facade extraction</strong> when you need an immediate synchronous response (e.g., validating credit before confirming), and <strong>domain events</strong> when the reaction is a decoupled side effect (e.g., generating an invoice after order confirmation). Enforce cycle-free modules in CI with ArchUnit (<code>slices().matching("..(*)..").should().beFreeOfCycles()</code>).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing <code>spring.main.allow-circular-references=true</code> as a permanent fix or suggesting a switch to Setter/Field Injection "because Spring resolves it with its three internal caches." That signals weak modular design instincts and tolerance for structural debt.
</div>
""",
        },
        {
            "id": "sol-008",
            "q_id": "q-008",
            "num": "S08 (1.8):",
            "short_num": "S08",
            "title": "Typed Configuration with @ConfigurationProperties, Validation & PropertySources",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Scattering <code>@Value</code> across the codebase duplicates magic keys, prevents cohesive grouping, lacks full relaxed binding and structured validation by default, and makes testing harder. The Spring Boot 3 + Java 21 standard is <code>@ConfigurationProperties</code> bound to an <strong>immutable Java <code>record</code></strong> paired with <code>@Validated</code> (Jakarta Bean Validation).</p>
<ul>
  <li><strong>Guaranteed fail-fast:</strong> If a required property is missing or malformed (invalid URL, negative timeout), Spring aborts startup immediately with <code>BindValidationException</code> before the pod ever receives traffic.</li>
  <li><strong>PropertySources precedence (highest to lowest in Spring Boot):</strong> (1) CLI arguments (<code>--server.port=...</code>) &rarr; (2) <code>SPRING_APPLICATION_JSON</code> &rarr; (3) JVM system properties (<code>-D...</code>) &rarr; (4) OS environment variables (ideal for Kubernetes/12-Factor) &rarr; (5) External <code>application-{profile}.yml</code> outside the JAR / <code>spring.config.import</code> (ConfigMaps/Secrets/Vault) &rarr; (6) Packaged <code>application-{profile}.yml</code> &rarr; (7) Default <code>application.yml</code>.</li>
</ul>
<pre><code>@Validated
@ConfigurationProperties(prefix = "payments.gateway")
public record PaymentGatewayProperties(
    @NotNull URI baseUrl,
    @NotBlank String apiKey,
    @DurationMin(millis = 100) @NotNull Duration timeout,
    @Min(1) @Max(5) int maxRetries
) {
  public PaymentGatewayProperties {
    if (timeout == null) timeout = Duration.ofSeconds(3);
  }
}

// Clean registration in a @Configuration class:
@EnableConfigurationProperties(PaymentGatewayProperties.class)</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Never commit secrets into <code>application-prod.yml</code> inside the repository. Combine minimal profiles with environment variables or <code>spring.config.import=configtree:/etc/secrets/</code> in Kubernetes to mount secrets as volumes while keeping the exact same immutable artifact across environments.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Forgetting to include <code>spring-boot-starter-validation</code> on the classpath (without Hibernate Validator present, <code>@Validated</code> silently does nothing) or using <code>@ConfigurationPropertiesScan</code> without controlling which packages it scans.
</div>
""",
        },
        {
            "id": "sol-009",
            "q_id": "q-009",
            "num": "S09 (1.9):",
            "short_num": "S09",
            "title": "Spring AOP vs. AspectJ Weaving: Limits, Performance, and Use Cases",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In this scenario, we must draw a clear boundary between what Spring AOP can handle and what requires AspectJ or explicit design:</p>
<table>
  <thead>
    <tr><th>Dimension</th><th>Spring AOP (Proxy-based)</th><th>AspectJ (CTW / LTW)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Supported Join Points</strong></td><td>Only public/non-final method executions on Spring beans.</td><td>Private/static methods, constructors, field access, and objects instantiated with <code>new</code>.</td></tr>
    <tr><td><strong>Self-invocation</strong></td><td>Does not intercept internal calls on <code>this</code>.</td><td>Intercepts them because bytecode is woven directly.</td></tr>
    <tr><td><strong>Runtime Overhead</strong></td><td>Proxy creation at startup + interceptor chain dispatch (reflection/MethodProxy).</td><td>Near-zero (code injected directly into bytecode); higher build or JVM agent complexity.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Auditing and idempotency at service boundaries:</strong> A great fit for Spring AOP using <strong>explicit custom annotations</strong> (e.g., <code>@Audited</code>, <code>@Idempotent</code>) rather than opaque package-based pointcuts.</li>
  <li><strong>JPA entity constructors and private methods:</strong> Impossible with Spring AOP because Hibernate instantiates JPA entities via <code>new</code> (they are not Spring beans). This requires AspectJ CTW/LTW—or better yet, <strong>JPA EntityListeners / Hibernate Envers</strong> for entity auditing.</li>
  <li><strong>50k req/s calculation engine:</strong> Avoid AOP on fine-grained hot paths; the overhead of <code>ProceedingJoinPoint</code> and argument array allocation hurts p99 latency and GC pressure.</li>
</ul>
<pre><code>@Aspect
@Component
public class AuditAspect {
  private final AuditRecorder recorder;

  public AuditAspect(AuditRecorder recorder) {
    this.recorder = recorder;
  }

  @Around("@annotation(audited)")
  public Object recordAudit(ProceedingJoinPoint pjp, Audited audited)
      throws Throwable {
    Object result = pjp.proceed();
    recorder.record(audited.action(), pjp.getSignature().getName());
    return result;
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Restrict AOP to orthogonal <em>cross-cutting concerns</em> (metrics, tracing, security, idempotency, auditing) anchored to visible method annotations. Never hide business rules (discounts, domain validations) inside an <code>@Aspect</code>: it violates the principle of least surprise and turns debugging into a nightmare.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing AspectJ Load-Time Weaving (<code>-javaagent:aspectjweaver.jar</code>) without mentioning its startup impact, container classloader complexity, partial Native Image incompatibility, and ongoing maintenance friction for the team.
</div>
""",
        },
        {
            "id": "sol-010",
            "q_id": "q-010",
            "num": "S10 (1.10):",
            "short_num": "S10",
            "title": "Spring AOT and GraalVM Native Image: Trade-offs vs. JVM JIT",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> As Principal Architect, I would advise against a blanket migration of all 30 microservices to GraalVM Native Image. Spring Boot 3 introduces the <strong>Spring AOT</strong> engine, which analyzes the <code>ApplicationContext</code> at build time, evaluates <code>@Conditional</code> rules, generates Java source code for bean registration, and emits <code>RuntimeHints</code> (reflection, proxies, resources, serialization) so GraalVM can compile a native binary under the <em>closed-world</em> assumption.</p>
<table>
  <thead>
    <tr><th>Criterion</th><th>Traditional JVM (JIT + G1/ZGC)</th><th>GraalVM Native Image (AOT)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Startup Time</strong></td><td>1.5 – 6 s (improvable to ~0.8 s with AppCDS / Leyden).</td><td><strong>40 – 120 ms</strong> (ideal for scale-to-zero / serverless).</td></tr>
    <tr><td><strong>Memory Footprint (RSS)</strong></td><td>Higher (metaspace, JIT code cache, heap).</td><td><strong>50–70% lower</strong> for small/medium services.</td></tr>
    <tr><td><strong>Peak Throughput &amp; p99 Latency</strong></td><td><strong>Superior</strong> thanks to speculative JIT optimizations and ZGC/G1.</td><td>Lower peak throughput (unless using Enterprise PGO) and simpler GC (Serial/basic G1).</td></tr>
    <tr><td><strong>CI/CD Build &amp; Observability</strong></td><td>Fast builds (~30 s), mature JFR/profilers/heap dumps.</td><td>Heavy builds (3–8 min, 6–12 GB RAM), limited debugging and APM agent support.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Where Native Image DOES shine:</strong> Scale-to-zero Lambda/Cloud Run workloads, CLI tools, lightweight API Gateways, or edge microservices with highly elastic horizontal scaling and low per-request CPU intensity.</li>
  <li><strong>Where to stay on the JVM (tuned with CDS/Virtual Threads):</strong> Long-running, high-throughput services, CPU-intensive data processing, or stacks relying on dynamic libraries not yet AOT-ready.</li>
</ul>
<pre><code>// Explicit hint registration when using dynamic reflection in Native
public class CustomRuntimeHints implements RuntimeHintsRegistrar {
  @Override
  public void registerHints(RuntimeHints hints, ClassLoader cl) {
    hints.reflection().registerType(
        LegacyPayload.class,
        MemberCategory.INVOKE_DECLARED_CONSTRUCTORS,
        MemberCategory.INVOKE_PUBLIC_METHODS);
    hints.resources().registerPattern("templates/*.json");
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Before paying the operational tax of Native Image, evaluate middle-ground options in Spring Boot 3.3+ such as <strong>CDS (Class Data Sharing)</strong> combined with Spring AOT on the JVM and <strong>CRaC (Coordinated Restore at Checkpoint)</strong>: they cut startup time by 40–80% while keeping peak JIT performance and the full JVM tooling/agent ecosystem.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Claiming that GraalVM Native Image is "always faster than the JVM." Confusing <em>startup time</em> with <em>sustained throughput and tail latency under load</em> is a classic Staff/Principal interview mistake.
</div>
""",
        },
    ],
}

MODULE_CLEAN_HEXAGONAL_DDD = {
    "id": "clean-hexagonal-ddd",
    "num": "2",
    "name": "Clean Architecture, Hexagonal, DDD & Modulith",
    "tag": "Q11–Q20 · Architecture & DDD",
    "description": (
        "Learn to decouple business rules from Spring Boot and JPA technical details, "
        "model Aggregates and Domain Events with DDD rigor, structure modular monoliths with "
        "Spring Modulith, and evolve legacy systems toward clean architectures without stalling the business."
    ),
    "questions": [
        {
            "id": "q-011",
            "sol_id": "sol-011",
            "num": "Q11 (2.1):",
            "short_num": "Q11",
            "title": "Hexagonal Architecture in Spring Boot Without Polluting the Domain",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "You are designing a subscription core with complex business rules expected to evolve "
                "over 8+ years. You want to apply Hexagonal Architecture (Ports &amp; Adapters) in "
                "Spring Boot 3 without importing <code>org.springframework.*</code> or "
                "<code>jakarta.persistence.*</code> inside the domain package. How do you organize "
                "packages, transactions, and bean wiring?"
            ),
            "focus_points": [
                "Clear separation: domain (entities, value objects, domain services), application (use cases, inbound and outbound ports), and infrastructure (REST, JPA, Kafka adapters, config).",
                "Wiring use cases via @Configuration (@Bean) classes in infrastructure instead of annotating domain classes with @Service.",
                "Managing transactional boundaries without coupling the pure domain to @Transactional.",
            ],
            "interviewer_signal": (
                "Evaluates whether you can apply Hexagonal Architecture pragmatically in Spring Boot "
                "without turning the codebase into a bureaucratic maze of pointless interfaces."
            ),
        },
        {
            "id": "q-012",
            "sol_id": "sol-012",
            "num": "Q12 (2.2):",
            "short_num": "Q12",
            "title": "Modular Monolith vs. Microservices: Decision Criteria",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "A B2B startup with 10 backend engineers (2 squads) is building a greenfield fintech "
                "product. The Engineering Manager proposes launching 12 Spring Boot microservices on "
                "day one 'to scale like Netflix.' How do you make the case for a Modular Monolith, "
                "and when would you justify splitting into microservices?"
            ),
            "focus_points": [
                "Organizational alignment (Conway's Law and Team Topologies) and domain maturity (Bounded Context boundaries are still uncertain).",
                "The Microservices Premium: network latency, eventual consistency, distributed observability, CI/CD overhead, contract governance, and on-call burden.",
                "Objective extraction triggers: asymmetric scaling needs, independent deployment autonomy for multiple teams, security/compliance isolation, or heterogeneous tech stacks.",
            ],
            "interviewer_signal": (
                "Looks for business judgment and Staff-level maturity: choosing the simplest topology "
                "that fits current organizational scale while preserving future optionality."
            ),
        },
        {
            "id": "q-013",
            "sol_id": "sol-013",
            "num": "Q13 (2.3):",
            "short_num": "Q13",
            "title": "Spring Modulith: Module Boundaries, Verification, and Persistent Events",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your team decided to build a Modular Monolith in Spring Boot 3.3 with "
                "<code>orders</code>, <code>inventory</code>, and <code>notifications</code> modules, "
                "but you worry that within six months developers will inject repositories across "
                "modules and create a 'Big Ball of Mud.' How does Spring Modulith enforce encapsulation, "
                "isolated testing, and reliable inter-module communication?"
            ),
            "focus_points": [
                "Package convention (public API at module root vs. encapsulated internal subpackages) and automated verification with ApplicationModules.of(...).verify().",
                "Decoupled event-driven communication via @ApplicationModuleListener (async + AFTER_COMMIT + new transaction).",
                "Event Publication Registry (event_publication table) as a built-in Transactional Outbox implementation inside the monolith.",
            ],
            "interviewer_signal": (
                "Verifies hands-on knowledge of Spring Modulith as a practical evolutionary "
                "architecture tool, especially CI verification and event reliability."
            ),
        },
        {
            "id": "q-014",
            "sol_id": "sol-014",
            "num": "Q14 (2.4):",
            "short_num": "Q14",
            "title": "Designing DDD Aggregates with Spring Data JPA and Avoiding Anemic Models",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "In an e-commerce platform, the JPA <code>Order</code> entity has direct "
                "<code>@ManyToOne</code> associations to <code>Customer</code>, <code>Product</code>, "
                "and <code>Warehouse</code>, public getters/setters on every field, and all business "
                "logic stuffed into <code>OrderService</code>. Transactions lock 5 tables and invariants "
                "are breaking. How do you redesign the Aggregate using tactical DDD principles?"
            ),
            "focus_points": [
                "Aggregate design rules (Vaughn Vernon): protect true invariants, design small aggregates, reference other aggregates by ID/Value Object, and use eventual consistency across aggregates.",
                "One repository per Aggregate Root; state encapsulation by replacing public setters with ubiquitous-language behavior methods.",
                "Optimistic concurrency control (@Version) and protecting internal collections.",
            ],
            "interviewer_signal": (
                "Evaluates whether you understand DDD beyond buzzwords: transactional boundaries, "
                "invariants, and pairing JPA without dragging massive entity graphs into memory."
            ),
        },
        {
            "id": "q-015",
            "sol_id": "sol-015",
            "num": "Q15 (2.5):",
            "short_num": "Q15",
            "title": "Domain Entities vs. JPA Entities vs. DTOs: Pragmatic Mapping Boundaries",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "A team is sharply divided: half insists on strictly separating pure Domain Model, "
                "JPA Entity, and REST DTOs (with MapStruct at every boundary) across all 20 modules; "
                "the other half wants to expose JPA entities directly in <code>@RestController</code>s. "
                "Where do you draw the line as an architect?"
            ),
            "focus_points": [
                "Why you must NEVER expose JPA entities on a REST API (mass assignment, LazyInitializationException, coupling external contracts to the DB schema).",
                "When to separate Domain Entity from JPA Entity (complex Core Domain, inheritance/polymorphism awkward in JPA, multiple persistence stores).",
                "When to accept a pragmatic JPA-annotated domain model (Supporting Subdomains or CRUD) to avoid over-engineering and low-value double mapping.",
            ],
            "interviewer_signal": (
                "Measures architectural pragmatism: avoiding both the negligence of leaking JPA "
                "entities and the dogmatism of duplicating classes for trivial CRUD."
            ),
        },
        {
            "id": "q-016",
            "sol_id": "sol-016",
            "num": "Q16 (2.6):",
            "short_num": "Q16",
            "title": "Domain Events in Spring with @TransactionalEventListener and Its Pitfalls",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "When saving a <code>LoanApplication</code> aggregate (extending "
                "<code>AbstractAggregateRoot</code>), you publish a <code>LoanApprovedEvent</code> "
                "consumed by two listeners annotated with <code>@TransactionalEventListener(phase = AFTER_COMMIT)</code>: "
                "one sends an email and the other updates an audit table in the same database. In "
                "production, the audit table is never updated and events vanish whenever a pod restarts. Why?"
            ),
            "focus_points": [
                "Classic AFTER_COMMIT pitfall: the original transaction has already committed, so any DB write inside the listener requires @Transactional(propagation = REQUIRES_NEW).",
                "Event loss risk: ApplicationEventPublisher is in-memory; if the listener fails or the pod crashes after commit, the event is permanently lost.",
                "Robust solution for critical side effects: Transactional Outbox / Spring Modulith Event Publication Registry plus idempotent consumers.",
            ],
            "interviewer_signal": (
                "Detects real production experience: knowing the REQUIRES_NEW subtlety in "
                "AFTER_COMMIT and the difference between in-memory events and guaranteed delivery."
            ),
        },
        {
            "id": "q-017",
            "sol_id": "sol-017",
            "num": "Q17 (2.7):",
            "short_num": "Q17",
            "title": "Anti-Corruption Layer (ACL) Pattern for a Legacy SOAP/ERP System",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Your new Spring Boot billing microservice must integrate with a 15-year-old SOAP ERP "
                "whose XML payloads contain cryptic status codes (<code>COD_EST_04</code>), timezone-less "
                "<code>YYYYMMDD</code> dates, and business errors returned with HTTP 200. How do you "
                "design a clean Anti-Corruption Layer (ACL) that protects your Bounded Context?"
            ),
            "focus_points": [
                "Complete isolation behind an Outbound Port expressed in your domain's Ubiquitous Language.",
                "ACL building blocks: transport client (WebServiceTemplate/RestClient), bidirectional model translator, and error translator mapping technical/legacy codes to domain exceptions.",
                "Resilience at the adapter boundary (timeouts, circuit breaker) and contract/WireMock testing without depending on the live ERP.",
            ],
            "interviewer_signal": (
                "Evaluates strategic DDD discipline to prevent legacy technical debt from leaking "
                "into the domain model of newly built services."
            ),
        },
        {
            "id": "q-018",
            "sol_id": "sol-018",
            "num": "Q18 (2.8):",
            "short_num": "Q18",
            "title": "Zero-Downtime Strangler Fig Migration of a Legacy Spring Monolith",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "You need to extract the 'Inventory Management' module (which shares tables and "
                "transactions with the rest of an older Spring MVC monolith) into a new Spring Boot 3 "
                "service operating 24/7 with zero maintenance window and no consistency loss. Design "
                "the step-by-step Strangler Fig migration strategy."
            ),
            "focus_points": [
                "Interception layer: introduce an API Gateway / Reverse Proxy (Spring Cloud Gateway / Envoy) in front of the monolith to route progressively by path/capability.",
                "Safe production validation: Dark Launch / Shadow Traffic (compare outputs without impacting users) and Canary Releases.",
                "The real challenge (data): why application-level Dual-Write leads to silent drift, and how to use CDC (Debezium + Outbox) or phased cutover (reads first, then write authority).",
            ],
            "interviewer_signal": (
                "Distinguishes architects who have led real migrations: 80% of the risk lies in "
                "transitioning data ownership and safe rollback, not in the REST layer."
            ),
        },
        {
            "id": "q-019",
            "sol_id": "sol-019",
            "num": "Q19 (2.9):",
            "short_num": "Q19",
            "title": "Clean Architecture vs. Vertical Slice Architecture in Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "In a traditional Spring Boot project organized by technical layers (<code>controller/</code>, "
                "<code>service/</code>, <code>repository/</code>, <code>dto/</code>), every feature "
                "touches 6 packages and triggers constant merge conflicts across squads. How do you "
                "compare Clean/Hexagonal Architecture with Vertical Slice Architecture, and how can "
                "you combine them?"
            ),
            "focus_points": [
                "Horizontal coupling across technical layers vs. high cohesion per use case / feature (Vertical Slice).",
                "Vertical Slice strengths: each feature picks the right level of complexity (direct SQL/jOOQ for complex reads, rich DDD for critical commands) and minimizes team merge conflicts.",
                "Risks of ungoverned Vertical Slices (duplicating core business rules) and the hybrid approach (per-use-case slices sharing a rich domain core).",
            ],
            "interviewer_signal": (
                "Evaluates fluency in modern architectural styles and the judgment to avoid uniform "
                "abstractions where they add friction (especially between reads and writes)."
            ),
        },
        {
            "id": "q-020",
            "sol_id": "sol-020",
            "num": "Q20 (2.10):",
            "short_num": "Q20",
            "title": "Shared Kernel vs. Corporate Libraries: Controlling Distributed Coupling",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "In a 15-microservice Spring Boot estate, a shared Maven artifact "
                "<code>acme-common-domain</code> holds all JPA entities, DTOs, events, and shared "
                "utilities. Every minor change forces all 15 services to be rebuilt and redeployed "
                "in lockstep (a distributed monolith). What belongs in shared libraries, and how do "
                "you redesign the contracts?"
            ),
            "focus_points": [
                "Distinction between pure technical platform libraries (observability, security, HTTP starters with zero business model) and a DDD Shared Kernel (rare and tightly scoped).",
                "The anti-pattern of sharing JPA entities or full domain models across microservices.",
                "Contract governance: versioned schemas (OpenAPI, Avro/Protobuf with Schema Registry), backward/forward compatibility, and the Expand-and-Contract pattern.",
            ],
            "interviewer_signal": (
                "Measures multi-team governance judgment: distinguishing healthy technical reuse "
                "from lethal business-model coupling."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-011",
            "q_id": "q-011",
            "num": "S11 (2.1):",
            "short_num": "S11",
            "title": "Hexagonal Architecture in Spring Boot Without Polluting the Domain",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The goal of Hexagonal Architecture (Ports &amp; Adapters) is to ensure dependencies <strong>always point inward</strong> (toward the domain), keeping business rules in pure Java—framework-independent and verifiable with millisecond unit tests.</p>
<ul>
  <li><strong>Package layout (or Maven/Gradle submodules):</strong>
    <code>domain/</code> (pure entities, Value Objects, policies),
    <code>application/port/in/</code> (use-case interfaces),
    <code>application/port/out/</code> (persistence/notification interfaces),
    <code>application/service/</code> (pure Java use-case implementations),
    <code>infrastructure/adapter/in/web/</code> (<code>@RestController</code>),
    <code>infrastructure/adapter/out/persistence/</code> (JPA + adapter), and
    <code>infrastructure/config/</code> (Spring bean wiring).</li>
  <li><strong>Wiring without <code>@Service</code> in the domain:</strong> The <code>infrastructure/config</code> layer registers use-case beans explicitly using <code>@Bean</code>.</li>
  <li><strong>Clean transactional boundary:</strong> Rather than polluting the domain with <code>@Transactional</code>, wrap the use case with a transactional decorator in infrastructure or apply <code>@Transactional</code> at an application facade/adapter (or pragmatically allow <code>@Transactional</code> only in <code>application</code>, never in <code>domain</code>).</li>
</ul>
<pre><code>// Application layer (pure Java, zero Spring/JPA imports)
public class CancelSubscriptionUseCase implements CancelSubscriptionPort {
  private final SubscriptionRepositoryPort repo;
  public CancelSubscriptionUseCase(SubscriptionRepositoryPort repo) {
    this.repo = repo;
  }
  public void cancel(SubscriptionId id, Reason reason) {
    var sub = repo.findById(id).orElseThrow();
    sub.cancel(reason); // Business rule lives in the domain
    repo.save(sub);
  }
}

// Infrastructure/config layer (Wiring + transactional boundary)
@Configuration
public class SubscriptionBeanConfig {
  @Bean
  CancelSubscriptionPort cancelSubscriptionPort(
      SubscriptionRepositoryPort repo, TransactionTemplate tx) {
    var useCase = new CancelSubscriptionUseCase(repo);
    return (id, r) -&gt; tx.executeWithoutResult(s -&gt; useCase.cancel(id, r));
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  In medium-to-large projects, separate Maven/Gradle modules per layer let the compiler enforce zero Spring leaks into the domain; in single-module projects, enforce the same rule with <strong>ArchUnit</strong> in CI. Also remember: you don't need an inbound port interface when there is only a single implementation and no multiple inbound adapters, unless you intentionally want an explicit boundary contract.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Calling a project "Hexagonal" while still annotating classes in the <code>domain</code> package with <code>@Entity</code>, <code>@Table</code>, and <code>@OneToMany</code> and sprinkling <code>@Service</code> everywhere—that is just layered architecture with renamed folders.
</div>
""",
        },
        {
            "id": "sol-012",
            "q_id": "q-012",
            "num": "S12 (2.2):",
            "short_num": "S12",
            "title": "Modular Monolith vs. Microservices: Decision Criteria",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> For a 10-engineer startup (2 squads) building a greenfield product, launching 12 microservices on day one is a severe strategic mistake. As Martin Fowler's <em>MonolithFirst</em> principle highlights, Bounded Context boundaries are still being discovered early on: fixing a wrong boundary inside a Modular Monolith is a package refactor; fixing it across microservices means distributed data migrations, API versioning, and weeks of coordination.</p>
<table>
  <thead>
    <tr><th>Dimension</th><th>Modular Monolith (Recommended Today)</th><th>Microservices (When Scale Demands It)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Organization (Conway's Law)</strong></td><td>1–4 teams; healthy ratio (&gt;5 engineers per deployable artifact).</td><td>Multiple autonomous teams (25+ devs) with independent release cadences.</td></tr>
    <tr><td><strong>Operational Complexity</strong></td><td>1 CI/CD pipeline, local ACID transactions, straightforward debugging.</td><td>Service discovery, distributed tracing, Sagas, network latency, contract governance.</td></tr>
    <tr><td><strong>Domain Evolution</strong></td><td>Fast refactoring as the fintech domain model matures.</td><td>High cost to move responsibilities across service boundaries.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Objective criteria for extracting a microservice later:</strong>
    (1) <strong>Asymmetric scaling:</strong> e.g., a risk-scoring engine or webhook ingestion service facing 50x traffic spikes compared to the rest;
    (2) <strong>Security/compliance isolation:</strong> isolating PCI-DSS cardholder scope into a minimal auditable service;
    (3) <strong>Organizational deployment autonomy:</strong> too many teams contending on the same release train;
    (4) <strong>Genuine polyglot needs:</strong> a Python ML service running alongside a Spring Boot core.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Building a <strong>disciplined Modular Monolith</strong> (module boundaries verified via Spring Modulith/ArchUnit, logically separated DB schemas per module, and internal event communication) gives you monolith velocity today while keeping the cost of extracting a microservice low once a measurable business driver emerges.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Justifying microservices with "it's cleaner" or "to scale like Netflix" without analyzing team size or operational cost. If a team cannot maintain clean boundaries inside a modular monolith, microservices will only produce a far more expensive and fragile <em>distributed monolith</em>.
</div>
""",
        },
        {
            "id": "sol-013",
            "q_id": "q-013",
            "num": "S13 (2.3):",
            "short_num": "S13",
            "title": "Spring Modulith: Module Boundaries, Verification, and Persistent Events",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> <strong>Spring Modulith</strong> provides first-class support in Spring Boot 3 for designing, verifying, and evolving modular monoliths without sliding into a <em>Big Ball of Mud</em>. It combines package conventions, ArchUnit-backed static verification, and reliable transactional internal messaging.</p>
<ul>
  <li><strong>Strict module encapsulation:</strong> Each direct subpackage under the application's root package (<code>com.acme.orders</code>, <code>com.acme.inventory</code>) represents a module. Types in the module's root package form its <strong>public API</strong> (DTOs, facade services, events), while any nested subpackage (<code>com.acme.inventory.internal</code>) is private and inaccessible to other modules.</li>
  <li><strong>Architectural verification in CI:</strong> A JUnit test runs <code>ApplicationModules.of(App.class).verify()</code>, failing the build if any module imports another module's internal types or introduces cyclic dependencies. It can also auto-generate C4/PlantUML architecture diagrams (<code>Documenter</code>).</li>
  <li><strong>Reliable communication via the Event Publication Registry:</strong> Annotating a listener with <code>@ApplicationModuleListener</code> (which composes <code>@Async</code> + <code>@Transactional(REQUIRES_NEW)</code> + <code>@TransactionalEventListener</code>) alongside a persistence starter (JPA/JDBC) records every event in the <code>event_publication</code> table <strong>within the publisher's transaction</strong>, marks it complete once handled, and retries incomplete publications after a restart.</li>
</ul>
<pre><code>// 1. Architectural verification test in CI
class ModularityTests {
  @Test
  void verifiesModularStructure() {
    ApplicationModules.of(ShopApplication.class).verify();
  }
}

// 2. Decoupled, persistent listener in the inventory module
@Component
class InventoryEventHandler {
  @ApplicationModuleListener
  void on(OrderPlacedEvent event) {
    // Runs in a new transaction after the orders commit
    reserveStock(event.orderId(), event.items());
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Spring Modulith also lets you <strong>externalize events</strong> to Kafka or RabbitMQ by annotating the event with <code>@Externalized("orders.placed")</code> and test a single module in full isolation with <code>@ApplicationModuleTest</code> and <code>Scenario</code>. This turns any future extraction into a standalone microservice into a controlled, incremental step.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Enabling the Event Publication Registry without configuring a <strong>retry and cleanup/purge policy</strong> for completed events (<code>IncompleteEventPublications</code> / <code>CompletedEventPublications</code>): the <code>event_publication</code> table will grow unbounded and degrade database performance.
</div>
""",
        },
        {
            "id": "sol-014",
            "q_id": "q-014",
            "num": "S14 (2.4):",
            "short_num": "S14",
            "title": "Designing DDD Aggregates with Spring Data JPA and Avoiding Anemic Models",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> In DDD, an <strong>Aggregate</strong> is not a graph of tables linked by JPA foreign keys—it is a <strong>transactional consistency boundary</strong> that enforces real business invariants. The original design fails because it locks multiple aggregates in one transaction (causing lock contention and N+1 queries) and uses an <em>Anemic Domain Model</em> where public setters allow anyone to mutate state and bypass business rules.</p>
<ul>
  <li><strong>Four practical Aggregate design rules (Vaughn Vernon):</strong>
    (1) Model true invariants inside the boundary (e.g., <code>Order</code> + its <code>OrderLine</code>s to keep the order total consistent);
    (2) Keep aggregates small;
    (3) <strong>Reference other aggregates strictly by ID</strong> (<code>CustomerId</code>, <code>ProductId</code>), never via <code>@ManyToOne</code> across aggregate boundaries;
    (4) Use eventual consistency (domain events) to update other aggregates (such as reserving stock).</li>
  <li><strong>Rich Model + Optimistic Concurrency:</strong> Remove public setters, expose ubiquitous-language behavior methods (<code>addItem()</code>, <code>confirm()</code>), return unmodifiable collections, and guard the Aggregate Root with <code>@Version</code>.</li>
</ul>
<pre><code>@Entity
@Table(name = "orders")
public class Order {
  @Id private UUID id;
  @Version private Long version;
  @Embedded private CustomerId customerId; // Reference by ID, not @ManyToOne
  @Enumerated(EnumType.STRING) private OrderStatus status;
  @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
  @JoinColumn(name = "order_id")
  private List&lt;OrderLine&gt; lines = new ArrayList&lt;&gt;();

  protected Order() {} // Required by JPA

  public void addItem(ProductId productId, int qty, Money unitPrice) {
    if (status != OrderStatus.DRAFT) {
      throw new IllegalStateException("Only DRAFT orders accept line items");
    }
    this.lines.add(new OrderLine(productId, qty, unitPrice));
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Maintain one repository per Aggregate Root (<code>OrderRepository</code>; never <code>OrderLineRepository</code>). When a UI view needs orders alongside customer names, do not break aggregate boundaries by adding <code>@ManyToOne</code>—serve the read via a dedicated <strong>DTO projection / read query (lightweight CQRS)</strong>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Putting Lombok's <code>@Data</code> on JPA entities or exposing <code>getLines()</code> returning the mutable internal list (allowing callers to add line items while bypassing Aggregate Root invariants and breaking <code>equals/hashCode</code> with Hibernate proxies).
</div>
""",
        },
        {
            "id": "sol-015",
            "q_id": "q-015",
            "num": "S15 (2.5):",
            "short_num": "S15",
            "title": "Domain Entities vs. JPA Entities vs. DTOs: Pragmatic Mapping Boundaries",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Neither extreme on the team is entirely right. An architect separates two boundaries with very different risk profiles:</p>
<ol>
  <li><strong>External API boundary (DTOs/Records vs. JPA Entities) — NON-negotiable:</strong> Never expose or accept JPA entities in <code>@RestController</code>s. Doing so invites <em>Mass Assignment</em> vulnerabilities, couples the REST contract to SQL schema changes, triggers <code>LazyInitializationException</code> or infinite JSON recursion, and leaks internal fields. Always use immutable Java <code>record</code>s as Request/Response DTOs.</li>
  <li><strong>Internal boundary (Domain Entity vs. JPA Entity) — Pragmatic decision by subdomain:</strong></li>
</ol>
<table>
  <thead>
    <tr><th>Module Context</th><th>Recommended Decision</th><th>Rationale</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Complex Core Domain</strong> (rich rules, polymorphism, multiple stores)</td><td><strong>Separate</strong> pure Domain Model and JPA Entity + MapStruct in the adapter.</td><td>Prevents Hibernate constraints (no-arg constructor, non-final classes, lazy proxies) from distorting the business model.</td></tr>
    <tr><td><strong>Supporting Subdomains / CRUD</strong> (catalogs, settings)</td><td><strong>Unify</strong> Domain Entity with JPA annotations (still keeping DTOs at the API boundary).</td><td>Avoids low-value double mapping, preserves Hibernate's automatic <em>dirty checking</em>, and speeds up delivery.</td></tr>
  </tbody>
</table>
<pre><code>// Immutable DTO at the REST boundary (always mandatory)
public record CreateOrderRequest(
    @NotNull UUID customerId,
    @NotEmpty List&lt;OrderItemDto&gt; items) {}

// Compile-time mapper (zero runtime reflection) with MapStruct
@Mapper(componentModel = "spring")
public interface OrderPersistenceMapper {
  OrderJpaEntity toJpa(Order domain);
  Order toDomain(OrderJpaEntity entity);
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Separating Domain Entities from JPA Entities carries a hidden Hibernate cost: you partially lose transparent <em>dirty checking</em> if you reconstruct the JPA entity on every save (which can trigger <code>DELETE</code> + <code>INSERT</code> on collections unless you merge into the managed instance or use JDBC/jOOQ). Use MapStruct (compile-time generated) instead of reflection-based mappers like ModelMapper.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Enabling <code>spring.jpa.open-in-view=true</code> (OSIV) to "fix" <code>LazyInitializationException</code> when serializing JPA entities in controllers: it holds database connections open across HTTP serialization and exhausts the connection pool under load.
</div>
""",
        },
        {
            "id": "sol-016",
            "q_id": "q-016",
            "num": "S16 (2.6):",
            "short_num": "S16",
            "title": "Domain Events in Spring with @TransactionalEventListener and Its Pitfalls",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> This scenario exposes the two most common production failures when using <code>@TransactionalEventListener(phase = AFTER_COMMIT)</code>:</p>
<ol>
  <li><strong>Why the audit table is never updated:</strong> During the <code>AFTER_COMMIT</code> phase, the original transaction has <strong>already committed</strong>, yet its transaction synchronization resources remain briefly bound to the thread. If the listener calls a JPA repository without explicitly declaring <code>@Transactional(propagation = Propagation.REQUIRES_NEW)</code>, Spring participates in an already-closed transaction and the writes are <strong>never flushed or committed</strong> (silently).</li>
  <li><strong>Why events are lost on pod restart:</strong> <code>ApplicationEventPublisher</code> and <code>AbstractAggregateRoot</code> dispatch events strictly <strong>in memory</strong>. If a crash, OOMKill, or SMTP network failure happens right after the DB commit, the event is lost permanently.</li>
</ol>
<pre><code>// 1. Minimum fix for a DB write inside AFTER_COMMIT
@Component
public class LoanAuditListener {
  private final AuditRepository auditRepo;

  @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
  @Transactional(propagation = Propagation.REQUIRES_NEW)
  public void onLoanApproved(LoanApprovedEvent event) {
    auditRepo.save(AuditEntry.from(event));
  }
}

// 2. If auditing MUST be atomic with the loan: use BEFORE_COMMIT
// 3. If it's a critical external effect (email/Kafka): Transactional Outbox</code></pre>
<ul>
  <li><strong>Phase and mechanism selection guide:</strong>
    Use <code>BEFORE_COMMIT</code> (same transaction) when the audit record must be strictly atomic with the aggregate change.
    Use <strong>Transactional Outbox</strong> (or Spring Modulith's <em>Event Publication Registry</em>) whenever the side effect touches external systems (email, broker, another microservice) and event loss is unacceptable.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Also remember a subtle <code>@TransactionalEventListener</code> gotcha: if an event is published <strong>outside</strong> an active transaction, the listener <strong>will not execute at all</strong> unless <code>fallbackExecution = true</code> is set. In addition, every Outbox-backed listener must be <strong>idempotent</strong> because delivery is <em>at-least-once</em>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Assuming Spring Data's <code>AbstractAggregateRoot</code> automatically persists events to the database. <code>AbstractAggregateRoot</code> only holds an in-memory list that Spring Data publishes via <code>ApplicationEventPublisher</code> on <code>save()</code>; without an Outbox, it provides zero durability.
</div>
""",
        },
        {
            "id": "sol-017",
            "q_id": "q-017",
            "num": "S17 (2.7):",
            "short_num": "S17",
            "title": "Anti-Corruption Layer (ACL) Pattern for a Legacy SOAP/ERP System",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The <strong>Anti-Corruption Layer (ACL)</strong> acts as a translation and isolation boundary that prevents the legacy ERP's messy model (<code>COD_EST_04</code> codes, timezone-less dates, business errors wrapped in HTTP 200) from leaking into our Bounded Context. Our domain never imports JAXB/WSDL-generated classes or speaks the ERP's vocabulary.</p>
<ul>
  <li><strong>Anatomy of an ACL in Spring Boot 3:</strong>
    (1) <strong>Outbound Port in Domain/Application:</strong> a clean interface in our Ubiquitous Language (e.g., <code>ExternalBillingGateway</code> using <code>Invoice</code>, <code>InvoiceStatus</code>, <code>Instant</code>);
    (2) <strong>Isolated Transport Client:</strong> <code>WebServiceTemplate</code> or <code>RestClient</code> with strict timeouts and resilience (Circuit Breaker / Retry for transient failures);
    (3) <strong>Bidirectional Translator:</strong> converts statuses, parses dates with an explicit <code>ZoneId</code>, and translates logical error codes embedded inside HTTP 200 responses into semantic domain exceptions (<code>ErpRejectedInvoiceException</code>, <code>ErpUnavailableException</code>).</li>
</ul>
<pre><code>@Component
public class LegacyErpBillingAcl implements ExternalBillingGateway {
  private final LegacySoapClient soapClient;
  private final ErpInvoiceTranslator translator;

  @Override
  @CircuitBreaker(name = "legacyErp")
  public ExternalInvoiceRef registerInvoice(Invoice invoice) {
    ErpXmlRequest req = translator.toSoapRequest(invoice);
    ErpXmlResponse res = soapClient.send(req);
    // Inspect logical error even when transport returns HTTP 200
    if (!"OK".equals(res.getCodRetorno())) {
      throw translator.toDomainException(res.getCodRetorno(), res.getMsg());
    }
    return translator.toExternalRef(res);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  An ACL can live as an adapter package inside your service (low operational overhead—ideal when only one service talks to the ERP) or be deployed as a <strong>standalone ACL microservice</strong> when 5+ modern services consume the same legacy ERP and you want centralized translation, throttling, and protective caching.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Generating Java classes from the ERP's WSDL and using them directly inside <code>@Service</code> classes or REST DTOs. The day the ERP changes a field or is replaced by a modern SaaS, you will be forced to rewrite your entire application.
</div>
""",
        },
        {
            "id": "sol-018",
            "q_id": "q-018",
            "num": "S18 (2.8):",
            "short_num": "S18",
            "title": "Zero-Downtime Strangler Fig Migration of a Legacy Spring Monolith",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> The <strong>Strangler Fig</strong> pattern replaces monolith capabilities incrementally and reversibly with no "Big Bang" cutover. For a module entangled in shared tables, the hardest part is not HTTP routing—it is <strong>safely transitioning data ownership</strong>.</p>
<ol>
  <li><strong>Step 1 — Interception facade:</strong> Place an API Gateway (Spring Cloud Gateway / Envoy) in front of the monolith, initially routing 100% of traffic to the legacy app.</li>
  <li><strong>Step 2 — Initial replication via CDC (avoid Dual-Write):</strong> Provision the new <code>inventory-service</code> database and populate it via <em>Change Data Capture</em> (Debezium reading the WAL/binlog) from the monolith's inventory tables. The monolith remains the sole writer (<em>source of truth</em>).</li>
  <li><strong>Step 3 — Shadow Traffic (Dark Launch) for reads:</strong> Have the Gateway asynchronously mirror <code>GET</code> requests to the new service and automatically diff responses, latencies, and errors without affecting users.</li>
  <li><strong>Step 4 — Gradual read cutover (Canary):</strong> Shift 5% &rarr; 25% &rarr; 100% of reads to the new service using feature flags / weighted routing.</li>
  <li><strong>Step 5 — Write cutover with temporary reverse sync:</strong> Route writes to the new service (now the source of truth) and propagate events/CDC back to the monolith (if legacy modules still read those tables) until all direct SQL dependencies in the monolith are replaced by API/event calls.</li>
  <li><strong>Step 6 — Decommission legacy code:</strong> Drop old endpoints and tables from the monolith after the stabilization window.</li>
</ol>
<pre><code># Spring Cloud Gateway: gradual weighted Canary routing
spring:
  cloud:
    gateway:
      routes:
        - id: inventory-new
          uri: http://inventory-service:8080
          predicates: [Path=/api/v1/inventory/**, Weight=inv, 20]
        - id: inventory-legacy
          uri: http://legacy-monolith:8080
          predicates: [Path=/api/v1/inventory/**, Weight=inv, 80]</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  <strong>Never use synchronous application-level Dual-Write</strong> (writing to both old and new DBs in the same method) as a migration strategy: without XA distributed transactions, partial failures silently leave both databases out of sync. CDC (Debezium) plus periodic reconciliation provides a deterministic path with instant rollback.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing to "share the same database between the monolith and the new microservice indefinitely" or planning an overnight Big Bang cutover with no data rollback plan if something fails 4 hours into production.
</div>
""",
        },
        {
            "id": "sol-019",
            "q_id": "q-019",
            "num": "S19 (2.9):",
            "short_num": "S19",
            "title": "Clean Architecture vs. Vertical Slice Architecture in Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> Organizing packages by technical layers (<code>controllers/</code>, <code>services/</code>, <code>repositories/</code>) maximizes <strong>horizontal coupling</strong>: a single feature is scattered across 6 folders and every developer edits the same "God Services" (e.g., a 1,500-line <code>OrderService</code>). Both feature-packaged Clean/Hexagonal and <strong>Vertical Slice Architecture (VSA)</strong> aim to restore use-case cohesion, but they differ in how much uniform structure they impose.</p>
<table>
  <thead>
    <tr><th>Criterion</th><th>Clean / Hexagonal Architecture</th><th>Vertical Slice Architecture (VSA)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Primary Axis</strong></td><td>Concentric layers (Domain &rarr; Use Cases &rarr; Adapters).</td><td>Autonomous slices per use case (<code>cancelorder/</code>, <code>getorderhistory/</code>).</td></tr>
    <tr><td><strong>Uniformity</strong></td><td>High: nearly every flow passes through ports, domain, and mappers.</td><td>Low/Adaptive: each slice picks the best tool (jOOQ/SQL for reads, DDD for commands).</td></tr>
    <tr><td><strong>Main Risk</strong></td><td>Over-engineering simple queries and excessive indirection.</td><td>Duplicating critical business rules if not factored into a shared domain core.</td></tr>
  </tbody>
</table>
<p><strong>The winning production pattern (Hybrid Approach):</strong> Organize by <strong>Vertical Slices at the use-case boundary</strong> (one package per feature containing its Controller/Endpoint, Request/Response records, and Handler), delegating complex write rules to a shared <strong>Domain Aggregate core</strong> inside the module, while read slices query directly via optimized projections (lightweight CQRS).</p>
<pre><code>// Optimized read slice (no unnecessary layers or JPA entities)
package com.acme.orders.features.getsummary;

@RestController
class GetOrderSummaryEndpoint {
  private final JdbcClient jdbc;
  GetOrderSummaryEndpoint(JdbcClient jdbc) { this.jdbc = jdbc; }

  @GetMapping("/api/orders/{id}/summary")
  OrderSummaryDto handle(@PathVariable UUID id) {
    return jdbc.sql("SELECT id, status, total FROM orders WHERE id = ?")
        .param(id).query(OrderSummaryDto.class).single();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  Using <em>package-private</em> visibility inside each Vertical Slice in Spring Boot 3 drastically reduces blast radius: only types that truly form the module's contract are <code>public</code>, minimizing cross-squad merge conflicts.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Treating Vertical Slices as an excuse to scatter duplicated business logic across controllers with no domain model (uncontrolled <em>Transaction Script</em>), or forcing a 4-layer mapping pipeline on a simple paginated read endpoint.
</div>
""",
        },
        {
            "id": "sol-020",
            "q_id": "q-020",
            "num": "S20 (2.10):",
            "short_num": "S20",
            "title": "Shared Kernel vs. Corporate Libraries: Controlling Distributed Coupling",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Architectural Answer:</strong> A shared <code>acme-common-domain</code> artifact containing JPA entities, DTOs, and events across 15 microservices is the classic anti-pattern that destroys the primary benefit of microservices: <strong>independent deployability</strong>. When a shared library embeds the business model, every change forces <em>lock-step deployments</em>, creating a distributed monolith.</p>
<ul>
  <li><strong>What DOES belong in corporate libraries (Platform Starters):</strong> Strictly business-agnostic cross-cutting infrastructure—JWT/OAuth2 security, OpenTelemetry trace propagation, standardized error responses (RFC 9457 <code>ProblemDetail</code>), resilience defaults, and structured logging.</li>
  <li><strong>What must NEVER be shared:</strong> JPA entities, database schemas, services with business rules, or full domain models. A DDD <strong>Shared Kernel</strong> is a rare, tightly scoped exception (e.g., a stable Value Object like <code>Money</code> or <code>TenantId</code>) requiring explicit governance between owning teams.</li>
  <li><strong>How to govern inter-service contracts:</strong>
    (1) Express contracts as <strong>language-neutral schemas</strong> (OpenAPI for REST, Avro/Protobuf with a Schema Registry for Kafka/events) instead of sharing Java class JARs;
    (2) Have each consumer define its own minimal view of the fields it cares about (<em>Tolerant Reader</em>);
    (3) Evolve contracts with <strong>Expand-and-Contract</strong> (additive backward-compatible changes first, migrate consumers, then remove deprecated fields), verified via Consumer-Driven Contract Testing (Spring Cloud Contract / Pact).</li>
</ul>
<pre><code>// Tolerant Reader in consumer: maps only what its Bounded Context needs
@JsonIgnoreProperties(ignoreUnknown = true)
public record OrderPlacedPayload(
    UUID orderId,
    BigDecimal totalAmount,
    String currency
) {}

// Expand-and-Contract evolution in producer:
// v1: { "price": 100 }
// v1.1 (Expand): { "price": 100, "amount": { "value": 100, "ccy": "EUR" } }
// v2 (Contract, after consumers migrate): remove "price"</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Architect's Trade-off</div>
  A small amount of <strong>controlled DTO duplication</strong> across microservices is far cheaper than binary coupling via shared JARs. Reserve strict versioning (SemVer + deprecation policy with sunset dates) for platform starters, and enforce <code>BACKWARD</code> compatibility in the Schema Registry as an automated CI gate.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Interview Trap / Red Flag</div>
  Proposing to solve the issue by "publishing SNAPSHOTs or moving to a monorepo so all 15 services compile together." A monorepo improves visibility, but if services still share domain entities and must deploy simultaneously, the distributed coupling remains untouched.
</div>
""",
        },
    ],
}

MODULES_CORE_ARCH = [MODULE_CORE_IOC, MODULE_CLEAN_HEXAGONAL_DDD]
