# Research: sources/arch-packaging/aurweb/aurweb/scripts/notify.py

## Purpose
Comprehensive notification framework and CLI dispatcher for AUR events: password reset/welcome, comments, updates, flags, ownership/comaintainer changes, package deletion/merge, request open/close, and vote reminders.

## Important symbols/config
- Base class `Notification`:
  - recipient/header/body/ref hooks,
  - `get_body_fmt()` wraps lines and appends numbered references,
  - `_send()` supports sendmail binary or SMTP/SMTP_SSL with optional STARTTLS/auth.
- Header helpers:
  - `headers_msgid(thread_id)` for deterministic first message IDs.
  - `headers_reply(thread_id)` for reply threading.
- Major subclasses:
  - `ResetKeyNotification`, `WelcomeNotification`
  - `CommentNotification`, `UpdateNotification`
  - `FlagNotification`
  - `AdoptNotification`, `DisownNotification`
  - `ComaintainerAddNotification`, `ComaintainerRemoveNotification`
  - `DeleteNotification`
  - `RequestOpenNotification`, `RequestCloseNotification`
  - `VoteReminderNotification`
- Config usage:
  - `[options] aur_location`, `aur_request_ml`
  - `[notifications] sender`, `reply-to`, `sendmail`, `smtp-server`, `smtp-port`, `smtp-use-ssl`, `smtp-use-starttls`, `smtp-user`, `smtp-password`, `smtp-timeout`
- `main()` action map routes `sys.argv[1]` command to subclass and sends after DB transaction-based construction.

## Dependencies
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.filters`, `aurweb.l10n`, logger/db helpers, multiple aurweb model classes.
- External/stdlib: `sqlalchemy.and_/or_`, `email.mime.text`, `email.utils`, `smtplib`, `subprocess`, `textwrap`, `sys`.

## Integration role
- Central outbound-email event bus for application workflows and cron/maintenance scripts.
- Also imported by other scripts (`votereminder.py`) for typed notification classes.

## Risks
- Large monolithic module; high coupling to schema and config increases maintenance risk.
- Minimal exception handling around SMTP operations beyond top-level `OSError` logging.
- Uses CLI args directly for action and params; no argument validation beyond action lookup.
- Per-recipient send loops can be slow at scale and lacks explicit rate limiting/backoff.

## Study notes
- Threading strategy uses deterministic Message-ID patterns (`pkg-notifications-*`, `pkg-request-*`) to keep mail clients grouped.
- Respect for hidden email is implemented in request notifications via CC/BCC split.
