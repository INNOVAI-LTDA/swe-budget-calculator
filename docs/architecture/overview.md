# Architecture Overview

This template implements a local-first modular monolith for TUI applications.

## Layers

```text
presentation -> application -> domain
application -> application/ports
infrastructure -> application/ports
reporting -> application DTOs / domain projections
```

## Non-goals for the MVP

- No web front-end
- No HTTP API
- No remote deploy dependency
- No PostgreSQL requirement
- No JWT/Auth server requirement
- No instance-generation script

The app should be useful and testable locally first.
