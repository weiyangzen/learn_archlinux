# Research: sources/base-system/systemd/test/fuzz/fuzz-unit-file/ask-password-console.path

Source group: `group-008937-f5ae400e1fb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/ask-password-console.path`
- **Purpose:** Realistic `.path` unit sample for password prompt dispatch; watches `/run/systemd/ask-password`.
- **Key config/symbols:** `DirectoryNotEmpty=`, `MakeDirectory=yes`, `ConditionPathExists=!/run/plymouth/pid`, explicit boot ordering and shutdown conflicts.
- **Dependencies/integration:** Tied to `systemd-ask-password-console.service`, `plymouth-start.service`, `paths.target`, `cryptsetup.target`.
- **Risks:** Ordering/condition regressions could break early-boot password prompting.
- **Study notes:** Good case for path-trigger semantics plus negative condition handling.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/binfmt_misc.automount`
- **Purpose:** `.automount` unit for kernel `binfmt_misc`.
- **Key config/symbols:** `Where=/proc/sys/fs/binfmt_misc`, `ConditionPathExists`, `ConditionPathIsReadWrite`, `DefaultDependencies=no`.
- **Dependencies/integration:** Early boot (`Before=sysinit.target`), depends on procfs kernel interfaces.
- **Risks:** Incorrect condition evaluation could mount in unsupported/read-only environments.
- **Study notes:** Useful for procfs path validation and automount parser coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/directives-all.service`
- **Purpose:** Directive corpus: huge key list spanning many unit types/subsystems.
- **Key config/symbols:** Thousands of `Key=` entries (service/socket/timer/network/sysctl/coredump/etc.), duplicates, deprecated/alias-like names.
- **Dependencies/integration:** Exercises parser tables, key classification, unknown/known directive handling.
- **Risks:** Lookup-table bugs, memory/perf issues, collisions across sections/directive families.
- **Study notes:** This is mainly a grammar/symbol coverage artifact, not a meaningful runtime unit.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/dm-back\x2dslash.swap`
- **Purpose:** `.swap` unit with escaped filename and fstab-style origin.
- **Key config/symbols:** `What=/dev/mapper/...`, `Options=x-systemd.device-timeout=0`, `Priority=11`, very large mixed-unit `TimeoutSec`.
- **Dependencies/integration:** Mirrors `systemd-fstab-generator` output patterns.
- **Risks:** Duration parsing overflow/normalization edge cases.
- **Study notes:** Good for device path escaping and timespan parser robustness.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/empty.scope`
- **Purpose:** Minimal/empty `.scope` section parse case.
- **Key config/symbols:** Only `[Scope]`.
- **Dependencies/integration:** None beyond unit-type recognition.
- **Risks:** Empty-section handling bugs.
- **Study notes:** Baseline parser sanity input.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/github-19178`
- **Purpose:** Regression seed for credential loading syntax.
- **Key config/symbols:** `LoadCredential=passwd.hashed-password.root`.
- **Dependencies/integration:** Service credential subsystem.
- **Risks:** Credential name/path validation regressions.
- **Study notes:** Likely tied to a historical issue (name suggests bug ID provenance).

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/machine.slice`
- **Purpose:** Standard slice unit for VM/container hierarchy.
- **Key config/symbols:** `Before=slices.target`, documentation link.
- **Dependencies/integration:** Parent slice for machine-related services.
- **Risks:** Low; mostly ordering metadata.
- **Study notes:** Reference-quality minimal real unit.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-32991`
- **Purpose:** OSS-Fuzz repro with embedded NUL and `%c` specifier.
- **Key config/symbols:** Corrupted prefix `socket\0`, `IPCNamespacePath=%c`.
- **Dependencies/integration:** Namespace path/specifier expansion logic.
- **Risks:** NUL-handling and specifier expansion safety.
- **Study notes:** Binary contamination case for lexer/tokenizer boundaries.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-33270`
- **Purpose:** Heavily corrupted `.scope` fuzz payload.
- **Key config/symbols:** Misspelled/fragmented keys, repeated sections, control chars, NULs, long garbage runs.
- **Dependencies/integration:** Parser error recovery and key dispatch.
- **Risks:** Crash, OOM, pathological parse time, malformed UTF/control-byte handling.
- **Study notes:** Focus on resilience, not semantics.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-33876`
- **Purpose:** Another large corrupted multi-unit payload crossing service/swap-like fragments.
- **Key config/symbols:** Escapes (`\\\000`), invalid unicode-like sequences, repeated `CPUAffinity`, credential-ish keys, control/NUL bytes.
- **Dependencies/integration:** Escaping parser, numeric parser, list merging, section transitions.
- **Risks:** State-machine confusion and memory-safety in malformed escape handling.
- **Study notes:** Stressor for tokenizer + assignment normalization.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6884`
- **Purpose:** Invalid byte in `ListenNetlink`.
- **Key config/symbols:** `ListenNetlink=�`.
- **Dependencies/integration:** Socket address family parser.
- **Risks:** Non-UTF input handling and enum parser robustness.
- **Study notes:** Minimal invalid-encoding seed.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6885`
- **Purpose:** Specifier edge case in device ACL.
- **Key config/symbols:** `DeviceAllow=%D`.
- **Dependencies/integration:** Specifier expansion + device policy parser.
- **Risks:** Unsupported specifier validation path.
- **Study notes:** Tests placeholder handling in security-sensitive key.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6886`
- **Purpose:** Timer calendar overflow-like seed.
- **Key config/symbols:** `OnCalendar=@88588582097858858`.
- **Dependencies/integration:** Calendar timestamp parser.
- **Risks:** Integer overflow / bounds checking.
- **Study notes:** Compact high-value numeric edge case.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6892`
- **Purpose:** USB function strings validation edge case.
- **Key config/symbols:** `USBFunctionStrings=/`.
- **Dependencies/integration:** USB gadget descriptor parsing.
- **Risks:** Path-like invalid value acceptance/rejection bugs.
- **Study notes:** Tests strictness of string grammar.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6897`
- **Purpose:** Specifier expansion in `Slice` and tmpfs path.
- **Key config/symbols:** `Slice=%H.slice`, `TemporaryFileSystem=%c`.
- **Dependencies/integration:** Hostname and credential-dir specifiers.
- **Risks:** Invalid unit-name expansion or path resolution issues.
- **Study notes:** Cross-check with variant below for normalization differences.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6897-evverx`
- **Purpose:** Same pattern as 6897 but with concrete slice name.
- **Key config/symbols:** `Slice=abc-def.slice`, `TemporaryFileSystem=%c`.
- **Dependencies/integration:** Unit-name parser plus specifier expansion.
- **Risks:** Divergent behavior between literal and expanded forms.
- **Study notes:** Useful A/B input against 6897.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6908`
- **Purpose:** Out-of-range scheduler class value.
- **Key config/symbols:** `IOSchedulingClass=531473`.
- **Dependencies/integration:** Numeric enum parsing in socket units.
- **Risks:** Missing bounds checks.
- **Study notes:** Small targeted numeric fuzz case.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-6917`
- **Purpose:** Extreme `OnCalendar` stress payload with huge repetitive malformed expression.
- **Key config/symbols:** Massive token list, invalid ranges, oversized integers (`65535` etc.), repeated fragments.
- **Dependencies/integration:** Calendar parser complexity and tokenizer performance.
- **Risks:** Algorithmic complexity blowups, recursion/loop path bugs, memory pressure.
- **Study notes:** Prime input for time/space complexity hardening and parser cutoffs.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-7004`
- **Purpose:** Large step divisor in day-of-month calendar expression.
- **Key config/symbols:** `OnCalendar=*-31/2147483640`.
- **Dependencies/integration:** Calendar arithmetic normalization.
- **Risks:** Division/step overflow and invalid schedule handling.
- **Study notes:** Boundary integer near 32-bit limits.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/oss-fuzz-8064`
- **Purpose:** Signal expression overflow seed.
- **Key config/symbols:** `RestartForceExitStatus=RTMIN+2147483644`.
- **Dependencies/integration:** Signal-name arithmetic parser.
- **Risks:** Integer overflow and invalid signal range acceptance.
- **Study notes:** Security-relevant if mishandled in kill/restart logic.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/syslog.socket`
- **Purpose:** Real `syslog.socket` plus extended synthetic socket-key corpus.
- **Key config/symbols:** Core unit ordering/conflicts, UNIX datagram endpoint, many socket directives (protocols, buffers, ACLs, exec hooks, limits), duplicated `[Socket]`.
- **Dependencies/integration:** Activation path for `syslog.service`; interacts with shutdown ordering and emergency behavior.
- **Risks:** Duplicate-key precedence, protocol option validation, broad parser surface.
- **Study notes:** Hybrid of production unit and fuzz-enriched directive coverage.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/systemd-machined.service`
- **Purpose:** Hardened service definition with extra fuzz-like fields.
- **Key config/symbols:** Capability bounding, syscall/address-family restrictions, watchdog, SELinux/AppArmor variants, `FailureActionExitStatus`/`SuccessActionExitStatus` duplicates, `PIDFile=` empty/non-empty, `IODeviceLatencyTargetSec`.
- **Dependencies/integration:** Depends on `machine.slice` and `/var/lib/machines`; D-Bus name `org.freedesktop.machine1`.
- **Risks:** Conflicting duplicate assignments and policy parser edge cases.
- **Study notes:** Good for security option parsing and override resolution.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/systemd-resolved.service`
- **Purpose:** Mostly realistic resolved service with hardening.
- **Key config/symbols:** `Type=notify`, `Restart=always`, `ExecStart=!!...`, capability+ambient caps, syscall/address-family restrictions, runtime dir preservation.
- **Dependencies/integration:** Ordered before `network.target`/`nss-lookup.target`, conflicts with shutdown, installed via alias.
- **Risks:** Prefix handling in `ExecStart=!!`, hardening option compatibility.
- **Study notes:** Strong reference for secure network daemon unit patterns.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/timers.target`
- **Purpose:** Minimal special target for timers.
- **Key config/symbols:** `DefaultDependencies=no`, `Conflicts=shutdown.target`.
- **Dependencies/integration:** Anchor target for timer units in boot graph.
- **Risks:** Low; mostly dependency graph semantics.
- **Study notes:** Baseline target-unit parse/ordering input.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/tmpfiles-clean.timer`
- **Purpose:** Timer unit with exhaustive calendar aliases and mixed timer knobs.
- **Key config/symbols:** Multiple `OnCalendar=` forms (`minutely`..`semiannually` + explicit timestamps), repeated `OnBootSec`/`OnUnitActiveSec`, `RandomizedDelaySec`, `FixedRandomDelay`, `DeferReactivation`, toggled `Persistent`.
- **Dependencies/integration:** Intended to trigger tmpfiles cleanup service (`Unit=foo.service` override in sample).
- **Risks:** Duplicate key override behavior, large delay values, mixed monotonic+calendar semantics.
- **Study notes:** Rich reference for timer parser precedence and normalization.

### `sources/base-system/systemd/test/fuzz/fuzz-unit-file/var-lib-machines.mount`
- **Purpose:** Mount unit for machine image storage.
- **Key config/symbols:** `ConditionPathExists=/var/lib/machines.raw`, `What=...raw`, `Where=/var/lib/machines`, `Type=btrfs`, `Options=loop`.
- **Dependencies/integration:** Supports `systemd-machined` storage expectations.
- **Risks:** Condition/mount-option parsing and path dependency correctness.
- **Study notes:** Clean, realistic mount unit useful for generator/runtime integration checks.

