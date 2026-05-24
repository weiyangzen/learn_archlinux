# Research: sources/base-system/glibc/conform/data/net/if.h-data

Source group: `group-002265-2f6af6b67cf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/conform/data/net/if.h-data`

**Purpose**
- Conformance-data definition for `<net/if.h>` in glibc’s `conform` suite.
- Declares what must be visible when broad non-ISO/POSIX/XPG feature profiles are active (via the large `#if !defined ...` guard).

**Important symbols / configuration**
- Required type:
  - `struct if_nameindex`
- Required struct members:
  - `unsigned int if_index`
  - `char *if_name`
- Required macro:
  - `IF_NAMESIZE`
- Required functions:
  - `unsigned int if_nametoindex(const char *)`
  - `char *if_indextoname(unsigned int, char *)`
  - `struct if_nameindex *if_nameindex(void)`
  - `void if_freenameindex(struct if_nameindex *)`
- Pattern allowances:
  - `allow *_t`
  - `allow IF_*`
- Visibility gate:
  - Entire block excluded for strict ISO/POSIX/XPG/UNIX98 modes listed in the condition.

**Dependencies**
- Depends on glibc conform-test infrastructure that interprets directives like `type`, `element`, `macro`, `function`, and `allow`.
- Semantic dependency on system/network interface naming APIs exposed through `<net/if.h>`.

**Integration role**
- Acts as a specification artifact for header conformance checks, not runtime implementation.
- Ensures ABI/API surface for interface-name/index mapping is present under expected feature-test conditions.

**Risks / pitfalls**
- Feature-test macro mismatches can hide expected declarations and cause conformance failures.
- Struct member type drift (e.g., pointer/signature changes) would break this contract.
- Overly broad or narrow `allow` patterns can mask regressions or create noisy failures.

**Study notes**
- Treat this file as a “what must exist” contract for `<net/if.h>`.
- When investigating failures, first verify active feature macros and include-path/header variant being tested.
- Cross-check against POSIX/Linux man-page expectations for interface index/name APIs if behavior questions arise.

