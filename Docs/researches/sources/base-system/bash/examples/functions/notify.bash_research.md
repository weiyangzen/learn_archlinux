# Research: sources/base-system/bash/examples/functions/notify.bash
- Purpose: Job-completion notifier using `CHLD` trap with selectable all-jobs or tracked-job modes.
- Important symbols/config: `trap _notify CHLD`; globals `NOTIFY_ALL`, `NOTIFY_LIST`; `notify` command configures behavior.
- Dependencies: Bash job control (`jobs`, `set -b`), signal traps.
- Integration role: Interactive enhancement for asynchronous job monitoring.
- Risks: Defines function named `false` after `unalias false`; this global override can affect scripts expecting builtin `/bin/false` semantics.
- Study notes: Interesting event-driven shell pattern; list-maintenance logic has a likely typo (`newlist="newlist $i"` literal prefix).
