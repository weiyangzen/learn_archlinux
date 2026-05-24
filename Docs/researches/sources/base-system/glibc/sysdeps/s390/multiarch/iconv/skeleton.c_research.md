# Research: sources/base-system/glibc/sysdeps/s390/multiarch/iconv/skeleton.c

Source group: `group-003009-2d0a9dfcf128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/s390/multiarch/iconv/skeleton.c`

### Purpose
Architecture-specific wrapper for glibc iconv module skeleton on S390. It conditionally reuses the generic implementation via `#include_next`, allowing S390 multiarch build logic to hook in without duplicating core skeleton code.

### Important Symbols / Configuration
- `IGNORE_ICONV_SKELETON`: If defined, this file does nothing.
- `#include_next <iconv/skeleton.c>`: Pulls in the next matching `iconv/skeleton.c` in include search order (the generic skeleton).

### Dependencies
- Preprocessor include-path ordering must place this S390 file before the generic `iconv/skeleton.c`.
- Depends entirely on upstream generic skeleton behavior; no local conversion logic exists here.

### Integration Role
- Lives under `sysdeps/s390/multiarch`, so it participates in glibc’s sysdeps resolution for S390 multiarch builds.
- Serves as a thin indirection layer to keep architecture directory structure consistent while delegating implementation.

### Risks
- Misconfigured include paths could resolve the wrong `skeleton.c` or create recursive include issues.
- Defining `IGNORE_ICONV_SKELETON` unexpectedly can silently disable intended inclusion.
- Since logic is inherited, behavior changes come from generic file updates and may affect S390 implicitly.

### Study Notes
- To understand real conversion-module behavior, inspect the generic `iconv/skeleton.c` brought in by `#include_next`.
- Trace where `IGNORE_ICONV_SKELETON` is set in build flags or headers to identify conditional build paths.
- In sysdeps analysis, treat this file as a dispatch/override point, not an implementation unit.

