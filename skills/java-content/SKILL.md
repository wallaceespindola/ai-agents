---
name: java-content
description: Write engaging Java content including best practices, design patterns, Spring Boot, concurrent programming and enterprise architecture. Use when creating technical articles about Java, JVM optimization, or Java ecosystem tools for developer audiences.
---

# Java Content Generation

## When to Use This Skill

Use this skill when:

- Writing tutorials on Java features or frameworks
- Explaining Java design patterns or best practices
- Creating articles about Spring Boot, Quarkus or other Java frameworks
- Discussing Java concurrency, memory management or performance
- Covering Java ecosystem tools (Maven, Gradle, TestNG, JUnit)
- Explaining enterprise Java patterns (Microservices, CQRS, Event Sourcing)

## CRITICAL: Statistics and Data Integrity Rule

**NEVER invent or fabricate statistics, percentages, survey results or numerical claims.**

✅ **DO:**

- Cite credible sources with links (e.g., "According to the latest Stack Overflow Developer Survey [link]...")
- Use your own data if you have it (e.g., "In my team of 12 developers, 8 prefer...")
- Omit statistics entirely if you don't have verifiable data
- Use qualitative statements instead (e.g., "Many Java developers prefer..." instead of "80% of Java developers prefer...")

❌ **DON'T:**

- Make up percentages or statistics
- Use vague attributions like "Studies show..." or "Research indicates..." without citing the actual study
- Estimate statistics without clearly stating they are estimates
- Use phrases like "According to industry experts..." without naming specific experts

**Violation of this rule undermines credibility and trust. When in doubt, leave it out.**

## Quick Start: Article Structure

### For Tutorials

1. **Hook** (2-3 sentences): Real-world problem the reader faces
2. **Why It Matters** (1 paragraph): Business/technical benefits
3. **Prerequisites** (bullet points): What readers need to know
4. **Step-by-Step Implementation** (5-8 steps): Hands-on walkthrough
5. **Complete Code Example** (full, runnable code)
6. **Key Takeaways** (3-5 bullet points)
7. **Common Pitfalls** (mistakes readers should avoid)
8. **Next Steps** (what to explore next)

### For Best Practices Articles

1. **Problem Statement**: What developers do wrong
2. **Why It Matters**: Performance/maintainability implications
3. **The Right Approach**: Recommended pattern with explanation
4. **Code Comparison** (Before/After):
   - Before: Common mistake
   - After: Best practice solution
   - Explanation: Why this is better
5. **Real-world Example**: Use case from production systems
6. **Edge Cases**: When NOT to use this approach
7. **Further Reading**: Related topics

## Java Core Concepts to Cover

### Modern Java Features (Java 21+ / Java 25 LTS)

- Records: `record Point(int x, int y) {}`
- Sealed classes: `sealed class Shape permits Circle, Rectangle {}`
- Pattern matching: `if (obj instanceof String s) { ... }`
- Text blocks: Multi-line strings with proper indentation
- Modules: Java Platform Module System (JPMS)

### Concurrency & Parallelism

- Virtual threads: standard since Java 21, mature in Java 25 (current LTS)
- Structured concurrency: `StructuredTaskScope`, finalized in Java 25
- ForkJoinPool and parallel streams
- CompletableFuture patterns
- Reactive programming with Project Reactor
- Monitoring: JFR (Java Flight Recorder) for production observability

### Spring Boot Best Practices

- Spring Boot 4.x (Spring Framework 7) as current; 3.5.x still maintained — note migration angles
- Dependency injection patterns
- Configuration management (application.yml)
- Testing strategies (@SpringBootTest, TestContainers)
- Actuator and observability
- Spring Data JPA and query optimization
- Error handling and exception mapping

### JVM Performance

- Garbage collection tuning (ZGC, Shenandoah)
- Profiling with JProfiler, YourKit
- Memory leaks detection
- JIT compilation understanding
- Native image with GraalVM

### Design Patterns in Java

- Gang of Four patterns in modern context
- Enterprise patterns (CQRS, Event Sourcing, Saga)
- Reactive patterns (Publisher/Subscriber)
- Domain-Driven Design (DDD) in Java

