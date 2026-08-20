# Assumptions

- V1 is a modular monolith rather than microservices.
- PostgreSQL is authoritative in production; SQLite is allowed only for tests.
- Financial year defaults to India: April 1 through March 31.
- Phase 1 does not implement broker APIs, tax calculations, AI, or advanced analytics.
- Broker API credentials, if added later, are encrypted server-side and never exposed to the browser.
- Trade reconstruction will default to FIFO per user/account/instrument unless users configure another documented method in later phases.
- Tax output is informational and must be verified by a qualified Indian tax professional.
- Demo data is clearly labeled and isolated from user data.
