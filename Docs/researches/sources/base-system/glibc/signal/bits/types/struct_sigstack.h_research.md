# Research: sources/base-system/glibc/signal/bits/types/struct_sigstack.h

Source group: `group-002580-67514c9c4769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/signal/bits/types/__sigval_t.h`
- **Purpose**: Defines internal signal payload type `__sigval_t`, used to carry user data with queued/asynchronous signals.
- **Important symbols/configuration**:
  - Feature switch: `__USE_POSIX199309`.
  - If enabled: defines public-shape `union sigval { int sival_int; void *sival_ptr; }` and aliases it to `__sigval_t`.
  - If not enabled: defines internal-only `union __sigval { int __sival_int; void *__sival_ptr; }` and aliases it to `__sigval_t`.
  - Include guard: `____sigval_t_defined`.
- **Dependencies**: No includes; depends on compile-time feature-test macro environment.
- **Integration role**: Acts as the canonical low-level storage type behind higher-level `sigval_t` exposure logic.
- **Risks**:
  - ABI/name-surface differences depending on feature macros.
  - Code that assumes `union sigval` exists unconditionally can break under stricter standards.
- **Study notes**: This file separates internal representation stability (`__sigval_t`) from conditional public naming (`sigval`), which is important in libc header hygiene.

### `sources/base-system/glibc/signal/bits/types/sig_atomic_t.h`
- **Purpose**: Exposes standard `sig_atomic_t` typedef for signal-safe atomic scalar access.
- **Important symbols/configuration**:
  - `typedef __sig_atomic_t sig_atomic_t;`
  - Guard: `__sig_atomic_t_defined`.
- **Dependencies**:
  - Includes `<bits/types.h>` for underlying `__sig_atomic_t` definition.
- **Integration role**: Public-facing bridge from internal machine/ABI-specific type to POSIX/C signal API type.
- **Risks**:
  - Misunderstanding scope: “atomic” here is limited (signal-interruption safety for simple accesses), not full C11 memory-model atomic semantics.
- **Study notes**: Real width/signedness are platform-defined via `__sig_atomic_t` in lower layers.

### `sources/base-system/glibc/signal/bits/types/sigset_t.h`
- **Purpose**: Defines public `sigset_t` as alias of internal signal-set type.
- **Important symbols/configuration**:
  - `typedef __sigset_t sigset_t;`
  - Guard: `__sigset_t_defined`.
- **Dependencies**:
  - Includes `<bits/types/__sigset_t.h>`.
- **Integration role**: Minimal adapter layer exposing the type used by signal mask APIs (`sigprocmask`, `sigwait*`, etc.).
- **Risks**:
  - Direct assumptions about internal layout are non-portable; callers should treat `sigset_t` as opaque data for API use.
- **Study notes**: Classic glibc pattern: internal double-underscore type in arch-specific headers, public alias here.

### `sources/base-system/glibc/signal/bits/types/sigval_t.h`
- **Purpose**: Conditionally exposes non-standard typedef name `sigval_t` while enforcing standards-mode correctness.
- **Important symbols/configuration**:
  - Includes `<bits/types/__sigval_t.h>`.
  - Hard check:
    - `#ifndef __USE_POSIX199309`
    - `# error "sigval_t defined for standard not including union sigval"`
  - `typedef __sigval_t sigval_t;`
  - Guard: `__sigval_t_defined`.
- **Dependencies**:
  - Internal type provider: `__sigval_t`.
  - Feature macro policy: `__USE_POSIX199309`.
- **Integration role**: Policy gate preventing accidental exposure of `sigval_t` in language/standard modes where `union sigval` isn’t reserved.
- **Risks**:
  - Build failures if included under incompatible feature-test settings.
  - C/C++ interoperability hazards if this gating is bypassed elsewhere.
- **Study notes**: The comment highlights C++ name-mangling concerns; this file is about namespace/standards discipline more than data layout.

### `sources/base-system/glibc/signal/bits/types/struct_sigstack.h`
- **Purpose**: Defines obsolete `struct sigstack` for legacy signal stack interfaces.
- **Important symbols/configuration**:
  - `struct sigstack { void *ss_sp; int ss_onstack; };`
  - Guard: `__sigstack_defined`.
- **Dependencies**: None.
- **Integration role**: Backward-compatibility type for older BSD-style signal stack APIs; modern code usually uses `sigaltstack`/`stack_t`.
- **Risks**:
  - Obsolescence: new code relying on this may reduce portability and future maintainability.
  - Semantic confusion with modern alternative-stack APIs.
- **Study notes**: Presence in `bits/types` reflects libc’s compatibility commitment; treat as legacy surface, not preferred interface.

