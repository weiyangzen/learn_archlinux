# Research: sources/virtualization-containers/libvirt/tests/storagevolxml2argvdata/qcow2-nobacking-convert-prealloc-compat.argv

Source group: `group-029832-d395b1b047d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `iso-input.argv`
- **Purpose:** Expected `qemu-img convert` command for importing a raw ISO into another raw volume.
- **Important symbols/config:** `convert`, `-f raw`, `-O raw`, source `test.iso`, target `sparse.img`.
- **Dependencies:** `qemu-img` convert path for file-backed raw volumes.
- **Integration role:** Validates XML-to-argv translation for ISO-as-input conversion workflows.
- **Risks/study notes:** Confirms explicit format declaration on both ends; avoids format auto-detect ambiguity.

### FILE: `iso.argv`
- **Purpose:** Expected `qemu-img create` invocation for an ISO-named raw volume.
- **Important symbols/config:** `create`, `-f raw`, capacity `1024K`.
- **Dependencies:** `qemu-img` create semantics for raw format.
- **Integration role:** Baseline creation case for raw/file-backed volume argv generation.
- **Risks/study notes:** “`.iso`” filename does not imply ISO filesystem behavior; test checks command synthesis only.

### FILE: `logical-from-qcow2.argv`
- **Purpose:** Expected conversion from qcow2 file to raw logical volume device.
- **Important symbols/config:** `-f qcow2`, `-O raw`, target `/dev/HostVG/Swap`.
- **Dependencies:** `qemu-img` device target support; host LVM pathing.
- **Integration role:** Covers file-to-block backend transitions.
- **Risks/study notes:** Real execution would write block device; fixture should remain non-executed golden data.

### FILE: `luks-cipher.argv`
- **Purpose:** LUKS volume creation with explicit crypto parameters.
- **Important symbols/config:** `-f luks`, `--object secret,...`, `-o key-secret=...,cipher-alg=...,cipher-mode=...,hash-alg=...,ivgen-*`.
- **Dependencies:** `qemu-img` LUKS support and secret object handling.
- **Integration role:** Validates advanced encryption option mapping from XML.
- **Risks/study notes:** Highly version-sensitive option set; secret file path is placeholder.

### FILE: `luks-convert-encrypt.argv`
- **Purpose:** Two-step encrypted-to-encrypted conversion (create destination LUKS, then convert using image opts).
- **Important symbols/config:** `--image-opts`, `--target-image-opts`, `-n`, dual `--object secret`, `driver=luks,...,key-secret=...`.
- **Dependencies:** qemu block-layer image-opts parser; source and target key secrets.
- **Integration role:** Tests multi-command workflows and secret wiring for both endpoints.
- **Risks/study notes:** Secret ID consistency is critical; `-n` assumes target pre-created.

### FILE: `luks-convert-encrypt2fileqcow2.argv`
- **Purpose:** Convert encrypted LUKS source into plain qcow2 destination.
- **Important symbols/config:** destination pre-create `-f qcow2 -o compat=1.1`; convert with source `driver=luks` + secret, target `driver=qcow2`.
- **Dependencies:** LUKS decryption path + qcow2 writer.
- **Integration role:** Covers decrypt-and-reformat flow into qcow2 file backend.
- **Risks/study notes:** Split create/convert sequencing must match harness expectations.

### FILE: `luks-convert-encrypt2fileraw.argv`
- **Purpose:** Convert encrypted LUKS source into raw file destination.
- **Important symbols/config:** raw destination pre-created; `driver=luks` source with secret, `driver=raw` target.
- **Dependencies:** Same decryption dependency, raw target driver.
- **Integration role:** Decrypt path coverage for raw output backend.
- **Risks/study notes:** Validates `--target-image-opts` raw target syntax rather than `-O raw` form.

### FILE: `luks-convert-qcow2.argv`
- **Purpose:** Convert qcow2 source into LUKS destination.
- **Important symbols/config:** destination LUKS `create`; convert source `driver=qcow2`, target `driver=luks,key-secret=...`.
- **Dependencies:** qcow2 read + LUKS write support.
- **Integration role:** Encrypt-on-convert direction (opposite of decrypt cases).
- **Risks/study notes:** Requires correct secret only on encrypted side; verifies asymmetric secret usage.

### FILE: `luks-convert.argv`
- **Purpose:** Convert raw source into LUKS destination.
- **Important symbols/config:** source `driver=raw`, target `driver=luks,key-secret=...`, `-n` with pre-created target.
- **Dependencies:** Raw reader + LUKS writer in image-opts mode.
- **Integration role:** Core raw-to-encrypted volume coverage.
- **Risks/study notes:** Distinguishes convert-time encryption from create-time encryption-only tests.

### FILE: `luks.argv`
- **Purpose:** Basic LUKS volume creation.
- **Important symbols/config:** `-f luks`, one `--object secret`, `-o key-secret=...`, size `5242880K`.
- **Dependencies:** qemu-img LUKS format support.
- **Integration role:** Minimal encrypted create fixture.
- **Risks/study notes:** Secret file path placeholder must be resolved in real environments.

### FILE: `qcow2-1.1.argv`
- **Purpose:** qcow2 creation with explicit compat level and null backing.
- **Important symbols/config:** `-f qcow2`, `-b /dev/null`, `-o backing_fmt=raw,compat=1.1`.
- **Dependencies:** qcow2 option parser; backing metadata support.
- **Integration role:** Checks compat and backing option emission.
- **Risks/study notes:** `/dev/null` backing is synthetic test pattern, not typical runtime backing file.

### FILE: `qcow2-clusterSize.argv`
- **Purpose:** qcow2 create with tuned metadata layout.
- **Important symbols/config:** `compat=1.1`, `cluster_size=131072`, `extended_l2=on`.
- **Dependencies:** qemu versions supporting `extended_l2`.
- **Integration role:** Validates non-default qcow2 performance/layout flags.
- **Risks/study notes:** Option availability can differ across qemu versions.

### FILE: `qcow2-compat.argv`
- **Purpose:** Same coverage pattern as `qcow2-1.1` for compat/backing emission.
- **Important symbols/config:** identical `-b /dev/null` and `compat=1.1`.
- **Dependencies:** same as above.
- **Integration role:** Likely separate XML scenario mapping to same argv.
- **Risks/study notes:** Duplicate expected argv can mask scenario-level distinctions unless paired with XML fixture context.

### FILE: `qcow2-from-logical-compat.argv`
- **Purpose:** Convert raw logical volume to qcow2 with compat setting.
- **Important symbols/config:** `convert -f raw -O qcow2 -o compat=1.1`, source `/dev/HostVG/Swap`.
- **Dependencies:** block-device read path + qcow2 writer.
- **Integration role:** Logical-to-file conversion coverage with qcow2 tuning.
- **Risks/study notes:** Device path is destructive if executed against real swap LV.

### FILE: `qcow2-lazy.argv`
- **Purpose:** qcow2 creation enabling lazy refcounts.
- **Important symbols/config:** `-o ... compat=1.1,lazy_refcounts`.
- **Dependencies:** qemu-img support for lazy refcounts flag syntax.
- **Integration role:** Tests boolean/flag-style qcow2 options in argv renderer.
- **Risks/study notes:** Flag appears without explicit `=on`; parser behavior may be version-sensitive.

### FILE: `qcow2-luks-convert-encrypt.argv`
- **Purpose:** Convert between two qcow2 images using qcow2-native LUKS encryption metadata.
- **Important symbols/config:** create with `encrypt.format=luks,encrypt.key-secret=...`; convert with source/target `driver=qcow2,...,encrypt.key-secret=...`.
- **Dependencies:** qcow2 internal encryption option support; dual secrets.
- **Integration role:** Distinguishes qcow2+LUKS (internal) from standalone `-f luks` driver tests.
- **Risks/study notes:** Encryption keys bound via image opts; IDs must align exactly.

### FILE: `qcow2-luks-convert-encrypt2fileqcow2.argv`
- **Purpose:** Decrypt (qcow2+LUKS source) into plain qcow2 file.
- **Important symbols/config:** source has `encrypt.key-secret`, target plain qcow2 driver.
- **Dependencies:** qcow2 encrypted read path.
- **Integration role:** Coverage for dropping encryption while retaining qcow2 format.
- **Risks/study notes:** Pre-create + `-n` sequencing mirrors other convert fixtures.

### FILE: `qcow2-luks-convert-encrypt2fileraw.argv`
- **Purpose:** Decrypt qcow2+LUKS source into raw destination.
- **Important symbols/config:** source encrypted qcow2 image opts; target `driver=raw`.
- **Dependencies:** encrypted qcow2 reader + raw writer.
- **Integration role:** Cross-format decrypt conversion path.
- **Risks/study notes:** Ensures encryption options stay source-side only.

### FILE: `qcow2-luks.argv`
- **Purpose:** Create qcow2 image with backing metadata and qcow2-native LUKS encryption.
- **Important symbols/config:** `-b /dev/null`, `backing_fmt=raw`, `encrypt.format=luks`, `encrypt.key-secret=...`, `compat=1.1`.
- **Dependencies:** qcow2 encryption options and secret object parsing.
- **Integration role:** Baseline for encrypted qcow2 create path.
- **Risks/study notes:** Combines backing and encryption flags; ordering/serialization is important for golden tests.

### FILE: `qcow2-nobacking-convert-prealloc-compat.argv`
- **Purpose:** Convert raw to qcow2 with metadata preallocation and compat, without backing file in output.
- **Important symbols/config:** `-o preallocation=metadata,compat=1.1`.
- **Dependencies:** qcow2 preallocation feature support.
- **Integration role:** Validates convert-time preallocation option emission.
- **Risks/study notes:** Preallocation mode semantics differ from create-time sparse behavior.

### FILE: `qcow2-nobacking-prealloc-compat.argv`
- **Purpose:** Create qcow2 with metadata preallocation and compat setting.
- **Important symbols/config:** `create -o preallocation=metadata,compat=1.1`.
- **Dependencies:** qemu-img create preallocation support.
- **Integration role:** Create-path counterpart to previous convert-path test.
- **Risks/study notes:** No backing parameters here; distinguishes nobacking XML cases.

### FILE: `qcow2-nocapacity-convert-prealloc.argv`
- **Purpose:** Convert raw to qcow2 using `preallocation=falloc`.
- **Important symbols/config:** `-o preallocation=falloc,compat=1.1`.
- **Dependencies:** filesystem support for fallocate behavior.
- **Integration role:** Tests alternate preallocation mode mapping.
- **Risks/study notes:** Host FS differences can affect runtime behavior; as fixture, focus is argv shape.

### FILE: `qcow2-nocapacity.argv`
- **Purpose:** qcow2 create without explicit size argument.
- **Important symbols/config:** `create -f qcow2 -b /dev/null -o backing_fmt=raw,compat=1.1` (no trailing capacity).
- **Dependencies:** qemu-img allowance for omitted size in this mode.
- **Integration role:** Ensures renderer can omit capacity when XML scenario dictates.
- **Risks/study notes:** Behavior may rely on backing/creation semantics rather than standalone blank image creation.

### FILE: `qcow2-nocow-compat.argv`
- **Purpose:** qcow2 create with `nocow=on` plus compat/backing metadata.
- **Important symbols/config:** `nocow=on`, `compat=1.1`, `-b /dev/null`.
- **Dependencies:** nocow support (primarily relevant on CoW host filesystems like btrfs).
- **Integration role:** Coverage for host FS optimization flags.
- **Risks/study notes:** Option effectiveness depends on host FS; argv still valid as string-level expectation.

### FILE: `qcow2-nocow.argv`
- **Purpose:** Legacy-style qcow2 create enabling encryption and nocow together.
- **Important symbols/config:** `-o backing_fmt=raw,encryption=on,nocow=on` with line continuation formatting.
- **Dependencies:** older qcow2 encryption flag style (`encryption=on`).
- **Integration role:** Backward/legacy option path coverage.
- **Risks/study notes:** Mixes legacy encryption knob with nocow; can be incompatible with modern preferred `encrypt.*` options depending on qemu version.

### FILE: `qcow2-zerocapacity.argv`
- **Purpose:** qcow2 creation with explicit zero size.
- **Important symbols/config:** size `0K`, `-o compat=1.1`.
- **Dependencies:** qemu-img handling of zero-capacity image create.
- **Integration role:** Edge-case capacity boundary in argv generation.
- **Risks/study notes:** Runtime utility of zero-sized images is limited; valuable as parser/renderer edge-case test.

### Cross-file study notes
- These files function as **golden expected argv fixtures** for libvirt storage volume XML translation tests.
- Main axis coverage: `create` vs `convert`, file vs block targets, raw/qcow2/luks formats, encryption secret plumbing, qcow2 tuning (`compat`, preallocation, nocow, lazy_refcounts, cluster/extended_l2), and capacity edge cases.
- Highest-risk areas for regressions: secret ID/path wiring, image-opts driver strings, and qemu-version-sensitive option syntax.

