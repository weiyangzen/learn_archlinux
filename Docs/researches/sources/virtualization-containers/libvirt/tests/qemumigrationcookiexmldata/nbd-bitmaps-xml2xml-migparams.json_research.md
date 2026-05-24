# Research: sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/nbd-bitmaps-xml2xml-migparams.json

Source group: `group-029788-70bfebcabe42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/basic-xml2xml-in.xml`
- **Purpose:** Minimal input fixture for qemu migration cookie XML parsing/serialization.
- **Important symbols/configuration:** Root `<qemu-migration>` with identity fields only: `name`, VM `uuid`, `hostname`, `hostuuid`.
- **Dependencies:** Consumed by libvirt test logic that performs XML->XML conversion.
- **Integration role:** Baseline case to confirm required fields survive conversion even with no optional blocks.
- **Risks:** Very small fixture may miss regressions in optional sections; host identity values are intentionally mutable in paired outputs.
- **Study notes:** Compare directly with `basic-xml2xml-out.xml` to understand default insertion and host rewrite behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/basic-xml2xml-out.xml`
- **Purpose:** Expected normalized output for the minimal cookie case.
- **Important symbols/configuration:** `hostname`/`hostuuid` differ from input; empty `<capabilities>` is present.
- **Dependencies:** Serializer/defaulting rules in migration-cookie code path.
- **Integration role:** Verifies canonical output shape, including default capabilities container.
- **Risks:** Tests can become brittle if canonicalization rules for host identity or empty containers change.
- **Study notes:** Shows that output is not a pure echo; it is context-normalized.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/full-xml2xml-in.xml`
- **Purpose:** High-coverage input fixture for full migration cookie content.
- **Important symbols/configuration:** Top-level `feature`, `graphics`, `lockstate`, embedded full `<domain>`, `network`, `nbd`, `statistics`, CPU mode/settings, `allowReboot`, migration `capabilities`.
- **Dependencies:** Domain XML parser, migration cookie parser, capability/statistics/nbd/bitmap-related schema support.
- **Integration role:** Exercises broad serialization surface, including nested device and CPU definitions plus migration telemetry.
- **Risks:** Large fixture is sensitive to schema evolution; minor formatting or default-policy changes can break expected-output tests.
- **Study notes:** Good reference for what migration cookie may carry beyond simple identity (domain snapshot + migration runtime metadata).

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/full-xml2xml-out.xml`
- **Purpose:** Expected normalized output for full fixture conversion.
- **Important symbols/configuration:** Host identity rewritten; retains large domain/nbd/statistics/cpu/capabilities content; omits some input-only flags (`<feature .../>` entries and `allowReboot` from input are absent here).
- **Dependencies:** Canonicalization and filter rules in xml2xml migration-cookie transformation.
- **Integration role:** Defines authoritative post-conversion representation for comprehensive migration state.
- **Risks:** Silent dropping of fields is intentional here; if semantics change, regressions may appear as fixture drift rather than runtime failures.
- **Study notes:** Diffing against `full-xml2xml-in.xml` identifies which fields are persisted vs normalized away.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/modern-dom-out-dest.xml`
- **Purpose:** Expected output for “modern domain” migration cookie (destination-side expectation).
- **Important symbols/configuration:** Includes `memory-hotplug` and `cpu-hotplug` features, spice graphics endpoint, empty capabilities container.
- **Dependencies:** Modern-domain serialization path and feature advertisement handling.
- **Integration role:** Validates destination rendering for modern feature set.
- **Risks:** Feature flags and graphics defaults may vary across versions, making this fixture version-sensitive.
- **Study notes:** Pair with `modern-dom-out-source.xml`; they are identical in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/modern-dom-out-source.xml`
- **Purpose:** Expected source-side output for same modern-domain scenario.
- **Important symbols/configuration:** Same fields/values as destination fixture.
- **Dependencies:** Source/destination output code paths should converge for this case.
- **Integration role:** Guards against asymmetric serialization between source and destination modes.
- **Risks:** If source/dest behavior intentionally diverges later, this equality assumption becomes a maintenance hotspot.
- **Study notes:** Equality with dest fixture suggests role-independent output for these fields.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/nbd-bitmaps-xml2xml-in.xml`
- **Purpose:** Input fixture focused on NBD disks plus block dirty bitmap migration metadata.
- **Important symbols/configuration:** `<nbd>` disk capacities, custom CPU model/features, migration `capabilities` including `dirty-bitmaps`, `<blockDirtyBitmaps>` aliases, plus input-only `<feature name='lockstate'/>` and `allowReboot`.
- **Dependencies:** NBD migration, bitmap mapping support, CPU compatibility serialization.
- **Integration role:** Tests preservation of dirty bitmap descriptors and related migration capabilities through xml2xml processing.
- **Risks:** Bitmap alias/name coupling is error-prone; CPU feature lists are long and can drift with compatibility policy updates.
- **Study notes:** Designed to pair with JSON migration parameters fixture for bitmap mapping behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/nbd-bitmaps-xml2xml-migparams.json`
- **Purpose:** Migration parameters fixture for block bitmap mapping.
- **Important symbols/configuration:** `block-bitmap-mapping` list with `node-name`, disk `alias`, per-bitmap `name`/`alias`; bitmap `a` includes `transform.persistent: true`.
- **Dependencies:** QEMU migration parameter ingestion and mapping from libvirt disk aliases to node/bitmap aliases.
- **Integration role:** Supplements XML fixtures where bitmap transport behavior requires JSON-side migration params.
- **Risks:** Alias mismatch (`node-name`/disk alias/bitmap alias) can silently break mapping semantics.
- **Study notes:** Only bitmap `a` has explicit transform, useful for testing selective transform propagation.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumigrationcookiexmldata/nbd-bitmaps-xml2xml-out.xml`
- **Purpose:** Expected normalized output for NBD+bitmaps xml2xml conversion.
- **Important symbols/configuration:** Host identity rewritten; preserves NBD disks, CPU model/features, capabilities, and `blockDirtyBitmaps`; omits input-only `feature lockstate` and `allowReboot`.
- **Dependencies:** Same canonicalization/filter rules as other xml2xml fixtures plus dirty bitmap serialization.
- **Integration role:** Confirms that bitmap metadata survives while non-canonical fields are dropped.
- **Risks:** If lockstate/allowReboot semantics become required for this path, this fixture will mask or fail new behavior until updated.
- **Study notes:** Key regression target for incremental backup migration compatibility (bitmap retention).

