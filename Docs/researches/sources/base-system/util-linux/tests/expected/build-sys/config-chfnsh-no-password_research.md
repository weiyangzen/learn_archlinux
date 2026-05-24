# Research: sources/base-system/util-linux/tests/expected/build-sys/config-chfnsh-no-password

Source group: `group-009303-59000eb8a532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/build-sys/config-all`
- Purpose: Baseline expected link map for a full/default util-linux build-sys test matrix.
- Important symbols/config: `tool-or-lib: dependency-list` format; entries for binaries, shared libs (`lib*.so.*`), and Python binding (`pylibmount.so`).
- Dependencies: Core cluster is `libblkid`, `libmount`, `libsmartcols`, `libuuid`; optional surface includes `libpam`, `libsystemd`, `libreadline`, `libudev`, `libtinfo`, `libz`.
- Integration role: Golden output used to assert configure/build wiring and transitive link dependencies.
- Risks: High churn risk when build flags/defaults or dependency versions change; ordering/whitespace sensitivity in expected files.
- Study notes: Use as canonical reference when comparing specialized variants below.

### `sources/base-system/util-linux/tests/expected/build-sys/config-all-devel`
- Purpose: Expected map for a developer-oriented “all + devel/tests” configuration.
- Important symbols/config: Includes many `test_*` binaries and module helpers (`partitions`, `superblocks`, `topology`), plus some duplicated keys (`mkfs`, `mount`) and static-style runtime linker hint on `libuuid.so.1.3.0`.
- Dependencies: Adds stronger SELinux/audit/sepol footprint; several tools depend on `libselinux`/`libsepol`.
- Integration role: Validates dev/test build profile and optional developer artifacts.
- Risks: Contains suspicious tokens (`newgrp:  rypt`, `test_kill_pidfdino:` formatting), so it may intentionally capture known output quirks.
- Study notes: Treat as regression oracle for devel profile, not as clean dependency documentation.

### `sources/base-system/util-linux/tests/expected/build-sys/config-all-non-nls`
- Purpose: Expected output for full build with NLS disabled.
- Important symbols/config: Structurally almost identical to `config-all`.
- Dependencies: No obvious dependency deltas versus `config-all`; mainly confirms NLS toggle does not perturb link graph here.
- Integration role: Guards against accidental dependency drift when translation support is off.
- Risks: Easy to become redundant/duplicative with baseline; may hide subtle locale-side changes if test only checks link libs.
- Study notes: Diff against `config-all` should stay minimal.

### `sources/base-system/util-linux/tests/expected/build-sys/config-audit`
- Purpose: Expected map with audit feature enabled.
- Important symbols/config: Audit-specific deltas appear on `hwclock` and `login` (`libaudit`).
- Dependencies: Mostly baseline deps plus targeted audit linkage.
- Integration role: Verifies feature-flagged auth/audit integration without global relinking.
- Risks: If audit integration expands to other tools, this file will fail until updated.
- Study notes: Use focused diffs from baseline to isolate audit impact.

### `sources/base-system/util-linux/tests/expected/build-sys/config-chfnsh-libuser`
- Purpose: Expected dependencies when `chfn/chsh` use libuser path.
- Important symbols/config: `chfn`/`chsh` include `libuser` + PAM + SELinux; wider SELinux spread across `mount`, `namei`, `nsenter`, `sulogin`.
- Dependencies: Security stack is heavier (`libselinux`, `libaudit` in `login`/`hwclock`).
- Integration role: Ensures account-management feature combinations resolve to intended libraries.
- Risks: Multi-feature interaction file; small configure changes can ripple broadly.
- Study notes: Compare with `config-chfnsh-pam` and `config-chfnsh-no-password` to understand auth-mode boundaries.

### `sources/base-system/util-linux/tests/expected/build-sys/config-chfnsh-no-password`
- Purpose: Expected map for `chfn/chsh` without password backend.
- Important symbols/config: `chfn`/`chsh` depend only on `libselinux` (no PAM/libuser).
- Dependencies: Retains broader SELinux/audit context similar to related profiles.
- Integration role: Validates stripped auth path for name/shell change tools.
- Risks: Security-relevant; accidental reintroduction/removal of PAM could go unnoticed without this fixture.
- Study notes: Good minimal reference for non-PAM chfn/chsh behavior.

### `sources/base-system/util-linux/tests/expected/build-sys/config-chfnsh-pam`
- Purpose: Expected map for PAM-backed `chfn/chsh` mode.
- Important symbols/config: `chfn`/`chsh` include `libpam`/`libpam_misc` plus `libselinux`, but no `libuser`.
- Dependencies: Middle ground between libuser and no-password variants.
- Integration role: Confirms PAM-only account tool integration.
- Risks: PAM stack changes are distro-sensitive; expected lines can vary across environments.
- Study notes: Useful triad member with the other `config-chfnsh-*` files for matrix reasoning.

