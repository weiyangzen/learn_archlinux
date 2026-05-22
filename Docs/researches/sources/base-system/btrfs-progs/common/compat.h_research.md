# Research: sources/base-system/btrfs-progs/common/compat.h

- Purpose: Provides Android-only API surface for missing pthread and `qsort_r` interfaces.
- Important symbols/config: Defines cancel-related pthread constants, declares replacement pthread APIs and `qsort_r`; guarded entirely by `#ifdef __ANDROID__`.
- Dependencies: Requires `<pthread.h>` on Android; consumed by modules using generic sort/cancel code paths.
- Integration role: Header-level portability contract allowing core code to compile unchanged across libc variants.
- Risks: Divergence from host libc behavior can surprise callers if they rely on strict cancellation semantics.
- Study notes: Non-Android builds effectively ignore this header content.
