# Research: sources/base-system/networkmanager/docs/sandboxing.md

Source group: `group-003897-078bfc7de381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/docs/meson.build`

**Purpose**
- Defines the docs sub-build layout and a docs consistency test in Meson.

**Important symbols/configuration**
- `subdir('libnm')`: includes libnm documentation build rules.
- `subdir('api')`: includes API documentation build rules.
- `test('check-docs', find_program(join_paths(source_root, 'tools', 'check-docs.sh')), args: [source_root, build_root])`:
  - Registers a Meson test named `check-docs`.
  - Locates `tools/check-docs.sh` from the source root.
  - Passes `source_root` and `build_root` as arguments.

**Dependencies**
- Meson functions: `subdir`, `test`, `find_program`, `join_paths`.
- External script: `tools/check-docs.sh`.

**Integration role**
- Acts as the docs entrypoint in build/test orchestration.
- Ensures docs subcomponents (`libnm`, `api`) are included and validated during test runs.

**Risks**
- If `tools/check-docs.sh` is missing or non-executable, docs test registration/run fails.
- Test behavior depends on script logic outside this file.

**Study notes**
- Next step for deeper understanding: inspect `docs/libnm/meson.build`, `docs/api/meson.build`, and `tools/check-docs.sh` for exact validation criteria.

---

## FILE: `sources/base-system/networkmanager/docs/sandboxing.md`

**Purpose**
- Design/strategy note for hardening `NetworkManager` daemon sandboxing while preserving functionality.

**Important symbols/configuration**
- Core hardening target: drop unneeded Linux capabilities, especially `CAP_DAC_OVERRIDE`.
- Mechanism called out: systemd `CapabilityBoundingSet`.
- SELinux confinement is expected, with policy maintained downstream.
- Key helper/service: `nm-priv-helper.service` as a privileged async executor candidate.
- Main impacted areas:
  - 802.1x/VPN certificate file access patterns.
  - VPN plugin process spawning model.

**Dependencies**
- Runtime/environment dependencies discussed:
  - systemd sandboxing features.
  - SELinux policy behavior.
  - `wpa_supplicant` behavior and its own (currently unsandboxed) access model.
  - D-Bus async IPC potential (`nm-priv-helper` callbacks).
- References to upstream issues/tests:
  - NM issues `#843`, `#71`.
  - CI MR/test reference for 802.1x TLS reproduction.

**Integration role**
- Serves as architectural guidance for future daemon hardening work.
- Connects daemon capability policy, plugin lifecycle design, and credential/certificate handling constraints.
- Frames transition strategy between current behavior and safer execution boundaries.

**Risks**
- Dropping `CAP_DAC_OVERRIDE` can break existing 802.1x/VPN setups relying on permissive file reads.
- VPN plugins currently inherit daemon sandbox; unknown plugin capability needs force broader privileges.
- systemd-only plugin-runner approach would hurt non-systemd portability.
- Async helper-based checks may require refactoring sync call paths.
- Certificate file ownership/context/FUSE edge cases remain hard even with helper mediation.

**Study notes**
- Document favors moving privileged actions out of main daemon over broad capabilities.
- Preferred direction appears to be an NM-managed privileged runner (`nm-priv-helper`) rather than systemd-only plugin services.
- High-leverage follow-up research:
  - Current call sites that synchronously validate cert/password files.
  - Existing `nm-priv-helper` API surface and async patterns.
  - Capability usage audit around VPN spawn and 802.1x file access.

