# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.input

Source group: `group-009045-be6f32b497cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-fstab-generator/.gitattributes`
- **Purpose:** Marks files in this test directory as generated artifacts.
- **Important symbols/config:** `* generated` Git attribute.
- **Dependencies:** Git attributes handling in repository tooling.
- **Integration role:** Helps review/diff workflows treat fixture outputs as generated (likely reducing manual-edit expectations).
- **Risks:** Over-broad pattern (`*`) applies to every file in this folder; can hide meaningful manual edits if misused.
- **Study notes:** Confirm how CI/lint/review tools interpret `generated` in this repo.

### `sources/base-system/systemd/test/test-fstab-generator/test-01-dev-nfs.input`
- **Purpose:** Kernel cmdline fixture for `/dev/nfs` with explicit `nfsroot=...`.
- **Important symbols/config:** `root=/dev/nfs`, `nfsroot=192.168.0.1:/nfsroot/root1:rw`.
- **Dependencies:** `systemd-fstab-generator` cmdline parsing + NFS root handling.
- **Integration role:** Validates legacy NFS-root boot syntax translation into mounts.
- **Risks:** Parsing split between `root` and `nfsroot` fields can regress independently.
- **Study notes:** Compare against tests using inline `root=nfs:` forms.

### `sources/base-system/systemd/test/test-fstab-generator/test-02-dhcp.input`
- **Purpose:** Fixture for network root via DHCP autodiscovery.
- **Important symbols/config:** `root=dhcp`.
- **Dependencies:** Generator support for DHCP root semantics.
- **Integration role:** Ensures special token handling (not device path/URL).
- **Risks:** Ambiguity with IPv4/IPv6 DHCP modes across initrd/network stack.
- **Study notes:** Check expected output for protocol assumptions.

### `sources/base-system/systemd/test/test-fstab-generator/test-03-dhcp6.input`
- **Purpose:** Fixture for DHCPv6-specific root selection.
- **Important symbols/config:** `root=dhcp6`.
- **Dependencies:** Parser branch for DHCPv6 token.
- **Integration role:** Guards IPv6 DHCP root behavior distinct from generic DHCP.
- **Risks:** Token normalization bugs (`dhcp` vs `dhcp6`) could collapse behavior.
- **Study notes:** Verify whether output adds network-online ordering differences.

### `sources/base-system/systemd/test/test-fstab-generator/test-04-nfs.input`
- **Purpose:** NFS root fixture using explicit `nfs:` URI-like prefix.
- **Important symbols/config:** `root=nfs:/nfsroot/root1:rw`.
- **Dependencies:** NFS root parser.
- **Integration role:** Covers direct NFS syntax without separate `nfsroot=`.
- **Risks:** Colon-separated option parsing is brittle.
- **Study notes:** Contrast with `nfs4`, IPv4, IPv6, and implicit NFS fixtures.

### `sources/base-system/systemd/test/test-fstab-generator/test-05-nfs4.input`
- **Purpose:** NFSv4 root fixture.
- **Important symbols/config:** `root=nfs4:/nfsroot/root1:rw`.
- **Dependencies:** Version-specific root protocol handling.
- **Integration role:** Ensures `nfs4` token maps correctly, not treated as generic string.
- **Risks:** Incorrect fallback to NFSv3 behavior.
- **Study notes:** Check expected mount type/options for protocol version specificity.

### `sources/base-system/systemd/test/test-fstab-generator/test-06-ipv4.input`
- **Purpose:** Root over NFS-like host/path form with raw IPv4.
- **Important symbols/config:** `root=192.168.0.1:/nfsroot/root1:rw`.
- **Dependencies:** Heuristic recognizing host:path as network root.
- **Integration role:** Validates implicit protocol deduction from IPv4 host syntax.
- **Risks:** Could be misread as local path with colon parsing issues.
- **Study notes:** Useful for compatibility with legacy kernel cmdline formats.

