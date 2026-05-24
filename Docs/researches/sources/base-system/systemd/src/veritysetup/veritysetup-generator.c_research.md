# Research: sources/base-system/systemd/src/veritysetup/veritysetup-generator.c

Source group: `group-008889-5568ace2b8dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/veritysetup/meson.build`

**Purpose**
- Build wiring for veritysetup components in systemd.
- Only enables this subtree when `HAVE_LIBCRYPTSETUP == 1`.

**Important symbols/configuration**
- `conf.get('HAVE_LIBCRYPTSETUP')`: hard gate; otherwise `subdir_done()`.
- Adds two executables:
  - `systemd-veritysetup` from `veritysetup.c` with `libcryptsetup_cflags`.
  - `systemd-veritysetup-generator` from `veritysetup-generator.c` (generator binary template).

**Dependencies**
- Build-time dependency on libcryptsetup capability flag.
- Uses project-level templates `libexec_template` and `generator_template`.

**Integration role**
- Connects runtime attach/detach tool and boot-time unit generator into the overall systemd build.
- Ensures verity features are absent when cryptsetup support is unavailable.

**Risks**
- Feature silently omitted if libcryptsetup detection is wrong/misconfigured.
- Generator binary still depends on shared systemd internals; template misuse would break install/layout.

**Study notes**
- Cross-check where `HAVE_LIBCRYPTSETUP` is set in top-level Meson.
- Compare install paths/targets produced by `libexec_template` vs `generator_template`.

---

## `sources/base-system/systemd/src/veritysetup/veritysetup-generator.c`

**Purpose**
- Systemd generator that creates `systemd-veritysetup@.service` instances at boot from:
  - kernel cmdline (`roothash`, `usrhash`, `systemd.verity_*`)
  - `/etc/veritytab` (or `$SYSTEMD_VERITYTAB` override).

**Important symbols/configuration**
- Global toggles/state:
  - `arg_enabled` from `systemd.verity=`
  - `arg_read_veritytab` from `veritytab=`
  - device/hash/options state for `root` and `usr`.
- Core functions:
  - `parse_proc_cmdline_item()` parses cmdline keys.
  - `determine_device()` infers `/dev/disk/by-partuuid/...` data/hash devices from hash bytes (first and last 128 bits).
  - `create_special_device()` emits units for cmdline-defined root/usr.
  - `create_veritytab_device()` emits units for each `/etc/veritytab` row.
  - `attach_in_initrd()` implies initrd attach for `root`/`usr` or explicit `x-initrd.attach`.
- Unit wiring includes `Before/After/BindsTo`, `RequiresMountsFor`, optional `modprobe@loop.service`, and target symlinks (`veritysetup.target` or `remote-veritysetup.target`).

**Dependencies**
- Systemd internal helpers: generator API, fstab parsing, unit name/path escaping, cmdline parsing, logging.
- No direct cryptsetup calls here; it only generates units that will run `systemd-veritysetup`.

**Integration role**
- Bridge between discovered/verifiable boot metadata and service activation graph.
- Handles both local and network/loop-backed verity sources, and boot ordering semantics.

**Risks**
- Partial cmdline triplets (hash/data/hashdev) are treated as hard errors.
- Auto device inference depends on hash length/content; short hash disables inference.
- Parsing `/etc/veritytab` with `sscanf("%ms ...")` is simple but unforgiving for malformed lines.
- Unknown cmdline keys/options are ignored, which can hide operator typos.

**Study notes**
- Trace `generator_write_veritysetup_*` helpers to see exact unit/service content.
- Validate how initrd vs host transitions consume generated units in systemd boot sequence.
- Check how `PROC_CMDLINE_STRIP_RD_PREFIX` affects `rd.` prefixed kernel args.

---

## `sources/base-system/systemd/src/veritysetup/veritysetup.c`

**Purpose**
- CLI backend for `systemd-veritysetup@.service`: attaches/detaches dm-verity mappings via libcryptsetup.

**Important symbols/configuration**
- Verbs:
  - `attach VOLUME DATADEVICE HASHDEVICE ROOTHASH [OPTIONS]`
  - `detach VOLUME`
- Option parser (`parse_options`) supports verity behavior and format knobs:
  - corruption handling flags (`ignore-corruption`, `panic-on-corruption`, etc.)
  - `superblock=`, `format=`, block sizes, `data-blocks`, `hash-offset`
  - `salt`, `uuid`, `hash`, FEC options (`fec-device`, `fec-offset`, `fec-roots`)
  - `root-hash-signature=` (`base64:...`, absolute file path, or `auto`)
  - `tpm2-measure-nvpcr=...`
- Attach flow:
  - Optional automatic root hash/signature from udev properties:
    - `ID_DISSECT_PART_ROOTHASH`
    - `ID_DISSECT_PART_ROOTHASH_SIG`
  - `sym_crypt_load` (with superblock) or `sym_crypt_format` (headerless mode)
  - activation via signed key first (if signature present), fallback to plain volume key
  - PCR extension via `pcrextend_verity_now(...)`.

**Dependencies**
- Dynamic cryptsetup loading (`dlopen_cryptsetup`) and `sym_crypt_*` wrappers.
- udev API (`sd_device`), TPM2 helpers, PCR extension utility.
- Systemd parsing/logging/string/path utilities.

**Integration role**
- Execution endpoint called by generated/verbatim units to realize verity mappings in device-mapper.
- Implements policy from generator/veritytab options at actual activation time.

**Risks**
- Global static args persist per process invocation; safe for one-shot service model but not reusable daemon logic.
- Some parse branches warn-and-ignore unknown/invalid options, potentially masking config mistakes.
- Signature activation fallback may reduce assurance if operators assume signature enforcement.
- Strict alignment/range checks can reject misconfigured values early (good safety, but boot-impacting).

**Study notes**
- Verify exact semantics of crypt flags in current libcryptsetup version (`CRYPT_ACTIVATE_*` behaviors).
- Check service unit template to see how argv maps into `attach` parameters.
- Review PCR extension path for measured-boot expectations and failure handling.

