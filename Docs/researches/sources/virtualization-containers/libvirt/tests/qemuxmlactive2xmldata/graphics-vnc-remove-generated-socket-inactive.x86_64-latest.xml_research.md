# Research: sources/virtualization-containers/libvirt/tests/qemuxmlactive2xmldata/graphics-vnc-remove-generated-socket-inactive.x86_64-latest.xml

Source group: `group-029798-8e13213662d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `channel-unix-source-path-active.x86_64-latest.xml`
- **Purpose:** Active-domain fixture for `qemuxmlactive2xml` channel path handling across many UNIX socket path layouts.
- **Key symbols/config:** `domain@id='1337'`; 10 `channel type='unix'` entries; varied `source@path` patterns (`/var/lib/...`, `/var/run/...`, `/tmp/...`, root path); `target@state='connected'` only on channels `.6`-`.9`.
- **Dependencies/integration role:** Exercises libvirt QEMU channel path normalization and virtio-serial channel state export.
- **Risks/study notes:** Path classification is brittle (domain-name vs domain-id directory forms); runtime `state` fields are expected to be transient vs persistent config.

### `channel-unix-source-path-inactive.x86_64-latest.xml`
- **Purpose:** Inactive counterpart for same channel path matrix.
- **Key symbols/config:** Same 10 UNIX channels/paths, but no `domain@id` and no `target@state`.
- **Dependencies/integration role:** Validates active->inactive projection strips runtime connection state while preserving configured channel endpoints.
- **Risks/study notes:** Confirms that odd but legal paths must round-trip unchanged even when inactive.

### `channel-virtio-state-active.x86_64-latest.xml`
- **Purpose:** Active fixture for virtio channel `state` semantics.
- **Key symbols/config:** Three `channel type='pty'` entries: one `state='connected'`, one `state='disconnected'`, one without state.
- **Dependencies/integration role:** Tests live state reporting from QEMU monitor into active XML for virtio-serial ports.
- **Risks/study notes:** Parser/formatter must distinguish missing state vs explicit disconnected state.

### `channel-virtio-state-inactive.x86_64-latest.xml`
- **Purpose:** Inactive baseline for same virtio channels.
- **Key symbols/config:** Same channel names/addresses, all without `target@state`.
- **Dependencies/integration role:** Ensures runtime channel state is removed from persistent config.
- **Risks/study notes:** Regression risk if disconnected/connected states leak into inactive XML.

### `cpu-model-deprecated-features-off-active.s390x-latest.xml`
- **Purpose:** Active s390x CPU model policy fixture (`deprecated_features='off'`).
- **Key symbols/config:** `<cpu mode='host-model' check='partial' deprecated_features='off'/>`; `machine='s390-ccw-virtio'`; `panic model='s390'`.
- **Dependencies/integration role:** Covers s390-specific CPU feature filtering behavior in active XML.
- **Risks/study notes:** CPU compatibility policy must not be lost when transitioning active/inactive definitions.

### `cpu-model-deprecated-features-off-inactive.s390x-latest.xml`
- **Purpose:** Inactive counterpart for deprecated CPU features disabled.
- **Key symbols/config:** Same CPU tag/attributes, minus runtime `domain@id`.
- **Dependencies/integration role:** Confirms CPU policy is persistent metadata, not runtime-only.
- **Risks/study notes:** Any accidental omission changes guest ABI expectations.

### `cpu-model-deprecated-features-on-active.s390x-latest.xml`
- **Purpose:** Active s390x fixture with deprecated features explicitly enabled.
- **Key symbols/config:** `<cpu ... deprecated_features='on'/>` with otherwise minimal device model.
- **Dependencies/integration role:** Complements `off` case to validate boolean policy round-trip.
- **Risks/study notes:** Incorrect serialization could silently alter CPU feature exposure.

### `cpu-model-deprecated-features-on-inactive.s390x-latest.xml`
- **Purpose:** Inactive counterpart for deprecated-features enabled policy.
- **Key symbols/config:** Same CPU policy retained without live domain attributes.
- **Dependencies/integration role:** Tests persistence of CPU deprecation policy in stored XML.
- **Risks/study notes:** Useful for detecting asymmetric active/inactive CPU formatting bugs.

### `disk-active-commit-active.x86_64-latest.xml`
- **Purpose:** Active block job fixture for `active-commit`.
- **Key symbols/config:** Snapshot top image + `<mirror ... job='active-commit'>` targeting backing block device.
- **Dependencies/integration role:** Exercises libvirt blockjob exposure in active XML (commit operation metadata).
- **Risks/study notes:** Runtime block job fields must not survive into inactive XML; backing chain must remain intact.

### `disk-active-commit-inactive.x86_64-latest.xml`
- **Purpose:** Inactive baseline for same disk after stripping live commit job metadata.
- **Key symbols/config:** Same top qcow2 + backingStore, but no `<mirror>`.
- **Dependencies/integration role:** Validates conversion keeps static topology while removing active blockjob state.
- **Risks/study notes:** If `<mirror>` persists, tooling may mis-detect active commit operations.

### `disk-backing-chains-index-active.x86_64-latest.xml`
- **Purpose:** Stress fixture for indexed backing-chain serialization across many protocols/media.
- **Key symbols/config:** Multiple disks with `source@index` and nested `backingStore@index`; protocols `nbd`, `rbd`, block/file; auth secret; SELinux `seclabel` nested in source; deep chain up to index `25`.
- **Dependencies/integration role:** Tests block layer chain introspection and stable index assignment in active XML.
- **Risks/study notes:** High regression surface: index ordering, mixed transport handling, auth/security label preservation.

### `disk-backing-chains-index-inactive.x86_64-latest.xml`
- **Purpose:** Inactive counterpart of indexed backing-chain stress case.
- **Key symbols/config:** Chain/index structure retained nearly verbatim (minus runtime domain id).
- **Dependencies/integration role:** Confirms chain index metadata is treated as configuration-level output for this test path.
- **Risks/study notes:** Any index drift can break blockcommit/blockpull targeting by index.

### `disk-mirror-active.x86_64-latest.xml`
- **Purpose:** Active block-mirror fixture with multiple mirror forms/states.
- **Key symbols/config:** `mirror job='copy'` on block/file disks; `ready='yes'` and `ready='abort'`; mirror backing chain and qcow2 `metadata_cache` example.
- **Dependencies/integration role:** Exercises live mirror job reporting and nested mirror source/backing formatting.
- **Risks/study notes:** Complex mirror subtrees are easy to mis-serialize; ready-state semantics are runtime-sensitive.

### `disk-mirror-inactive.x86_64-latest.xml`
- **Purpose:** Inactive baseline after mirror job removal.
- **Key symbols/config:** Same disks without any `<mirror>` elements.
- **Dependencies/integration role:** Validates separation of persistent disk definition from transient mirror operations.
- **Risks/study notes:** If mirror metadata remains, restart/redefine flows may become inconsistent.

### `disk-mirror-old-active.x86_64-latest.xml`
- **Purpose:** Active fixture for legacy mirror XML encoding.
- **Key symbols/config:** Legacy-looking `mirror type='file' file='/dev/HostVG/...Copy'` on block-backed source; simpler mirror subtree.
- **Dependencies/integration role:** Backward-compat parser/formatter coverage for old mirror schema variants.
- **Risks/study notes:** Legacy/new schema coexistence can cause normalization mismatches.

### `disk-mirror-old-inactive.x86_64-latest.xml`
- **Purpose:** Inactive baseline for legacy mirror case.
- **Key symbols/config:** Mirror nodes removed; base disks preserved.
- **Dependencies/integration role:** Ensures even legacy-form live mirror info is stripped from inactive config.
- **Risks/study notes:** Important for compatibility when upgrading libvirt across versions.

### `genid-active.x86_64-latest.xml`
- **Purpose:** Active fixture for explicit VM Generation ID persistence.
- **Key symbols/config:** `<genid>e9392370-...</genid>` plus ACPI feature enabled.
- **Dependencies/integration role:** Tests generation-id handling in active XML export.
- **Risks/study notes:** GenID is guest-visible identity/state signal; accidental mutation breaks guest expectations (e.g., replication/snapshot logic).

### `genid-auto-active.x86_64-latest.xml`
- **Purpose:** Active fixture for auto-generated GenID path.
- **Key symbols/config:** `<genid>00010203-0405-4607-8809-0a0b0c0d0e0f</genid>` canonical UUID-like value.
- **Dependencies/integration role:** Covers auto-assigned generation-id serialization while domain is running.
- **Risks/study notes:** Must remain stable unless lifecycle event mandates regeneration.

### `genid-auto-inactive.x86_64-latest.xml`
- **Purpose:** Inactive counterpart for auto GenID case.
- **Key symbols/config:** Same GenID retained in persistent XML.
- **Dependencies/integration role:** Confirms GenID is persistent config/state, not ephemeral runtime flag.
- **Risks/study notes:** Losing GenID on redefine would create guest-visible discontinuity.

### `genid-inactive.x86_64-latest.xml`
- **Purpose:** Inactive counterpart for explicit GenID fixture.
- **Key symbols/config:** Explicit GenID unchanged from active variant.
- **Dependencies/integration role:** Validates consistent active/inactive GenID round-trip.
- **Risks/study notes:** Good control case against accidental GenID regeneration.

### `graphics-vnc-remove-generated-socket-active.x86_64-latest.xml`
- **Purpose:** Active VNC socket fixture related to generated-socket cleanup behavior.
- **Key symbols/config:** `graphics type='vnc'` with `socket` on both graphics and `listen`; path includes `domain-99-.../delete.this.socket`.
- **Dependencies/integration role:** Exercises logic around auto-generated VNC UNIX socket paths in active definitions.
- **Risks/study notes:** Ambiguous ownership of socket path (user-provided vs generated) can lead to over-aggressive stripping or leakage.

### `graphics-vnc-remove-generated-socket-inactive.x86_64-latest.xml`
- **Purpose:** Inactive companion for generated-socket handling.
- **Key symbols/config:** Same VNC socket/listen payload without runtime domain id.
- **Dependencies/integration role:** Checks whether conversion path preserves or removes socket fields consistently for inactive XML.
- **Risks/study notes:** Misclassification could break reconnect behavior or stale socket cleanup expectations.

### `seclabel-static-labelskip-active.x86_64-latest.xml`
- **Purpose:** Active SELinux labeling fixture combining static domain label with per-source `labelskip`.
- **Key symbols/config:** Disk source includes `<seclabel model='selinux' labelskip='yes'/>`; domain-level static SELinux `label`/`imagelabel`.
- **Dependencies/integration role:** Tests interaction between domain security policy and live per-device relabel-skip metadata.
- **Risks/study notes:** Incorrect propagation of `labelskip` can cause either relabel failures or unintended relabeling.

### `seclabel-static-labelskip-inactive.x86_64-latest.xml`
- **Purpose:** Inactive counterpart where transient per-source `labelskip` is removed.
- **Key symbols/config:** Disk source no longer has nested `seclabel`; domain static SELinux label remains.
- **Dependencies/integration role:** Verifies active-only device labelskip metadata is not persisted.
- **Risks/study notes:** Key distinction: persistent domain label policy vs runtime source labeling hints.

