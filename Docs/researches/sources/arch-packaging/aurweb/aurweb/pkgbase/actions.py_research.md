# Research: `sources/arch-packaging/aurweb/aurweb/pkgbase/actions.py`

## Purpose
Implements state-changing package-base operations for AUR web requests: notify/unnotify, unflag, disown, adopt, delete, and merge. The module combines permission-aware orchestration, transactional DB mutation, request bookkeeping, logging, popularity update triggering, and notification dispatch.

## Important Symbols / Config
- `pkgbase_notify_instance` / `pkgbase_unnotify_instance`: subscribe or remove current user notification rows.
- `pkgbase_unflag_instance`: clears out-of-date state when caller satisfies `PKGBASE_UNFLAG` credential checks (including maintainer/comaintainer/flagger context).
- `_retry_disown` + `pkgbase_disown_instance`: handles three disown paths:
  - maintainer self-disown with comaintainer promotion fallback,
  - comaintainer self-removal,
  - privileged orphaning via `PKGBASE_DISOWN`.
- `pkgbase_adopt_instance`: assigns maintainer and emits adopt notification.
- `pkgbase_delete_instance`: closes deletion request context, deletes pkgbase, returns pending notifications for caller-side send.
- `_retry_merge` / `pkgbase_merge_instance`: migrates comments/notifications/votes to target with duplicate-user guards, runs `popupdate`, deletes source packages/pkgbase, logs actor and target.
- `@db.retry_deadlock` on all mutating internals provides automatic retry for deadlock-prone transactions.

## Dependencies
- AUR core services: `aurweb.db`, `aurweb.util.apply_all`, `aurweb.aur_logging`.
- Auth and models: `creds`, `PackageBase`, `User`, `PackageComaintainer`, `PackageNotification`.
- Request lifecycle helpers: `handle_request`, `update_closure_comment`, request type IDs (`DELETION_ID`, `MERGE_ID`, `ORPHAN_ID`).
- Side-effect scripts: `notify` notifications and `popupdate.run_single`.
- Cross-module helper: `aurweb.pkgbase.util.remove_comaintainer`.

## Integration Role
- Serves as write-path backbone for pkgbase-related HTTP endpoints/controllers.
- Keeps business invariants aligned across multiple tables during destructive actions (merge/delete/disown).
- Bridges moderation workflows (`handle_request`) with concrete persistence actions and outbound notifications.

## Risks
- Transaction boundary complexity: split-phase merge (`with db.begin()` twice plus external `popupdate`) can leave partial effects if failure occurs between phases.
- Concurrency edge cases: user-set snapshots (`target_votes`, `target_notifs`) are computed pre-transaction and may stale under concurrent writes.
- Authorization correctness depends on caller passing trusted `request.user`; module largely assumes upstream auth plumbing is sound.
- Notification delivery occurs after DB operations; failures may create durable state changes without matching email/alert side effects.

## Study Notes
- Deadlock retry decorators indicate expected high-contention rows (notifications, comaintainers, votes/comments moves).
- Disown logic encodes explicit succession policy: lowest `Priority` comaintainer becomes next maintainer.
- Merge intentionally preserves target uniqueness by `UserID`/`UsersID`, avoiding duplicate votes/notifications after migration.
