# ADR-002: Server-side sessions instead of JWT

**Status:** accepted by the team on 23 December 2026; replaces the JWT choice in the October `docs/architecture.md`
**Requirements:** FR-02, FR-13, NFR-03. **Risk:** RK-04

## Issue

FR-02 says that after logout, protected actions require a new login. The October design used a JWT access token. The server accepts such a token until it expires, so a copied token still works after logout.

## Criteria

1. Logout and account deletion take effect at once (required).
2. A script on the page cannot read the credential.
3. Little additional code and no additional service.

## Alternatives

| Option | For | Against |
|---|---|---|
| A. JWT in browser storage | No database read per request | Valid after logout; readable by any script on the page |
| B. JWT with a list of revoked tokens | Logout works | Needs a database read anyway, so the advantage of JWT is lost |
| C. Random token in an HttpOnly cookie, its hash in the database | Immediate logout; script cannot read it; one small table | One indexed database read per request; cookies need protection against cross-site requests |

## Decision

Option C. The token has 32 random bytes. The database stores only its SHA-256 hash. The cookie is `HttpOnly`, `SameSite=Strict` and, on the server, `Secure`. A session lasts 24 hours.

## Consequences

- Good: AT-02 proves that an old token fails after logout.
- The web client and the API must use one origin. Vite does this in development, the reverse proxy will do it on the server.
- Expired rows must be removed from time to time (part of PB-25).
- A future native mobile application would need another login method. It is out of scope.
