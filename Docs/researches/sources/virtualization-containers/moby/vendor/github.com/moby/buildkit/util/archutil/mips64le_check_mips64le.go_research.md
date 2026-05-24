# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64le_check_mips64le.go

Source group: `group-033646-24e63a59a26d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/386_binary.go`
- **Purpose:** Embeds a prebuilt, gzipped Linux/i386 probe binary for runtime support checks on non-386 hosts.
- **Important symbols/config:** `Binary386` constant; build tag `!386`; generated file (`make archutil`).
- **Dependencies:** Consumed by `i386Supported()` via `check(...)`.
- **Integration role:** Data payload for binfmt/QEMU capability probing.
- **Risks:** Opaque binary blob; manual edits are unsafe and will be overwritten.
- **Study notes:** Same generated-binary pattern is used for every non-native architecture.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/386_check.go`
- **Purpose:** Runtime i386 support check on non-386 builds.
- **Important symbols/config:** `i386Supported() -> check("386", Binary386)`; build tag `!386`.
- **Dependencies:** `check` in `check_unix.go`/`check_windows.go`, plus `Binary386`.
- **Integration role:** Called from `SupportedPlatforms`/`WarnIfUnsupported`.
- **Risks:** Behavior depends on host binfmt registration and kernel support.
- **Study notes:** Thin wrapper; correctness mostly inherited from shared `check`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/386_check_386.go`
- **Purpose:** Fast-path when building/running on native 386.
- **Important symbols/config:** `i386Supported()` returns `("", nil)`; build tag `386`.
- **Dependencies:** None external.
- **Integration role:** Avoids probe execution for native arch.
- **Risks:** Returns no variant info (not needed for 386 path here).
- **Study notes:** Native-arch stubs are consistent across most arch files.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/amd64_binary.go`
- **Purpose:** Embeds gzipped Linux/amd64 probe binary for non-amd64 hosts.
- **Important symbols/config:** `Binaryamd64`; build tag `!amd64`; generated.
- **Dependencies:** Used by `amd64Supported()` non-native path.
- **Integration role:** Enables amd64 emulation detection and variant probing.
- **Risks:** Binary blob maintenance delegated to generator; hard to audit inline.
- **Study notes:** amd64 has special variant exit-code handling downstream.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/amd64_check.go`
- **Purpose:** Non-native amd64 support/variant probe entrypoint.
- **Important symbols/config:** `amd64Supported() -> check("amd64", Binaryamd64)`; build tag `!amd64`.
- **Dependencies:** Shared `check`, `Binaryamd64`.
- **Integration role:** Feeds `SupportedPlatforms` with amd64 + variants.
- **Risks:** Incorrect binfmt setup yields false negatives.
- **Study notes:** Only amd64 path interprets variant from process exit code.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/amd64_check_amd64.go`
- **Purpose:** Native amd64 variant detection without emulation probe.
- **Important symbols/config:** `archvariant.AMD64Variant()` from `github.com/tonistiigi/go-archvariant`.
- **Dependencies:** External module `go-archvariant`.
- **Integration role:** Supplies local CPU variant (`v1/v2/v3/v4`) for platform ordering.
- **Risks:** Depends on external library’s CPU feature detection accuracy.
- **Study notes:** This is the only native stub that returns meaningful variant data.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/arm64_binary.go`
- **Purpose:** Embedded gzipped probe binary for arm64 on non-arm64 hosts.
- **Important symbols/config:** `Binaryarm64`; build tag `!arm64`; generated.
- **Dependencies:** `arm64Supported()` wrapper.
- **Integration role:** Runtime capability check for adding linux/arm64 platform.
- **Risks:** Same generated-blob opacity.
- **Study notes:** No variant extraction in this path.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/arm64_check.go`
- **Purpose:** Non-native arm64 support check.
- **Important symbols/config:** `arm64Supported() -> check("arm64", Binaryarm64)`.
- **Dependencies:** shared `check` + `Binaryarm64`.
- **Integration role:** Gate for adding arm64 in detected/warned platform sets.
- **Risks:** Host runtime dependency (binfmt_misc + interpreter availability).
- **Study notes:** Error text flows to warning formatter in `detect.go`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/arm64_check_arm64.go`
- **Purpose:** Native arm64 short-circuit.
- **Important symbols/config:** returns success `("", nil)` under build tag `arm64`.
- **Dependencies:** None.
- **Integration role:** Avoids unnecessary probe on native host.
- **Risks:** No variant detail (acceptable for current logic).
- **Study notes:** Mirrors other native stubs.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/arm_binary.go`
- **Purpose:** Embedded gzipped probe binary for arm (32-bit) on non-arm hosts.
- **Important symbols/config:** `Binaryarm`; build tag `!arm`; generated.
- **Dependencies:** `armSupported()` wrapper.
- **Integration role:** Detects ability to run arm images via emulation.
- **Risks:** Binary provenance hidden unless regeneration pipeline is inspected.
- **Study notes:** Arm handling later adds both default and explicit `v6` platform entries.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/arm_check.go`
- **Purpose:** Non-native arm support check.
- **Important symbols/config:** `armSupported() -> check("arm", Binaryarm)`.
- **Dependencies:** shared `check` + `Binaryarm`.
- **Integration role:** Controls arm platform inclusion and warnings.
- **Risks:** Same runtime emulation dependencies.
- **Study notes:** Tied to arm variant defaulting logic in `detect.go`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/arm_check_arm.go`
- **Purpose:** Native arm short-circuit.
- **Important symbols/config:** `armSupported()` returns success; build tag `arm`.
- **Dependencies:** None.
- **Integration role:** Native success path.
- **Risks:** No variant introspection.
- **Study notes:** `detect.go` compensates by adding `arm/v6` when variant is empty.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/check_unix.go`
- **Purpose:** Core Unix probe executor: decompress embedded binary, chroot-run it, infer support/variant.
- **Important symbols/config:** `withChroot`, `check(arch, bin)`; temp dir `qemu-check`; executable `/check`; amd64 variant mapping via exit codes `65->v1`, `66->v2`.
- **Dependencies:** stdlib (`gzip`, `exec`, `syscall`, etc.), `github.com/pkg/errors`.
- **Integration role:** Shared backend for all non-Windows `*Supported()` wrappers.
- **Risks:** Requires chroot and executable environment assumptions; fragile to kernel/container restrictions; amd64 variant logic only handles v1/v2 in emulated path.
- **Study notes:** `arch` argument is only behaviorally used for amd64 special-case branch.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/check_windows.go`
- **Purpose:** Windows fallback implementation that disables binfmt-based probing.
- **Important symbols/config:** `check(_, _)` always returns `"binfmt is not supported on Windows"` error.
- **Dependencies:** stdlib `errors`.
- **Integration role:** Keeps API shape consistent across OS builds.
- **Risks:** Cross-arch detection unavailable on Windows by design.
- **Study notes:** Upstream callers must tolerate systematic probe failures on Windows.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/detect.go`
- **Purpose:** Public platform detection and validation layer with short-term caching.
- **Important symbols/config:** `SupportedPlatforms(noCache)`, `WarnIfUnsupported`, `CacheMaxAge` (20s), mutex-protected `arr/lastRefresh`, `amd64vector`, warning formatter.
- **Dependencies:** `containerd/platforms`, OCI spec types, `bklog`, all `*Supported()` arch probes.
- **Integration role:** Produces candidate platform list for BuildKit multi-arch behavior and emits actionable warnings for unsupported requested platforms.
- **Risks:** Cache may briefly stale capability changes; global mutable state can complicate tests; warning heuristics rely on substring matching in error text.
- **Study notes:** Linux-only expansion beyond native platform; includes compatibility fallback entries (e.g., arm/v6, amd64 variant chain).

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/loong64_binary.go`
- **Purpose:** Embedded loong64 probe binary for non-loong64 builds.
- **Important symbols/config:** `Binaryloong64`; build tag `!loong64`; generated.
- **Dependencies:** `loong64Supported()`.
- **Integration role:** Allows dynamic loong64 support detection.
- **Risks:** Same generated blob opacity.
- **Study notes:** Standard generated architecture asset pattern.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/loong64_check.go`
- **Purpose:** Non-native loong64 support wrapper.
- **Important symbols/config:** `loong64Supported() -> check("loong64", Binaryloong64)`.
- **Dependencies:** shared `check` + `Binaryloong64`.
- **Integration role:** Used by detection and warning passes.
- **Risks:** Depends on host emulation setup.
- **Study notes:** No variant semantics.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/loong64_check_loong64.go`
- **Purpose:** Native loong64 success stub.
- **Important symbols/config:** returns `("", nil)`; build tag `loong64`.
- **Dependencies:** None.
- **Integration role:** Native path bypasses probe.
- **Risks:** None notable beyond absent variant info.
- **Study notes:** Conforms to native-stub convention.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64_binary.go`
- **Purpose:** Embedded mips64 probe binary for non-mips64 builds.
- **Important symbols/config:** `Binarymips64`; build tag `!mips64`; generated.
- **Dependencies:** `mips64Supported()`.
- **Integration role:** Enables mips64 capability probing.
- **Risks:** Regeneration required for updates; not human-readable.
- **Study notes:** Same generated flow as other arch binaries.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64_check.go`
- **Purpose:** Non-native mips64 support check wrapper.
- **Important symbols/config:** `mips64Supported() -> check("mips64", Binarymips64)`.
- **Dependencies:** shared `check`, `Binarymips64`.
- **Integration role:** Detection and warning decisions.
- **Risks:** Probe reliability tied to host binfmt state.
- **Study notes:** Simple pass-through wrapper.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64_check_mips64.go`
- **Purpose:** Native mips64 success stub.
- **Important symbols/config:** returns `("", nil)` under `mips64` tag.
- **Dependencies:** None.
- **Integration role:** Native fast path.
- **Risks:** No variant detail.
- **Study notes:** Standard native implementation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64le_binary.go`
- **Purpose:** Embedded mips64le probe binary for non-mips64le builds.
- **Important symbols/config:** `Binarymips64le`; build tag `!mips64le`; generated.
- **Dependencies:** `mips64leSupported()`.
- **Integration role:** Runtime support probing for mips64le.
- **Risks:** Binary blob auditability.
- **Study notes:** Mirrors mips64 layout with endian-specific binary payload.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64le_check.go`
- **Purpose:** Non-native mips64le support wrapper.
- **Important symbols/config:** `mips64leSupported() -> check("mips64le", Binarymips64le)`.
- **Dependencies:** shared `check`, `Binarymips64le`.
- **Integration role:** Candidate platform gating and warning checks.
- **Risks:** Runtime failures if qemu handlers absent/misconfigured.
- **Study notes:** Identical structure to other wrappers.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/mips64le_check_mips64le.go`
- **Purpose:** Native mips64le success stub.
- **Important symbols/config:** returns `("", nil)`; build tag `mips64le`.
- **Dependencies:** None.
- **Integration role:** Native no-probe path.
- **Risks:** None major.
- **Study notes:** Boilerplate native specialization.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/ppc64_binary.go`
- **Purpose:** Embedded ppc64 probe binary for non-ppc64 builds.
- **Important symbols/config:** `Binaryppc64`; build tag `!ppc64`; generated.
- **Dependencies:** `ppc64Supported()`.
- **Integration role:** Cross-arch support probing.
- **Risks:** Opaque payload; maintenance via generator only.
- **Study notes:** One of the larger binary blobs; still same lifecycle.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/ppc64_check.go`
- **Purpose:** Non-native ppc64 support check wrapper.
- **Important symbols/config:** `ppc64Supported() -> check("ppc64", Binaryppc64)`.
- **Dependencies:** shared `check`, `Binaryppc64`.
- **Integration role:** Platform list/warning eligibility.
- **Risks:** Depends on host emulation plumbing.
- **Study notes:** Pure wrapper function.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/ppc64_check_ppc64.go`
- **Purpose:** Native ppc64 success stub.
- **Important symbols/config:** returns `("", nil)`; build tag `ppc64`.
- **Dependencies:** None.
- **Integration role:** Native shortcut.
- **Risks:** No variant modeling.
- **Study notes:** Consistent with non-amd64 native stubs.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/ppc64le_binary.go`
- **Purpose:** Embedded ppc64le probe binary for non-ppc64le builds.
- **Important symbols/config:** `Binaryppc64le`; build tag `!ppc64le`; generated.
- **Dependencies:** `ppc64leSupported()`.
- **Integration role:** Enables ppc64le support detection.
- **Risks:** Opaque generated artifact.
- **Study notes:** Paired with ppc64 as endian variant.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/ppc64le_check.go`
- **Purpose:** Non-native ppc64le support wrapper.
- **Important symbols/config:** `ppc64leSupported() -> check("ppc64le", Binaryppc64le)`.
- **Dependencies:** shared `check`, `Binaryppc64le`.
- **Integration role:** Controls platform inclusion/warnings.
- **Risks:** Same qemu/binfmt dependency chain.
- **Study notes:** Minimal architecture-specific logic.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/ppc64le_check_ppc64le.go`
- **Purpose:** Native ppc64le success stub.
- **Important symbols/config:** returns `("", nil)` for `ppc64le`.
- **Dependencies:** None.
- **Integration role:** Native no-op validation.
- **Risks:** None notable.
- **Study notes:** Template-based native file.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/riscv64_binary.go`
- **Purpose:** Embedded riscv64 probe binary for non-riscv64 builds.
- **Important symbols/config:** `Binaryriscv64`; build tag `!riscv64`; generated.
- **Dependencies:** `riscv64Supported()`.
- **Integration role:** RISC-V platform runtime detection.
- **Risks:** Generated binary trust/regeneration concerns.
- **Study notes:** Same architecture-probe pattern.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/riscv64_check.go`
- **Purpose:** Non-native riscv64 support wrapper.
- **Important symbols/config:** `riscv64Supported() -> check("riscv64", Binaryriscv64)`.
- **Dependencies:** shared `check`, `Binaryriscv64`.
- **Integration role:** Inclusion/warn checks for riscv64 platform.
- **Risks:** Host emulation configuration sensitivity.
- **Study notes:** Thin wrapper, shared behavior.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/riscv64_check_riscv64.go`
- **Purpose:** Native riscv64 success stub.
- **Important symbols/config:** returns `("", nil)`; build tag `riscv64`.
- **Dependencies:** None.
- **Integration role:** Native bypass.
- **Risks:** No extra CPU capability modeling.
- **Study notes:** Boilerplate native implementation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/s390x_binary.go`
- **Purpose:** Embedded s390x probe binary for non-s390x builds.
- **Important symbols/config:** `Binarys390x`; build tag `!s390x`; generated.
- **Dependencies:** `s390xSupported()`.
- **Integration role:** Enables s390x runtime support probing.
- **Risks:** Generated blob is hard to inspect manually.
- **Study notes:** Standard generated asset file.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/s390x_check.go`
- **Purpose:** Non-native s390x support wrapper.
- **Important symbols/config:** `s390xSupported() -> check("390x", Binarys390x)` (note: string is `"390x"`).
- **Dependencies:** shared `check`, `Binarys390x`.
- **Integration role:** Called by platform detection and warning code.
- **Risks:** Potential typo/inconsistency (`"390x"` vs `"s390x"`). Currently low impact because `check` only branches specially for `"amd64"`, but risky for future logic/diagnostics.
- **Study notes:** Worth verifying upstream intent/history.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/archutil/s390x_check_s390x.go`
- **Purpose:** Native s390x success stub.
- **Important symbols/config:** returns `("", nil)` under build tag `s390x`.
- **Dependencies:** None.
- **Integration role:** Native fast-path behavior.
- **Risks:** No variant differentiation (none expected here).
- **Study notes:** Completes the recurring `{binary, non-native check, native stub}` triad.

