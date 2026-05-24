# Research: sources/base-system/glibc/bits/types/struct_sched_param.h

Source group: `group-002260-3b78d87e66e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/bits/types/__sigset_t.h`

- **Purpose:** Defines internal base type `__sigset_t` used to represent signal sets as bitmasks.
- **Important symbols/configuration:** Include guard `____sigset_t_defined`; `typedef unsigned long int __sigset_t;`.
- **Dependencies:** No includes; standalone primitive typedef.
- **Integration role:** Feeds higher-level signal APIs (`sigset_t`-related definitions in other headers) with a machine-word-backed storage type.
- **Risks:** Single-word representation implies signal-capacity/ABI assumptions; changing underlying type would break ABI/layout expectations.
- **Study notes:** Track where `__sigset_t` is wrapped into public `sigset_t` and how many signals are supported per architecture.

## `sources/base-system/glibc/bits/types/error_t.h`

- **Purpose:** Defines GNU-style error code alias `error_t`.
- **Important symbols/configuration:** Guard `__error_t_defined`; `typedef int error_t;`.
- **Dependencies:** None.
- **Integration role:** Provides a consistent semantic typedef for APIs that return errno-like integer status codes.
- **Risks:** `error_t` is only an alias, not a distinct type; callers may assume stronger typing than C provides.
- **Study notes:** Compare usage sites against plain `int`/`errno` conventions to understand when glibc prefers this alias.

## `sources/base-system/glibc/bits/types/once_flag.h`

- **Purpose:** Exposes one-time initialization flag type and initializer macro.
- **Important symbols/configuration:** Guard `__once_flag_defined`; `typedef __once_flag once_flag;`; `#define ONCE_FLAG_INIT __ONCE_FLAG_INIT`.
- **Dependencies:** `<bits/thread-shared-types.h>` (source of `__once_flag` and `__ONCE_FLAG_INIT`).
- **Integration role:** Bridges internal threading representation to public-facing once-init API surface.
- **Risks:** Correctness depends on architecture/thread backend definitions in `thread-shared-types`; macro initializer must match runtime expectations exactly.
- **Study notes:** Inspect `__once_flag` concrete layout and call paths (e.g., `call_once`/pthread once machinery) for memory-order guarantees.

## `sources/base-system/glibc/bits/types/sigevent_t.h`

- **Purpose:** Defines `sigevent_t`, carrying notification configuration and payload for async signal-based events.
- **Important symbols/configuration:** Guard `__sigevent_t_defined`; `struct sigevent` fields: `sigev_value`, `sigev_signo`, `sigev_notify`, callback pointer, notify attributes pointer.
- **Dependencies:** `<bits/types.h>`, `<bits/types/__sigval_t.h>`.
- **Integration role:** Core data contract for timer/AIO/message-queue style APIs that notify via signals or callback mechanisms.
- **Risks:** `void *sigev_notify_attributes` is intentionally opaque (“really `pthread_attr_t`”), so misuse/casting errors are possible outside correct API use.
- **Study notes:** Map `sigev_notify` mode values and which fields are valid per mode; verify ABI field order vs POSIX/glibc expectations.

## `sources/base-system/glibc/bits/types/siginfo_t.h`

- **Purpose:** Defines `siginfo_t`, the structured payload describing signal origin/details.
- **Important symbols/configuration:** Guard `__siginfo_t_defined`; fields include signal number/error/code, sender pid/uid, fault address, status, band, queued value.
- **Dependencies:** `<bits/types.h>`, `<bits/types/__sigval_t.h>` for internal scalar types and `__sigval_t`.
- **Integration role:** Used by `SA_SIGINFO` signal handlers and signal-waiting APIs to carry extended event metadata.
- **Risks:** Real-world `siginfo_t` often has union-like semantics by signal/code; reading irrelevant fields can be logically invalid even if memory exists.
- **Study notes:** Cross-check which `si_code` values activate which fields; inspect architecture-specific expansions if present elsewhere in glibc.

## `sources/base-system/glibc/bits/types/stack_t.h`

- **Purpose:** Defines `stack_t` for alternate signal stack configuration.
- **Important symbols/configuration:** Guard `__stack_t_defined`; `__need_size_t` before `<stddef.h>`; struct fields `ss_sp`, `ss_size`, `ss_flags`.
- **Dependencies:** `<stddef.h>` for `size_t`.
- **Integration role:** Data type consumed by `sigaltstack` and signal-delivery stack management.
- **Risks:** Misconfigured size/flags can cause hard-to-debug signal-handler failures; ABI-sensitive struct layout must stay stable.
- **Study notes:** Review valid `ss_flags` states and minimum stack sizing rules used by glibc/kernel interactions.

## `sources/base-system/glibc/bits/types/struct_sched_param.h`

- **Purpose:** Defines `struct sched_param` for scheduling priority parameters.
- **Important symbols/configuration:** Guard `_BITS_TYPES_STRUCT_SCHED_PARAM`; single field `int sched_priority;`.
- **Dependencies:** None.
- **Integration role:** Shared parameter object for scheduler-related APIs (`sched_*`, pthread scheduling setters/getters).
- **Risks:** Minimal generic definition may be extended or constrained by policy/OS behavior; priority range validity is runtime-policy dependent.
- **Study notes:** Correlate this struct with scheduler policies and priority bounds from related headers/manpages to avoid invalid priority assumptions.