### `sources/base-system/util-linux/tests/expected/build-sys/config-core`
- Purpose: Expected map for “core” build profile.
- Important symbols/config: Similar to baseline with fewer optional links (e.g., no SELinux spread).
- Dependencies: Core libs retained (`blkid/mount/smartcols/uuid`) with common terminal/auth libs.
- Integration role: Defines minimum practical feature set for mainstream builds.
- Risks: Ambiguity between “core” and “all” if profiles drift together.
- Study notes: Use to detect accidental pull-in of optional security/storage features.

### `sources/base-system/util-linux/tests/expected/build-sys/config-cryptsetup`
- Purpose: Expected map with cryptsetup-backed mount integration.
- Important symbols/config: `libmount.so` and `pylibmount.so` gain `libcryptsetup`.
- Dependencies: Targeted addition of `libcryptsetup`; rest close to baseline.
- Integration role: Ensures encrypted-volume support is wired into mount libraries/bindings.
- Risks: ABI/link changes in cryptsetup can affect multiple consumers via `libmount`.
- Study notes: Focus on `libmount` and Python binding deltas.

### `sources/base-system/util-linux/tests/expected/build-sys/config-devel`
- Purpose: Expected map for general devel profile (non “new-mount” variant).
- Important symbols/config: SELinux-enabled mount stack, `script` links `libutempter`, auth binaries include audit/PAM combinations.
- Dependencies: Larger optional stack than baseline (`libselinux`, `libaudit`).
- Integration role: Regression target for common developer build options.
- Risks: Devel profile has broad surface; breakage may originate from many optional knobs.
- Study notes: Good parent reference for `config-devel-non-asan` and `config-devel-non-docs`.

### `sources/base-system/util-linux/tests/expected/build-sys/config-devel-new-mount`
- Purpose: Devel expected map for “new mount” path including static helper targets.
- Important symbols/config: Adds many `*.static: STATIC` entries (`mount`, `umount`, `fdisk`, `losetup`, etc.) and more test helpers.
- Dependencies: Mount stack explicitly carries `libselinux`/`libsepol`; `script` uses `libutempter libutil`.
- Integration role: Validates both dynamic and static artifact sets for alternate mount implementation.
- Risks: Static build outputs are toolchain-sensitive; this file is high-maintenance.
- Study notes: Check both presence and exact naming of static targets during regressions.

### `sources/base-system/util-linux/tests/expected/build-sys/config-devel-non-asan`
- Purpose: Devel profile expected output with AddressSanitizer-related differences removed/disabled.
- Important symbols/config: Very close to `config-devel`; no obvious ASAN markers in this fixture.
- Dependencies: Same major optional libs as `config-devel`.
- Integration role: Ensures non-ASAN devel build remains stable and dependency-consistent.
- Risks: If ASAN starts affecting link closure, this file may need explicit deltas.
- Study notes: Treat as near-clone control profile.

### `sources/base-system/util-linux/tests/expected/build-sys/config-devel-non-docs`
- Purpose: Devel profile with docs-disabled toggle.
- Important symbols/config: Dependency map appears effectively same as `config-devel`.
- Dependencies: Same link graph; docs toggle likely affects packaging/build steps rather than linkage.
- Integration role: Guards that docs option does not perturb binary/library dependencies.
- Risks: Duplicate-like fixtures can mask accidental divergence if not diffed regularly.
- Study notes: Expect no/low diff from `config-devel`.

### `sources/base-system/util-linux/tests/expected/build-sys/config-disable-all`
- Purpose: Expected output when everything is disabled.
- Important symbols/config: Empty file.
- Dependencies: None listed.
- Integration role: Negative control confirming full disable produces no targets.
- Risks: Parser/test harness must treat empty outputs correctly.
- Study notes: Useful sanity check for option gating logic.

### `sources/base-system/util-linux/tests/expected/build-sys/config-enable-schedutils`
- Purpose: Expected output when only scheduler utilities are enabled.
- Important symbols/config: Only `chrt`, `ionice`, `taskset`, `uclampset`.
- Dependencies: No extra libs listed for these targets in this fixture.
- Integration role: Validates narrow feature enablement and target selection.
- Risks: Adding/removing schedutils tools requires fixture updates.
- Study notes: Good minimal positive control opposite of disable-all.

