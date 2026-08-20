# API

## Health
`GET /api/health` returns service status.

## Authentication
- `POST /api/auth/register` creates a user with email, password, and optional full name.
- `POST /api/auth/login` accepts OAuth2 password form fields and returns a bearer token.
- `GET /api/auth/me` returns the authenticated user profile.