### `sources/base-system/systemd/test/test-fstab-generator/test-07-ipv6.input`
- **Purpose:** IPv6 host syntax fixture for network root.
- **Important symbols/config:** `root=[2001:db8::1]:/nfsroot/root1:rw`.
- **Dependencies:** Bracketed IPv6 parser support.
- **Integration role:** Ensures IPv6 colons do not break root-field tokenization.
- **Risks:** Bracket handling regressions can corrupt host/path split.
- **Study notes:** Compare error handling for malformed bracketed addresses.

### `sources/base-system/systemd/test/test-fstab-generator/test-08-implicit-nfs.input`
- **Purpose:** Minimal root spec that likely implies NFS by path form.
- **Important symbols/config:** `root=/nfsroot/root1:rw`.
- **Dependencies:** Heuristic fallback for implicit NFS root.
- **Integration role:** Covers compatibility behavior when protocol/host omitted.
- **Risks:** High ambiguity with local absolute path semantics.
- **Study notes:** Confirm expected output to understand inference rules.

### `sources/base-system/systemd/test/test-fstab-generator/test-09-cifs.input`
- **Purpose:** CIFS root fixture with embedded credentials.
- **Important symbols/config:** `root=cifs://username:password@192.168.0.1:/cifsroot`.
- **Dependencies:** CIFS URL parsing and credential extraction.
- **Integration role:** Tests non-NFS network filesystem handling.
- **Risks:** Credentials in cmdline are security-sensitive; parser must preserve escaping safely.
- **Study notes:** Verify expected output sanitization and mount-option mapping.

### `sources/base-system/systemd/test/test-fstab-generator/test-10-iscsi.input`
- **Purpose:** iSCSI root fixture.
- **Important symbols/config:** `root=iscsi:username:password@servername::::tgt`.
- **Dependencies:** iSCSI-specific grammar parsing.
- **Integration role:** Broadens root protocol coverage beyond file-sharing FS.
- **Risks:** Dense colon-delimited fields are fragile and easy to mis-parse.
- **Study notes:** Check how empty fields (`::::`) are interpreted.

### `sources/base-system/systemd/test/test-fstab-generator/test-11-live.input`
- **Purpose:** Live image boot root fixture.
- **Important symbols/config:** `root=live:http://example.com/liveboot.img`.
- **Dependencies:** `live:` scheme handling and possibly network fetch boot flow assumptions.
- **Integration role:** Validates non-traditional root source parsing.
- **Risks:** URL parsing and transport assumptions can differ by initrd environment.
- **Study notes:** Confirm whether generator emits mount or handoff metadata only.

### `sources/base-system/systemd/test/test-fstab-generator/test-12-dev-sdx.input`
- **Purpose:** Local block device root fixture.
- **Important symbols/config:** `root=/dev/sdx1`.
- **Dependencies:** Standard device-path root parsing.
- **Integration role:** Baseline local-root case.
- **Risks:** Device naming instability (`sdx`) is synthetic; real systems may rely on stable IDs.
- **Study notes:** Compare against LABEL/UUID/PARTUUID cases.

### `sources/base-system/systemd/test/test-fstab-generator/test-13-label.input`
- **Purpose:** Root-by-filesystem-label fixture.
- **Important symbols/config:** `root=LABEL=Root`.
- **Dependencies:** Label resolution handling in generator output.
- **Integration role:** Tests persistent identifier path generation.
- **Risks:** Label collisions/escaping edge cases.
- **Study notes:** Verify final unit references (`/dev/disk/by-label/...`) in expectations.

### `sources/base-system/systemd/test/test-fstab-generator/test-14-uuid.input`
- **Purpose:** Root-by-UUID fixture.
- **Important symbols/config:** `root=UUID=3f5ad593-4546-4a94-a374-bcfb68aa11f7`.
- **Dependencies:** UUID token parsing.
- **Integration role:** Validates canonical persistent root ID handling.
- **Risks:** Case/format normalization bugs.
- **Study notes:** Check whether generator preserves UUID string exactly.