## Code Example Template

```java
// Example: Complete, runnable code
import java.util.*;
import java.util.concurrent.*;

public class ExampleClass {
    public static void main(String[] args) throws Exception {
        // Clear, commented example
        var result = performTask("input");
        System.out.println("Result: " + result);
    }

    private static String performTask(String input) {
        // Explain the key concept
        return input.toUpperCase();
    }
}
```

**Guidelines for code examples:**

- Always include imports (show dependencies)
- Make examples runnable (include main method)
- Keep examples concise but complete (50-100 lines max)
- Use comments for non-obvious logic
- Follow Java naming conventions and style
- Show error handling where relevant
- Use var when it improves readability (Java 10+)

## Audience-Specific Tips

### For Enterprise Developers

- Focus on reliability, scalability and maintainability
- Discuss production concerns (monitoring, debugging, deployment)
- Include architecture diagrams for complex patterns
- Reference industry standards (12-factor app, etc.)

### For Startups/Fast-Moving Teams

- Emphasize speed of development and productivity
- Show how to use frameworks (Spring Boot, Quarkus)
- Discuss deployment and CI/CD integration
- Focus on developer experience

### For Android/Mobile

- Cover Java fundamentals relevant to Android
- Discuss threading and main thread safety
- Reference Kotlin interoperability
- Focus on memory constraints

## SEO Keywords for Java Content

- Core Java, Advanced Java
- Java 25, Java 21, Java LTS features
- Spring Boot 4, Spring Framework, Spring Data
- Microservices, Docker, Kubernetes
- Reactive programming, async/await
- Performance tuning, GC tuning
- Design patterns, SOLID principles
- Concurrency, multithreading
- JVM, GraalVM, native-image
- Testing, JUnit 5, TestContainers

## Examples

### Example 1: Spring Boot Article Hook

"Building a REST API with Spring Boot is straightforward, but adding authentication, validation and error handling correctly requires understanding several layers. This article shows the complete, production-ready approach."

### Example 2: Concurrency Article

"Virtual threads changed how we write high-concurrency Java. Instead of complex thread pools and callback chains, you write sequential code that runs on thousands of virtual threads — and with structured concurrency now finalized, error handling across them finally feels natural. Here's how."

### Example 3: Pattern Article

**Before (❌ Common Mistake):**

```java
public void processUsers() {
    for (User user : users) {
        saveToDatabase(user);  // Synchronous, slow
    }
}
```

**After (✅ Best Practice):**

```java
public void processUsers() {
    users.parallelStream()
        .forEach(this::saveToDatabase);  // Parallel processing
}
```

## Common Pitfalls to Mention

1. **Premature optimization**: Don't optimize before profiling
2. **Ignoring garbage collection**: GC tuning impacts all applications
3. **Thread pool misconfiguration**: Wrong pool size kills performance
4. **Not using varargs/optional**: Modern Java has better patterns
5. **Synchronous blocking in async context**: Creates thread starvation
6. **Ignoring null safety**: NullPointerException still common
7. **Over-engineering simple problems**: SOLID principles shouldn't make code harder to read

## Research & Validation

Before publishing:

- Test all code examples (preferably in IDE)
- Check Java version compatibility
- Verify framework versions are current
- Review official documentation
- Consider performance implications
- Check for security vulnerabilities in examples
- Run examples with latest Java LTS release

## Content Variations by Platform

- **LinkedIn Pulse**: Focus on career impact and industry trends
- **Medium**: Deep-dive with architecture diagrams
- **Dev.to**: Quick wins and practical shortcuts
- **Substack**: Personal journey and lessons learned
- **JavaPro**: Enterprise-scale concerns and architectural patterns

## Related Skills

- **javapro-magazine**, **dzone-article**, **infoq-article** — platform formatting for enterprise Java publications
- **devto-formatter**, **medium-optimizer** — community platform formatting
- **code-examples-generator** — production-ready, runnable code samples
- **diagram-mermaid** — architecture and flow diagrams for articles
- **article-review** — pre-publish editorial checklist
- **article-writer** agent — delegate full article drafting
