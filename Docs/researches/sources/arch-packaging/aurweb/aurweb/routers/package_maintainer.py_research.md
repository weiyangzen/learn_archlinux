# Research: sources/arch-packaging/aurweb/aurweb/routers/package_maintainer.py

## Purpose
Implements Package Maintainer (PM) governance workflows: proposal listing, proposal detail/voting, and proposal creation (`/addvote`).

## Important Symbols / Config
- Constants:
- `ITEMS_PER_PAGE = 10`
- `MAX_AGENDA_LENGTH = 75`
- `ADDVOTE_SPECIFICS` mapping proposal types to `(duration_seconds, quorum)`.
- Routes:
- `GET /package-maintainer`
- `GET/POST /package-maintainer/{proposal}`
- `GET/POST /addvote`
- Helper functions:
- `populate_package_maintainer_counts(...)`
- `render_proposal(...)`

## Dependencies
- Credentials: `creds.PM_LIST_VOTES`, `creds.PM_VOTE`, `creds.PM_ADD_VOTE`.
- Models: `VoteInfo`, `Vote`, `User`, account-type constants.
- Localization for specific error messages.
- DB transaction wrappers for voting/proposal writes.

## Integration Role
Provides internal governance UI and decision persistence for PM team operations, including quorum/participation logic and prevention of duplicate/self voting.

## Risks
- Hardcoded decision strings (`Yes`, `No`, `Abstain`) require strict frontend/server alignment.
- Active PM counting query filters on `InactivityTS.isnot(None)` while comment says active; this deserves scrutiny for correctness.
- Some user-facing grammar/messages are inconsistent (e.g., “an proposal”).

## Study Notes
- Proposal acceptance is computed as majority OR quorum+more yes than no.
- Listing view separates current vs past proposals with independent sort direction and pagination offsets.
