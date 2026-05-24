# Research: sources/desktop/glib/subprojects/packagefiles/pcre2/fix-build-on-apple-platforms.patch

Source group: `group-010001-5075dca7f676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/subprojects/packagefiles/pcre2/fix-build-on-apple-platforms.patch`

**Purpose**
- Downstream PCRE2 patch (2 commits) to fix Apple-platform build failures in `sljitExecAllocatorApple.c`.
- Targets SDK/config combinations where Apple macros differ and/or JIT write/execute flag helpers are unavailable.

**Important symbols / configuration**
- `SLJIT_UPDATE_WX_FLAGS(from, to, enable_exec)`  
  - Added as an empty macro in a non-`TARGET_OS_OSX` path to prevent implicit-function-declaration errors.
- Platform guards changed from:
  - `(defined(TARGET_OS_OSX) && TARGET_OS_OSX) || (TARGET_OS_MAC && !TARGET_OS_IPHONE)`
  - to:
  - `(defined(TARGET_OS_OSX) && TARGET_OS_OSX) || (!defined(TARGET_OS_OSX) && defined(TARGET_OS_MAC) && TARGET_OS_MAC)`
- Related symbols: `TARGET_OS_OSX`, `TARGET_OS_MAC`, `TARGET_OS_IPHONE`, `SLJIT_MAP_JIT`, `apple_update_wx_flags`.

**Dependencies**
- Apple SDK header: `TargetConditionals.h`.
- SLJIT allocator internals under PCRE2 (`deps/sljit/sljit_src/allocator_src/...`).
- Compiler behavior enforcing C99+ no implicit declarations.

**Integration role**
- Lives in GLib’s vendored/package patch set for PCRE2; applied during packaging/build, not app runtime logic.
- Stabilizes cross-Apple builds (including non-iPhone/Mac Apple targets like tvOS) by making conditional compilation resilient to SDK macro differences.

**Risks / caveats**
- No-op `SLJIT_UPDATE_WX_FLAGS` avoids compile failure but could mask platform-specific WX state handling if that path ever requires real behavior.
- Broadened platform condition may include targets with subtly different executable-memory policies; runtime JIT behavior should be validated, not just compile success.

**Study notes**
- Check whether these commits are upstreamed in newer PCRE2/SLJIT versions to avoid long-term patch carry.
- Validate both build and runtime:
  - macOS/iOS paths with JIT enabled.
  - tvOS/other Apple SDKs where `TARGET_OS_OSX` may be absent.
  - non-JIT build configurations to confirm allocator path remains safe.

