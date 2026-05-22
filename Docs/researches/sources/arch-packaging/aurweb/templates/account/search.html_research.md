# Research: sources/arch-packaging/aurweb/templates/account/search.html

## Purpose
Provides the account search form UI for filtering users by identity fields, account type, suspension status, and result sort order.

## Important Symbols and Config
- Extends `partials/layout.html` and renders an `Accounts` page box.
- Posts to `/accounts` with `method="post"`.
- Input fields and parameter names:
- Username: `name="U"`, `maxlength=64`.
- Account Type: `name="T"` with enum-like options `u`, `t`, `d`, `td`, and blank for any.
- Suspended flag: `name="S"` checkbox.
- Email: `name="E"`, `maxlength=64`.
- Real name: `name="R"`, `maxlength=32`.
- IRC nick: `name="I"`, `maxlength=32`.
- Sort key: `name="SB"` options `u`, `t`, `r`, `i`.
- Includes submit (`Search`) and client reset buttons.
- Uses `| tr` for all user-facing strings.

## Dependencies
- Template dependency: `partials/layout.html`.
- Runtime helper: `tr`.
- Backend dependency: POST `/accounts` parser expecting compact parameter keys (`U`, `T`, `S`, `E`, `R`, `I`, `SB`).

## Integration Role
Entry point for account-directory querying; defines frontend contract for search request payload consumed by account listing logic.

## Risks
- Compact parameter names are non-self-describing and tightly coupled to backend parsing.
- No visible CSRF token in form; protection must come from global middleware/layout.
- Form reset is client-side only; users may confuse it with server-side filter reset behavior.

## Study Notes
- The option taxonomy directly maps to AUR role model (normal user, package maintainer, developer, dual role).
- Max lengths imply backend/database constraints or validation expectations.
