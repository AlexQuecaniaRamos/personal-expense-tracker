# Clean Architecture Design

## Layers
- Domain: entities, business rules and domain exceptions.
- Application: use cases, DTOs and repository interfaces.
- Adapters: command-line interface and output presenters.
- Infrastructure: SQLite, in-memory repositories and
  dependency composition.

## Dependency Rule
Source code dependencies must point toward the inner layers.
The domain and application layers must not depend on
external frameworks, databases or user interfaces.

## Architecture Diagram

```mermaid
flowchart TD
    I[Infrastructure] --> A[Adapters]
    I --> U[Application]
    A --> U
    U --> D[Domain]
```
## Business Rules
- Alert threshold: 78%.
- Maximum expense amount: 200 BOB.
- Expense amounts must be greater than zero.
- Future expense dates are not allowed.
- Only five predefined categories are accepted.
- Budget alerts do not prevent expense registration.