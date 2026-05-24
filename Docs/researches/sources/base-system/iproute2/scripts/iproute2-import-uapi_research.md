# Research: sources/base-system/iproute2/scripts/iproute2-import-uapi

Source group: `group-003356-39aa7a14ea6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/scripts/iproute2-import-uapi`

### Purpose
Automates importing sanitized Linux kernel UAPI headers into `iproute2`’s `include/uapi` tree, then commits the update with provenance to a specific kernel revision.

### Important Symbols / Configuration
- `LINUX_GIT` (required env): path to kernel git checkout; script exits if missing.
- `ARCH="x86_64"`: forces header generation for x86_64 context.
- `mkopt="-j$(nproc)"`: parallel make jobs (fallback branch is effectively dead due to command substitution behavior).
- Optional arg `$1`: commit/tag/branch to `git checkout` in kernel repo before export.
- `desc`: commit description for commit message; prefers exact tag via `git describe --exact-match`, else short hash + subject.
- `kobj=$(mktemp -d)`: temporary out-of-tree build/output dir.

### Dependencies
- Shell/tools: `bash`, `git`, `make`, `mktemp`, `find`, `sed`, `sort`, `cp`, `mkdir`.
- Kernel build targets: `allmodconfig`, `prepare`, `headers_install`.
- Assumes script is run from iproute2 repo root (uses relative `include/uapi` and runs `git add/commit` there).

### Integration Role
- Acts as a maintenance/update utility for vendored kernel UAPI headers in iproute2.
- Copies current matching headers, then iteratively resolves transitive `#include <...>` dependencies by adding missing headers (excluding `asm/` arch-dependent ones).
- Stages and creates a signed-off commit (`-s`) with message template “Update kernel headers” and source commit descriptor.

### Risks / Caveats
- `git checkout "$1"` mutates the kernel repo working state and does not restore prior branch/commit.
- `ARCH` is fixed to x86_64; portability/coverage for other arch-specific generated headers is intentionally limited.
- Excludes `asm/` headers during dependency expansion; potential missing includes if consumers rely on them.
- Requires successful kernel config/build prep; heavy operation and sensitive to kernel tree/toolchain state.
- Auto-commits directly; no dry-run/confirmation step.

### Study Notes
- Header sync strategy is two-phase:
1. Bulk replace existing `include/uapi/**/*.h` from `headers_install` output.
2. Repeat include-scan over `*.[ch]` to pull in missing non-`asm/` headers until fixed point.
- The iterative loop is key for nested include closure without hardcoding header lists.
- Commit metadata preserves traceability to kernel source revision (`desc`).

