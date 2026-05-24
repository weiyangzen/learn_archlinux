# Research: sources/virtualization-containers/moby/integration-cli/fixtures/credentialspecs/valid.json

Source group: `group-032703-b554cfe40e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration-cli/fixtures/credentialspecs/valid.json`

**Purpose**
- Test fixture representing a **valid Windows credential spec** JSON for container integration tests.
- Used to verify parsing/acceptance of credential spec content (likely gMSA-related) in `integration-cli` flows.

**Important Symbols / Configuration**
- `CmsPlugins`: includes `"ActiveDirectory"` indicating AD-backed credential material.
- `DomainJoinConfig`:
  - `Sid`: domain SID.
  - `MachineAccountName`: `"MusicStoreAcct"` (service/machine account identifier in spec).
  - `Guid`: unique identifier for domain join config object.
  - `DnsTreeName`, `DnsName`: both `"hyperv.local"`.
  - `NetBiosName`: `"hyperv"`.
- `ActiveDirectoryConfig.GroupManagedServiceAccounts`:
  - Two entries with same `Name` (`MusicStoreAcct`) and scopes:
    - FQDN scope: `"hyperv.local"`
    - NetBIOS scope: `"hyperv"`

**Dependencies**
- Depends on Windows/AD credential spec schema conventions (domain join + AD config fields).
- Logical dependency on environments that understand AD plugin and gMSA-style account scoping.

**Integration Role**
- Acts as a canonical “happy-path” sample in fixture-based tests.
- Complements invalid/malformed fixtures by defining expected valid structure and key combinations (especially dual scope forms).

**Risks / Edge Considerations**
- Hardcoded domain/account values may not map to real test infrastructure; safe as static fixture but brittle if tests assume live domain resolution.
- Dual scope entries could mask validation differences between FQDN and NetBIOS handling if tests don’t assert both paths explicitly.
- Schema drift risk: if upstream credential spec format changes, fixture may become outdated while still syntactically valid JSON.

**Study Notes**
- Compare against sibling invalid fixtures to identify strict vs lenient validation points.
- Track where this fixture is loaded in integration tests to understand whether validation is schema-only or runtime/environment-aware.
- Useful anchor for documenting minimum required fields for “valid” credential specs in this codebase.

