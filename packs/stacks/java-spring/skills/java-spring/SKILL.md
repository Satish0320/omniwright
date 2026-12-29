---
name: java-spring
description: Traps and good habits for Java or Kotlin with Spring Boot: transactions, JPA, security, configuration and upgrades. Use for Spring projects.
---

# Java and Spring Boot

Fits Spring Boot 2 and newer. Official: https://docs.spring.io/spring-boot

| Version | Notes |
|---|---|
| Boot 2 | `javax.*` packages, `WebSecurityConfigurerAdapter` may still be used |
| Boot 3 and newer | `jakarta.*` packages, Java 17 or newer, security with a `SecurityFilterChain` bean |

Mixing `javax` and `jakarta` breaks in confusing ways.

## Habits

- Constructor injection, no field injection.
- `@Transactional` works through a proxy: **calling the method from the same class skips it**, and private methods are ignored. It undoes work for unchecked errors only, unless told otherwise.
- Keep transactions in the service layer, short, with no outside calls inside. Use `readOnly = true` for reading.
- JPA: relations are `LAZY`. Load what you need with a fetch join or entity graph. Watch for one query per row.
- Do not send entities to the outside. Use separate records for input and output.
- Turn `spring.jpa.open-in-view` off in new projects.
- Entity `equals` and `hashCode` must not change after saving.
- Validate input with `@Valid`, and handle errors in one `@RestControllerAdvice`.
- Group settings with `@ConfigurationProperties` and check them at start.
- Schema changes through Flyway or Liquibase. Never `ddl-auto=update` on a live system.
- Actuator: show only health to the outside.
- With virtual threads (Java 21) the database pool becomes the limit.

## Security

Start closed: `anyRequest().authenticated()`. Turn CSRF protection off only for interfaces that do not use cookies. Check ownership in the service, not only the role.

## Check

Use the wrapper in the project: `./mvnw verify` or `./gradlew check`. Small tests without Spring, slices (`@WebMvcTest`, `@DataJpaTest`), and a real database in a container for queries.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
