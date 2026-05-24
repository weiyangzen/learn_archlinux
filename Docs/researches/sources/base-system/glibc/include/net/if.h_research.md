# Research: sources/base-system/glibc/include/net/if.h

Source group: `group-002336-d2c7c17004fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/include/net/if.h`

### Purpose
Internal glibc wrapper around the public `<net/if.h>` header. It re-includes the next header in include search order, then adds glibc-internal symbol declarations/visibility controls when building libc internals.

### Important symbols / configuration
- Include guards:
  - `#ifndef _NET_IF_H` (file guard)
  - `#ifndef _ISOMAC` (exclude internal-only declarations for strict/public builds)
- Header forwarding:
  - `#include_next <net/if.h>`
- Internal symbol visibility/prototypes:
  - `libc_hidden_proto(if_nametoindex)`
  - `extern __typeof(if_nametoindex) __if_nametoindex;`
  - `libc_hidden_proto(__if_nametoindex)`
  - `libc_hidden_proto(if_indextoname)`
  - `libc_hidden_proto(if_nameindex)`
  - `libc_hidden_proto(if_freenameindex)`
  - `extern __typeof(if_freenameindex) __if_freenameindex;`
  - `libc_hidden_proto(__if_freenameindex)`

### Dependencies
- Depends on an existing upstream/system `<net/if.h>` via `include_next`.
- Depends on glibc internal macro machinery:
  - `_ISOMAC`
  - `libc_hidden_proto`
  - `__typeof` usage conventions for internal aliases.

### Integration role
Acts as a bridge between public networking interface-name/index APIs and glibc’s internal linking/visibility model. It enables libc code to call hidden/internal aliases (e.g., `__if_nametoindex`, `__if_freenameindex`) while preserving public API declarations from the external header.

### Risks
- Include-order fragility: `include_next` relies on correct header search paths.
- Internal/public boundary mistakes: incorrect `_ISOMAC` handling could leak internal declarations or hide needed ones.
- Alias/prototype drift risk if internal aliases stop matching public function types (mitigated here by `__typeof(...)`).

### Study notes
- This is a thin internal augmentation layer, not an implementation file.
- Key concept to review: glibc hidden symbol mechanism (`libc_hidden_proto`) and how internal `__foo` aliases map to public `foo` APIs for ABI/perf control.

