# Research: sources/base-system/polkit/actions/org.freedesktop.policykit.policy.in

Source group: `group-004328-bcfe169256c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/polkit/actions/meson.build`

### Purpose
Build/install rule for the polkit action policy XML, including localization merge during Meson build.

### Important symbols / configuration
- `policy = 'org.freedesktop.policykit.policy'`
  - Base filename used for input template and output artifact naming.
- `i18n.merge_file(...)`
  - `input: policy + '.in'` → consumes `org.freedesktop.policykit.policy.in`.
  - `output: '@BASENAME@'` → output keeps source basename after processing.
  - `po_dir: po_dir` → translation catalog directory (provided elsewhere).
  - `data_dirs: its_dir` → ITS metadata directory for XML/i18n extraction.
  - `install: true`
  - `install_dir: pk_pkgactiondir` → destination for polkit action definitions.

### Dependencies
- Meson `i18n` module.
- External variables from parent build context: `po_dir`, `its_dir`, `pk_pkgactiondir`.
- The `.in` policy template file.

### Integration role
Connects policy definition authoring (`.policy.in`) to installable runtime policy XML consumed by polkit at system level.

### Risks
- If `po_dir`/`its_dir` are misconfigured, translations may fail or be incomplete.
- Wrong `install_dir` can make policy undiscoverable by polkit.
- `@BASENAME@` behavior depends on Meson conventions; renames could break expected installed filename.

### Study notes
- Check where `po_dir`, `its_dir`, and `pk_pkgactiondir` are defined to confirm install path and localization flow.
- Verify installed artifact name/path in packaging outputs.

---

## FILE: `sources/base-system/polkit/actions/org.freedesktop.policykit.policy.in`

### Purpose
Template XML policy declaring a core polkit action: `org.freedesktop.policykit.exec` (run program as another user).

### Important symbols / configuration
- XML doctype:
  - `polkit Policy Configuration 1.0` DTD reference.
- `<vendor>` / `<vendor_url>`
  - Metadata shown in policy tooling/UI.
- `<action id="org.freedesktop.policykit.exec">`
  - `<description>`: “Run a program as another user”
  - `<message>`: auth prompt text.
  - `<defaults>`:
    - `<allow_any>auth_admin</allow_any>`
    - `<allow_inactive>auth_admin</allow_inactive>`
    - `<allow_active>auth_admin</allow_active>`

### Dependencies
- polkit daemon/rules engine loading policy XML from installed action directory.
- DTD/schema expectations for policy syntax.
- i18n merge pipeline (from Meson file) for localizable strings.

### Integration role
Defines default authorization requirements for privilege-escalation-like execution action; provides canonical action ID used by callers/polkit checks.

### Risks
- All contexts require `auth_admin`; changing defaults here would materially alter system security posture.
- Invalid XML/DTD mismatch can prevent policy load.
- User-facing strings are security-relevant UX; ambiguous phrasing could mislead prompts.

### Study notes
- Trace where `org.freedesktop.policykit.exec` is referenced in source/runtime callers.
- Compare with distro overrides or additional rules to understand effective policy at runtime.

