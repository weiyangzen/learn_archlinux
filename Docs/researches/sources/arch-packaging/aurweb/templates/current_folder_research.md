# Folder Research: sources/arch-packaging/aurweb/templates

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 74
- Direct child folders: 9

## Direct Child Folders

- `sources/arch-packaging/aurweb/templates/account`
- `sources/arch-packaging/aurweb/templates/errors`
- `sources/arch-packaging/aurweb/templates/package-maintainer`
- `sources/arch-packaging/aurweb/templates/packages`
- `sources/arch-packaging/aurweb/templates/partials`
- `sources/arch-packaging/aurweb/templates/pkgbase`
- `sources/arch-packaging/aurweb/templates/requests`
- `sources/arch-packaging/aurweb/templates/testing`
- `sources/arch-packaging/aurweb/templates/tos`

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/addvote.html`

- Status: `OK`
- Renders the Package Maintainer proposal submission page at `/addvote`. It provides a form for creating governance vote proposals (adding/removing maintainers or bylaw amendments), with server-provided defaults and err...
- - Template inheritance: extends `partials/layout.html` and fills `pageContent`.

### `sources/arch-packaging/aurweb/templates/dashboard.html`

- Status: `OK`
- Builds the authenticated user dashboard shown on the main page. It aggregates package-centric views: flagged packages, package requests, maintained packages, and co-maintained packages.
- - Context collections: `flagged_packages`, `package_requests`, `packages`, `comaintained`.

### `sources/arch-packaging/aurweb/templates/home.html`

- Status: `OK`
- Provides the anonymous-user landing content for AUR home, including onboarding guidance, policy reminders, disclaimer text, and support sidebar.
- - Translation usage: mixes `{% trans %}` blocks and `tr` filter with formatted links.

### `sources/arch-packaging/aurweb/templates/index.html`

- Status: `OK`
- Defines the top-level AUR front page composition. It conditionally loads either the authenticated dashboard or public home content and always renders right-column discovery widgets.
- - Auth gate: `request.user.is_authenticated()` determines left-column include.

### `sources/arch-packaging/aurweb/templates/login.html`

- Status: `OK`
- Implements login/logout UI with HTTP-to-HTTPS policy handling, credential form, sticky values, and optional remember-me behavior.
- - Auth checks: `request.user.is_authenticated()` controls logout state vs login form.

### `sources/arch-packaging/aurweb/templates/passreset.html`

- Status: `OK`
- Renders multi-step password reset workflow: initial identifier submission, confirmation prompt, reset-key completion form, and final success message.
- - State driver variables: `step`, `resetkey`, `user`, `password`, `confirm`.

### `sources/arch-packaging/aurweb/templates/register.html`

- Status: `OK`
- Handles account registration page rendering, including success acknowledgement and initial form display with error handling.
- - Context flags: `complete`, `errors`, `user`.

### `sources/arch-packaging/aurweb/templates/requests.html`

- Status: `OK`
- Implements the package request listing and triage UI, including aggregate statistics, filter controls, paginated results, and privileged accept/close actions.
- - Top-level counters: `total_requests`, `pending_requests`, `closed_requests`, `accepted_requests`, `rejected_requests`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
