# Research: sources/base-system/systemd/mkosi/mkosi.uki-profiles/profile1.conf

Source group: `group-008553-086ca4cfb818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.uki-profiles/profile1.conf`

- **Purpose**: Defines one Unified Kernel Image (UKI) profile (`profile1`) for mkosi/systemd tooling.
- **Important symbols/configuration**:
  - `[UKIProfile]`: section consumed by UKI profile parser.
  - `Profile=` block:
    - `ID=profile1`: unique profile identifier.
    - `TITLE=Profile One`: human-readable name.
  - `Cmdline=testprofile1=1`: kernel command-line fragment associated with this profile.
- **Dependencies**:
  - Relies on mkosi/systemd UKI profile parsing logic and whatever build/runtime flow selects UKI profiles by `ID`.
  - Depends on downstream boot logic honoring appended kernel cmdline parameters.
- **Integration role**:
  - Acts as a selectable boot/build profile variant, likely used to generate or test multiple UKI configurations with distinct cmdline flags.
- **Risks / caveats**:
  - `ID` collisions across profile files would break deterministic selection.
  - `Cmdline` values are opaque strings; malformed or conflicting parameters may cause boot behavior changes.
  - If profile selection is not explicit, this profile may never be exercised.
- **Study notes**:
  - Confirm where these files are discovered (directory scan vs explicit include).
  - Trace how `ID` maps to CLI/config selectors in mkosi/systemd codepaths.
  - Verify whether cmdline is appended, merged, or overrides other cmdline sources.

### `sources/base-system/systemd/mkosi/mkosi.uki-profiles/profile2.conf`

- **Purpose**: Defines a second UKI profile (`profile2`) parallel to `profile1`, enabling a separate boot parameter variant.
- **Important symbols/configuration**:
  - `[UKIProfile]`
  - `Profile=` block:
    - `ID=profile2`
    - `TITLE=Profile Two`
  - `Cmdline=testprofile2=1`
- **Dependencies**:
  - Same parser and profile-selection machinery as `profile1.conf`.
  - Runtime/kernel behavior depends on interpretation of `testprofile2=1`.
- **Integration role**:
  - Provides an alternate profile for multi-profile UKI workflows (testing, matrix builds, profile-based boot entries).
- **Risks / caveats**:
  - Behavioral drift if `profile1`/`profile2` are expected to stay symmetrical but are edited independently.
  - Nonstandard cmdline keys (`testprofile2`) may be inert unless explicitly consumed by init/system components.
- **Study notes**:
  - Compare with other `mkosi.uki-profiles/*.conf` to infer expected schema strictness.
  - Check whether `TITLE` is surfaced in boot menu/UI or only metadata.
  - Validate both profiles are referenced in tests or build recipes; otherwise they may be sample-only fixtures.

