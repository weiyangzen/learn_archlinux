# Research: sources/base-system/systemd/src/pcrlock/pcrlock.d/350-action-efi-application.pcrlock

Source group: `group-008763-aa918472e215`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `350-action-efi-application.pcrlock`
- **Purpose:** Defines an expected TPM PCR event for launching an EFI application stage.
- **Important symbols/config:** One `records` entry, targeting `pcr: 4`, with fixed digests for `sha1`, `sha256`, `sha384`, `sha512`.
- **Dependencies:** Depends on TPM PCR measurement behavior and whichever component emits this stage-specific extension into PCR 4.
- **Integration role:** Early anchor in a `pcrlock.d` sequence; likely contributes to policy composition for boot attestation/unlock.
- **Risks:** PCR 4 values can vary across bootloader/firmware flows; strict pinning can break unlock after legitimate boot path changes.
- **Study notes:** Compare with adjacent `3xx/7xx` files to map full measured-boot chain and confirm whether PCR 4 is reserved for EFI binary execution in this repo’s model.

### `750-enter-initrd.pcrlock`
- **Purpose:** Captures expected PCR state transition for entering initrd.
- **Important symbols/config:** Single `pcr: 11` record with four hash-algorithm digests.
- **Dependencies:** Relies on systemd/boot measurement logic that extends phase markers into PCR 11.
- **Integration role:** Mid-boot phase marker; likely separates pre-initrd and initrd trust boundaries.
- **Risks:** Any initrd phase marker format/version change invalidates these exact digests.
- **Study notes:** Track PCR 11 progression across `750`, `800`, `850`, `900`, `950`, `990` to understand lifecycle sequencing.

### `750-os-separator.pcrlock`
- **Purpose:** Inserts a separator value across multiple PCRs to delimit OS-related measurement scope.
- **Important symbols/config:** `records` for PCRs `0,1,2,3,4,5,6,7,9,12,13,14`; all share identical digest values per algorithm.
- **Dependencies:** Requires deterministic separator extension behavior and consistent PCR bank availability.
- **Integration role:** Broad reset/separation marker across platform and OS-relevant PCRs; creates a clean boundary before later measurements.
- **Risks:** High coupling to platform PCR semantics; missing/extra PCR usage on some hardware can cause policy mismatch.
- **Study notes:** Notably excludes PCR `8,10,11,15`; verify whether those are intentionally reserved for other measurement classes in this systemd policy set.

### `770-nvpcr-separator.pcrlock`
- **Purpose:** Defines a dedicated separator event for NV-PCR related flow.
- **Important symbols/config:** One record at `pcr: 9` with fixed multi-algorithm digests.
- **Dependencies:** Depends on a component that performs this exact separator extension to PCR 9.
- **Integration role:** Fine-grained boundary specific to PCR 9, likely around NVRAM/auxiliary policy-linked measurements.
- **Risks:** PCR 9 is often used variably by platforms; portability issues may appear across firmware vendors.
- **Study notes:** Correlate with `750-os-separator` (which also touches PCR 9) to confirm intended ordering and cumulative digest evolution.

### `800-leave-initrd.pcrlock`
- **Purpose:** Records expected PCR 11 state when leaving initrd.
- **Important symbols/config:** Single PCR 11 record with four algorithm digests.
- **Dependencies:** Depends on deterministic phase-marker extension after initrd handoff.
- **Integration role:** Transition marker from initrd to main system boot phase.
- **Risks:** Drifts if initrd handoff logic or marker strings change.
- **Study notes:** Treat as second step in PCR 11 phase chain after `750-enter-initrd`.

### `850-sysinit.pcrlock`
- **Purpose:** Encodes PCR 11 value for sysinit phase.
- **Important symbols/config:** One `pcr: 11` record, fixed digests for four hash algorithms.
- **Dependencies:** Requires consistent sysinit phase measurement.
- **Integration role:** Establishes a trust checkpoint during early userspace initialization.
- **Risks:** Service ordering or phase-marker updates can invalidate pinned digest.
- **Study notes:** Useful checkpoint for debugging unlock failures that occur after initrd but before full readiness.

### `900-ready.pcrlock`
- **Purpose:** Defines PCR 11 state for system “ready” phase.
- **Important symbols/config:** Single PCR 11 record with digest set across SHA-1/256/384/512.
- **Dependencies:** Depends on “ready” marker emission by boot/userspace flow.
- **Integration role:** Late-boot attestation checkpoint before steady-state runtime.
- **Risks:** Any change in readiness marker semantics breaks strict digest match.
- **Study notes:** Compare against `850-sysinit` and `950-shutdown` to model full operational lifecycle.

### `950-shutdown.pcrlock`
- **Purpose:** Captures PCR 11 measurement for shutdown phase.
- **Important symbols/config:** One PCR 11 record with multi-bank digests.
- **Dependencies:** Requires shutdown marker to be measured consistently before power-off/reboot.
- **Integration role:** Extends policy coverage into teardown lifecycle, not only boot.
- **Risks:** Shutdown path variance (fast reboot, crash, forced poweroff) may bypass expected measurement.
- **Study notes:** Verify whether policy consumers require this phase or treat it as optional depending on reboot mode.

### `990-final.pcrlock`
- **Purpose:** Final PCR 11 terminal marker in this sequence.
- **Important symbols/config:** Single `pcr: 11` record, fixed digests for four algorithms.
- **Dependencies:** Depends on finalization event being measured consistently at end of lifecycle chain.
- **Integration role:** End-state anchor for complete phase progression; likely used to close policy graph.
- **Risks:** Terminal events can be sensitive to versioning and edge shutdown/recovery paths.
- **Study notes:** Sequence numbering (`990`) and naming suggest this is the last expected PCR 11 checkpoint; validate ordering assumptions in loader/policy assembly logic.