### `sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.input`
- **Purpose:** Root-by-PARTUUID fixture.
- **Important symbols/config:** `root=PARTUUID=3f5ad593-4546-4a94-a374-bcfb68aa11f7`.
- **Dependencies:** Partition UUID handling.
- **Integration role:** Distinguishes partition identity from filesystem UUID path.
- **Risks:** PARTUUID/UUID code-path mix-ups.
- **Study notes:** Confirm generated device link uses by-partuuid.

### `sources/base-system/systemd/test/test-fstab-generator/test-16-tmpfs.input`
- **Purpose:** In-memory root filesystem fixture.
- **Important symbols/config:** `root=tmpfs`.
- **Dependencies:** Special-case pseudo-filesystem handling.
- **Integration role:** Covers non-device, non-network ephemeral root.
- **Risks:** Could accidentally require unavailable backing device logic.
- **Study notes:** Validate mount flags and lifecycle assumptions in expected units.

### `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.input`
- **Purpose:** Initrd fstab fixture for `/sysroot` and `/sysroot/usr`.
- **Important symbols/config:** Two fstab lines with pass fields `1` and `0`.
- **Dependencies:** Fstab parser + initrd-specific mount target handling.
- **Integration role:** Verifies split root/usr mounts in initrd.
- **Risks:** Ordering/dependency between `/sysroot` and `/sysroot/usr` can regress.
- **Study notes:** Check generated unit dependencies and fsck behavior from pass numbers.

### `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.input`
- **Purpose:** Comprehensive fstab option matrix for `x-systemd.*`, `noauto`, `nofail`, automount, makefs, growfs, pcrfs.
- **Important symbols/config:**  
  - `x-systemd.mount-timeout`, `after`, `before`, `requires`, `requires-mounts-for`  
  - `wanted-by`, `required-by`  
  - `automount`, `idle-timeout`  
  - `rw-only`, `makefs`, `growfs`, `pcrfs`  
  - baseline `noauto`, `nofail`
- **Dependencies:** fstab-generator option parser and unit dependency generator.
- **Integration role:** Core regression suite for mount-unit metadata synthesis.
- **Risks:** Complex option interactions (e.g., `wanted-by` + `automount`, `nofail` behavior) can break subtly.
- **Study notes:** This is a high-value reference for mapping each `x-systemd.*` option to unit directives.

### `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.input`
- **Purpose:** Cmdline-driven extra mounts (`rd.systemd.mount-extra` and `systemd.mount-extra`) coverage.
- **Important symbols/config:** Variants with full spec, missing fields, initrd-scoped vs normal, encoded characters (`\ufffe`, `\x20`), network path.
- **Dependencies:** Kernel cmdline parser + escaping/decoding + initrd filtering logic.
- **Integration role:** Ensures runtime mount injection from cmdline behaves consistently.
- **Risks:** Partial specs and escaping are strong failure points; initrd boundary (`rd.` prefix) must be correct.
- **Study notes:** Verify how malformed/incomplete entries are ignored or defaulted.

### `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.input`
- **Purpose:** Cmdline-injected swap entries via mount-extra and swap-extra in initrd/non-initrd scopes.
- **Important symbols/config:**  
  - `rd.systemd.mount-extra=...:none:swap...`  
  - `rd.systemd.swap-extra=...`  
  - `systemd.swap-extra=...`  
  - options: `x-systemd.makefs`, `nofail`, `x-initrd.mount`
- **Dependencies:** Swap parser, mount-vs-swap disambiguation, initrd scoping.
- **Integration role:** Validates swap unit generation from cmdline, including option propagation.
- **Risks:** Treating swap as mount or misapplying initrd-only semantics.
- **Study notes:** Compare behavior of `mount-extra` swap form vs dedicated `swap-extra`.

### `sources/base-system/systemd/test/test-fstab-generator/test-21-swap-netdev.fstab.input`
- **Purpose:** Fstab swap entry with `_netdev`.
- **Important symbols/config:** `/dev/sdx1 none swap _netdev 0 0`.
- **Dependencies:** swap unit generation plus network dependency inference.
- **Integration role:** Ensures network-device semantics are honored for swap.
- **Risks:** Missing network ordering can cause early-boot failures.
- **Study notes:** Confirm generated `.swap` unit includes appropriate network dependencies.