### `sources/base-system/util-linux/tests/expected/build-sys/config-fuzz`
- Purpose: Expected output for fuzz config path.
- Important symbols/config: Empty file.
- Dependencies: None listed.
- Integration role: Likely asserts no standard installable targets under fuzz mode (or disabled generation path).
- Risks: Ambiguous semantics unless paired with test driver logic.
- Study notes: Check surrounding test scripts to confirm intent of emptiness.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-libblkid`
- Purpose: Expected map when `libblkid` support is removed.
- Important symbols/config: Most blkid/mount-oriented tools disappear; survivors rely on `libfdisk`, `libsmartcols`, `libuuid`, base utils.
- Dependencies: Significant contraction of storage stack.
- Integration role: Confirms optionalization boundaries around blkid-dependent tooling.
- Risks: Hidden transitive blkid usage can cause unexpected link failures or fixture drift.
- Study notes: Use this to identify hard blkid coupling in new code.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-libmount`
- Purpose: Expected map without `libmount`.
- Important symbols/config: `mount`, `umount`, `findmnt`, `lsblk`-mount facets disappear; `findfs` and non-mount utilities remain.
- Dependencies: Keeps `libblkid`, `libsmartcols`, `libuuid`; drops mount-centric chain.
- Integration role: Validates clean separation between mount and non-mount components.
- Risks: Easy for new code to accidentally pull `libmount` back in.
- Study notes: Compare with `config-non-libsmartcols` for orthogonal subsystem pruning.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-libs`
- Purpose: Expected map with major util-linux internal libs disabled.
- Important symbols/config: Leaves mostly standalone/basic utilities; many formerly linked tools removed or dep-free.
- Dependencies: External deps remain for select tools (`libpam`, `libsystemd`, `libtinfo`, `libz`, etc.).
- Integration role: Stress-tests modularity and fallback build behavior.
- Risks: Large behavioral difference from normal builds; false confidence if used beyond niche CI lane.
- Study notes: Useful to expose implicit coupling to internal libs.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-libsmartcols`
- Purpose: Expected map without `libsmartcols`.
- Important symbols/config: Table/column-heavy tools (e.g., `lsblk`, `findmnt`, `column`, `ls*` family with smartcols) largely absent.
- Dependencies: Preserves blkid/mount core and UUID/auth basics.
- Integration role: Confirms smartcols is optional and correctly gates UI/reporting tools.
- Risks: User-facing CLI output tools are most affected; regressions likely noticeable.
- Study notes: Good map of which commands are hard-bound to smartcols rendering.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-libuuid`
- Purpose: Expected map when `libuuid` is unavailable.
- Important symbols/config: UUID tools (`uuidd`, `uuidgen`, `uuidparse`) and some fdisk-family libs/targets are removed or dep-trimmed.
- Dependencies: `mkswap`/`swaplabel` fall back to `libblkid` only.
- Integration role: Validates UUID feature degradation paths.
- Risks: UUID assumptions are pervasive in storage flows; subtle runtime fallout possible.
- Study notes: Watch for incomplete stubbing of UUID-dependent code paths.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-nls`
- Purpose: Another expected fixture for non-NLS profile (duplicate path/content class in this work item).
- Important symbols/config: Matches non-NLS full profile pattern.
- Dependencies: Same as baseline core dependency graph.
- Integration role: Likely tied to a different test case stage but same expected linkage.
- Risks: Duplicate fixtures can drift independently by mistake.
- Study notes: Keep synchronized with the earlier `config-all-non-nls` expectation unless test intent diverges.

### `sources/base-system/util-linux/tests/expected/build-sys/config-non-widechar`
- Purpose: Expected output for non-widechar configuration.
- Important symbols/config: Empty file.
- Dependencies: None listed.
- Integration role: Negative/edge profile fixture for character-width feature gating.
- Risks: Without companion test logic, emptiness may be misread as broken generation.
- Study notes: Verify harness interpretation before modifying.

### `sources/base-system/util-linux/tests/expected/build-sys/config-selinux`
- Purpose: Expected map with SELinux enabled.
- Important symbols/config: SELinux links in `libmount`, `mount`, `mkswap`, `pylibmount.so`, `lslogins`, `namei`, `nsenter`, `chfn/chsh`, `sulogin`.
- Dependencies: Adds `libselinux` broadly over baseline.
- Integration role: Regression guard for SELinux integration boundaries.
- Risks: SELinux policy/library version differences can alter linkage subtly.
- Study notes: Use as primary reference for SELinux-related diffs in other profiles.

### `sources/base-system/util-linux/tests/expected/build-sys/config-slang`
- Purpose: Expected map for builds using `slang` UI backend instead of ncurses-widechar in certain tools.
- Important symbols/config: `cfdisk` and `irqtop` use `libslang`; `irqtop` drops `libtinfo` here.
- Dependencies: Mostly baseline plus `libslang` substitution.
- Integration role: Validates alternate TUI backend support.
- Risks: Terminal backend swaps can produce platform-specific link/order differences.
- Study notes: Focus on TUI targets when debugging this profile.

### `sources/base-system/util-linux/tests/expected/build-sys/config-static`
- Purpose: Expected map for static-enabled configuration.
- Important symbols/config: Adds explicit `*.static: STATIC` targets (`blkid`, `fdisk`, `losetup`, `mount`, `nsenter`, `sfdisk`, `umount`, `unshare`).
- Dependencies: Dynamic dependency map largely baseline; static markers are the key delta.
- Integration role: Ensures static artifacts are generated for selected binaries.
- Risks: Static linkage is sensitive to toolchain and dependency availability.
- Study notes: Validate both static target presence and normal dynamic entries during updates.

