# Trading Intelligence Journal Architecture

## System Architecture
Trading Intelligence Journal is a modular monolith for V1: a Next.js frontend, a FastAPI backend, PostgreSQL persistence, Alembic migrations, and domain modules for import, analytics, risk, tax, investments, and future AI. The product preserves a strict flow: raw broker data, normalized transactions, reconstructed trades, analytics, insights, and suggested actions.

## Frontend Architecture
The frontend is a responsive Next.js application in `frontend/`. It uses app-router pages, shared navigation, theme tokens, and API client helpers. Desktop navigation exposes Dashboard, Trades, Journal, Strategies, Risk, Analytics, Investments, Tax, Reports, Import, Help, and Settings. Mobile uses a compact responsive layout rather than only shrinking desktop chrome.

## Backend Architecture
The backend is a FastAPI application in `backend/` with module boundaries for API routes, core configuration/security, database models, schemas, and services. V1 Foundation implements health, authentication, current-user profile, broker CRUD foundations, settings, and core trade-model tables.

## Database Architecture
PostgreSQL is the production database. SQLAlchemy models define UUID-primary-key entities, timestamps, ownership through `user_id`, audit records, and raw-to-normalized transaction traceability. Alembic manages migrations. Tests use SQLite only for fast isolated validation of backend behavior.

## Authentication Architecture
Authentication uses email/password credentials, Argon2id password hashing through Passlib, JWT bearer access tokens, and backend-only secret handling. Broker passwords are never stored. Future deployment can add refresh-token rotation, WebAuthn, SSO, and stricter session revocation.

## Broker Adapter Architecture
Broker imports use a common adapter contract: `BrokerAdapter`, with `ICICIDirectAdapter`, `ZerodhaAdapter`, `SAMCOAdapter`, and `GenericFileAdapter`. V1 documents the interface and schema; Phase 2 implements CSV/Excel normalization, duplicate detection, preview, import history, rollback, and error reports.

## Analytics Architecture
Analytics are computed from reconstructed trades and aggregation tables, not directly from raw files. Calculations must expose formulas, data lineage, and drill-down references. Expensive metrics are materialized as daily, weekly, monthly, quarterly, and financial-year summaries.

## Tax Architecture
The India tax engine is a separate module with versioned tax rules by financial year, effective date, category, thresholds, cess, surcharge, and references. It produces informational estimates only and records the rule version used for reproducibility.

## AI Architecture
AI is optional and off by default. Core analytics remain rule-based. If enabled later, AI insights must show observation, evidence, date range, confidence, and suggested action. External AI use requires explicit opt-in and disclosure of shared fields.

## Deployment Architecture
The app is portable across local development, Docker, VPS, and cloud providers. `docker-compose.yml` runs PostgreSQL, backend, and frontend. GoDaddy shared hosting is not a preferred target because FastAPI background work, PostgreSQL, long-running processes, and secure secret management typically require VPS/cloud capabilities.

## Security Architecture
Security controls include password hashing, JWT authorization, input validation, SQL injection prevention via ORM parameterization, CORS configuration, upload constraints, audit logging, environment-based secrets, and HTTPS-ready reverse-proxy deployment. Secrets must never be committed or embedded in frontend bundles.

## Future Mobile Architecture
V1 ships as responsive web and PWA-ready UI. Native Android/iOS clients can later reuse the backend API and domain semantics without rebuilding analytics or tax logic.
