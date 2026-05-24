# Research: sources/base-system/systemd/man/systemd-hibernate-resume-generator.xml

Source group: `group-008448-f3f2d4240b10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/systemd-detect-virt.xml`
- **Purpose:** CLI to detect whether execution is inside virtualization (VM/container/chroot/userns/confidential VM) and identify the innermost technology.
- **Important symbols/config:** `--container`, `--vm`, `--chroot`, `--private-users`, `--cvm`, `--list`, `--list-cvm`, `--quiet`; IDs like `kvm`, `docker`, `wsl`, `sev-snp`, `tdx`.
- **Dependencies:** systemd virtualization detection internals; references `systemd-nspawn(1)`, `chroot(2)`, `namespaces(7)`.
- **Integration role:** shared probe utility for scripts/services to branch behavior by runtime substrate.
- **Risks/study notes:** Detects only “innermost” layer by default; `--cvm` explicitly warns results are not attestation and must not gate secret release.

## `sources/base-system/systemd/man/systemd-dissect.xml`
- **Purpose:** Multi-mode tool for DDI/OS image introspection, mount/umount, loop attach/detach, copy in/out, manifest/archive, discovery, validation, UID/GID shifting.
- **Important symbols/config:** Major commands `--mount/-m`, `--umount/-u`, `--attach`, `--detach`, `--list`, `--mtree`, `--with`, `--copy-from/-x`, `--copy-to/-a`, `--make-archive`, `--discover`, `--validate`, `--shift`; options include `--fsck=no`, `--growfs=no`, `--discard=`, `--root-hash=*`, `--usr-hash=*`, `--image-policy`, `--image-filter`.
- **Dependencies:** DDI + Discoverable Partitions spec, loop devices, fsck, optional LUKS/Verity plumbing, `mount.ddi` helper behavior.
- **Integration role:** foundational image lifecycle utility for nspawn/root images/portable artifacts and mount/fstab helper path.
- **Risks/study notes:** Write operations imply fsck/growfs unless disabled; metadata coverage in `--mtree` intentionally incomplete; `--validate` is low-privilege and policy-sensitive.

## `sources/base-system/systemd/man/systemd-environment-d-generator.xml`
- **Purpose:** User environment generator that imports `environment.d` config into user manager environment.
- **Important symbols/config:** binary name `30-systemd-environment-d-generator`; conditional build flag `ENABLE_ENVIRONMENT_D`.
- **Dependencies:** `systemd.environment-generator(7)`, `environment.d(5)`, user manager instance.
- **Integration role:** early user-session env normalization without per-shell logic.
- **Risks/study notes:** Scope is user-manager environment, not global kernel/session env.

## `sources/base-system/systemd/man/systemd-escape.xml`
- **Purpose:** Escape/unescape strings for systemd unit name semantics.
- **Important symbols/config:** `--suffix=`, `--template=`, `--path/-p`, `--unescape/-u`, `--mangle/-m`, `--instance`; option exclusivity constraints are strict.
- **Dependencies:** unit-name escaping rules from `systemd.unit(5)`.
- **Integration role:** safe automation for generating or decoding unit instance names and mount unit names from paths.
- **Risks/study notes:** `--path` canonicalization rejects remaining `..`; invalid option combinations are common operator error.

## `sources/base-system/systemd/man/systemd-factory-reset-generator.xml`
- **Purpose:** Boot-time generator that pulls `factory-reset-now.target` into initial transaction when reset is requested.
- **Important symbols/config:** triggers from kernel cmdline `systemd.factory_reset=` or EFI var `FactoryResetRequest`.
- **Dependencies:** generator framework; factory reset target/unit graph.
- **Integration role:** bridge from request state to concrete boot transaction changes.
- **Risks/study notes:** Behavior depends on persisted EFI variable correctness.

## `sources/base-system/systemd/man/systemd-factory-reset.xml`
- **Purpose:** Tool + units for querying, requesting, canceling, and completing factory reset state.
- **Important symbols/config:** commands `status|request|cancel|complete`; status values (`unsupported`, `unspecified`, `off`, `on`, `complete`, `pending`); exits `0/10/11`; `--retrigger`; EFI var `FactoryResetRequest` under UUID `8cf2644b-4b0b-428f-9387-6d876050dc67`.
- **Dependencies:** EFI variable storage, `factory-reset.target` flow, Varlink socket/service path.
- **Integration role:** state machine control plane used by boot generators and reset orchestration units.
- **Risks/study notes:** “request” is low-level; preferred user path is activating `factory-reset.target`.

## `sources/base-system/systemd/man/systemd-firstboot.xml`
- **Purpose:** Initialize core OS identity/config at first boot or offline image prep.
- **Important symbols/config:** `--root=`, `--image=`, locale/keymap/timezone/hostname/machine-id/machine-tags/root password/shell/kernel cmdline setters; prompt/copy/reset/force flags; credentials like `firstboot.*`, `passwd.*`.
- **Dependencies:** writes config files (`/etc/hostname`, `/etc/locale.conf`, `/etc/vconsole.conf`, `/etc/machine-id`, passwd/shadow), service credentials, first-boot condition logic.
- **Integration role:** post-install/factory-reset bootstrap stage for immutable/offline image workflows.
- **Risks/study notes:** plaintext password options insecure; on running configured systems it is discouraged; `--reset` intentionally re-triggers first-boot experience.

## `sources/base-system/systemd/man/systemd-fsck@.service.xml`
- **Purpose:** fsck orchestration for root, `/usr`, and other mounts during boot.
- **Important symbols/config:** units `systemd-fsck@.service`, `systemd-fsck-root.service`, `systemd-fsck-usr.service`; kernel params `fsck.mode=`, `fsck.repair=`; credentials `fsck.mode`, `fsck.repair`.
- **Dependencies:** `/etc/fstab` passno + mount flags, filesystem-specific `fsck.<type>` helpers, boot targets (`reboot.target`, `emergency.target`).
- **Integration role:** translates policy + checker return codes into boot continuation/failure behavior.
- **Risks/study notes:** root checked first; parallelism limited for same rotating disk; non-root failures can escalate via `local-fs.target`.

## `sources/base-system/systemd/man/systemd-fstab-generator.xml`
- **Purpose:** Convert `/etc/fstab` into native mount/swap units at boot/reload.
- **Important symbols/config:** kernel params `fstab=`, `rd.fstab=`, `root=*`, `rootfstype=`, `rootflags=`, `mount.usr*`, `systemd.volatile=`, `systemd.swap=`, `systemd.mount-extra=`, `systemd.swap-extra=`; credential `fstab.extra`.
- **Dependencies:** generator framework, `systemd.mount/swap`, interaction with GPT auto and remount services.
- **Integration role:** legacy fstab compatibility layer into systemd dependency graph.
- **Risks/study notes:** `passno` ordering mostly discarded except root-first; symlink mountpoints are resolved for compatibility; volatile modes materially alter runtime state semantics.

## `sources/base-system/systemd/man/systemd-getty-generator.xml`
- **Purpose:** Auto-enable proper getty units for physical consoles, virtualization consoles, or container consoles.
- **Important symbols/config:** `systemd.getty_auto=` / `$SYSTEMD_GETTY_AUTO` / credential `getty.auto`; credential lists `getty.ttys.serial`, `getty.ttys.container`.
- **Dependencies:** virtualization/container detection, `serial-getty@.service`, `console-getty.service`, `container-getty@.service`.
- **Integration role:** ensures login prompts appear on appropriate TTYs across boot environments.
- **Risks/study notes:** container vs non-container branches differ; docs include `builtin/builtins` naming inconsistency worth verifying in code.

## `sources/base-system/systemd/man/systemd-gpt-auto-generator.xml`
- **Purpose:** Auto-discover/mount root and data partitions and enable swap based on GPT type GUIDs and attributes.
- **Important symbols/config:** GUID constants (`SD_GPT_ROOT_*`, `SD_GPT_HOME`, `SD_GPT_VAR`, `SD_GPT_SWAP`, `SD_GPT_ESP`, `SD_GPT_XBOOTLDR`), flags (`READ_ONLY`, `NO_AUTO`, `NO_BLOCK_IO_PROTOCOL`); kernel params `root=*`, `mount.usr=*`, `systemd.gpt_auto`, `systemd.image_policy`, `systemd.image_filter`, `systemd.swap`.
- **Dependencies:** GPT metadata, boot loader variable `LoaderDevicePartUUID`, optional LUKS/Verity, PCR measurement services, validatefs.
- **Integration role:** “zero-fstab” partition-driven boot/mount assembly, especially for Discoverable Partitions.
- **Risks/study notes:** non-GPT systems unaffected; `/var` requires machine-id-derived UUID matching; behavior differs initrd vs host phase.

## `sources/base-system/systemd/man/systemd-hibernate-resume-generator.xml`
- **Purpose:** Enables hibernate resume service when resume source is configured.
- **Important symbols/config:** `resume=`, `resume_offset=`, `resumeflags=`, `noresume`; may also use EFI `HibernateLocation`.
- **Dependencies:** generator flow + `systemd-hibernate-resume.service`.
- **Integration role:** early-boot trigger for resume attempt.
- **Risks/study notes:** `noresume` explicitly overrides configured resume device.

## `sources/base-system/systemd/man/systemd-hibernate-resume.service.xml`
- **Purpose:** Performs actual resume handoff to kernel swsusp interface.
- **Important symbols/config:** writes device major:minor to `/sys/power/resume` and optional `/sys/power/resume_offset`; handles stale `HibernateLocation` via clear service.
- **Dependencies:** in-kernel hibernation support, generator-provided config.
- **Integration role:** execution stage after generator activation.
- **Risks/study notes:** inability to resume is non-fatal by design, so normal boot continues.

## `sources/base-system/systemd/man/systemd-homed.service.xml`
- **Purpose:** Home directory/account manager for portable/encrypted/home-area-backed users.
- **Important symbols/config:** key files in `/var/lib/systemd/home/` (`local.private`, `local.public`, `*.public`); `SIGUSR1` triggers home dir rescan/watch reset.
- **Dependencies:** `homectl`, Varlink user/group lookup API, `userdbctl`, PAM integration.
- **Integration role:** central authority for homed accounts plus per-user blob directories.
- **Risks/study notes:** key migration semantics affect record validity/modifiability; single local private key limitation is operationally significant.

## `sources/base-system/systemd/man/systemd-hostnamed.service.xml`
- **Purpose:** D-Bus service to manage runtime/static/pretty hostnames and machine presentation metadata.
- **Important symbols/config:** writes `/etc/hostname` and `/etc/machine-info`; exposes hostname/icon/chassis info.
- **Dependencies:** D-Bus APIs `org.freedesktop.hostname1` and log control API; client `hostnamectl`.
- **Integration role:** standardized hostname control endpoint for tools/UI.
- **Risks/study notes:** static vs transient vs pretty hostname differences are easy to mis-handle in integrations.

## `sources/base-system/systemd/man/systemd-hwdb.xml`
- **Purpose:** Manage binary hardware database (build and query).
- **Important symbols/config:** commands `update`, `query <modalias>`; options `--usr`, `--root=`, `--strict`.
- **Dependencies:** source hwdb data and udev hwdb consumption path.
- **Integration role:** preprocessing tool for hardware match/property resolution.
- **Risks/study notes:** `--strict` is useful in CI to fail on parser issues.

## `sources/base-system/systemd/man/systemd-id128.xml`
- **Purpose:** Generate/show 128-bit IDs (new, machine-id, boot-id, invocation-id, var-partition UUID, known IDs).
- **Important symbols/config:** verbs `new`, `machine-id`, `boot-id`, `invocation-id`, `var-partition-uuid`, `show`; options `--app-specific=`, `--uuid`, `--value`, `--pretty`.
- **Dependencies:** sd-id128 APIs, machine-id/boot context, Discoverable Partitions spec for `/var` UUID derivation.
- **Integration role:** scripting/ops helper for deterministic and context-derived identifiers.
- **Risks/study notes:** app-specific IDs require stable app-id input to preserve reproducibility.

## `sources/base-system/systemd/man/systemd-imds-generator.xml`
- **Purpose:** Auto-enable IMDS stack on supported environments at boot.
- **Important symbols/config:** pulls `systemd-imdsd.socket`, `systemd-imdsd-early-network.service`, `systemd-imds-import.service`; kernel params `systemd.imds=`, `systemd.imds.import=`, and included `systemd.imds.network=`.
- **Dependencies:** hwdb-based environment detection; IMDS daemon/services.
- **Integration role:** policy gate deciding whether IMDS infrastructure joins initial boot transaction.
- **Risks/study notes:** controls auto-pull only; explicit unit starts still bypass generator decision.

## `sources/base-system/systemd/man/systemd-imds.xml`
- **Purpose:** CLI client for IMDS via local systemd IMDS daemon; also imports IMDS data into credentials.
- **Important symbols/config:** raw key queries, `--well-known=`, `--userdata`, `--import`, freshness/cache controls; imports to `/run/credstore/` (`ssh.authorized_keys.root`, `firstboot.hostname`, arbitrary `systemd.credentials` JSON entries).
- **Dependencies:** `systemd-imdsd@.service` Varlink API and credential subsystem.
- **Integration role:** shell-level metadata retrieval and boot-time credential ingestion (`systemd-imds-import.service`).
- **Risks/study notes:** user-data parsing/import can inject sensitive config; validation of JSON schema and source trust is critical.

## `sources/base-system/systemd/man/systemd-imdsd@.service.xml`
- **Purpose:** Local IMDS proxy/client daemon + early-network setup service for reaching cloud metadata endpoints.
- **Important symbols/config:** Varlink socket `/run/systemd/io.systemd.InstanceMetadata`; extensive kernel cmdline config namespace `systemd.imds.*` (vendor, URLs, headers, endpoint addresses, key mappings, network lock mode); matching `imds.*` credentials.
- **Dependencies:** network availability (`systemd-networkd`), hwdb defaults, IMDS vendor protocol specifics.
- **Integration role:** abstraction boundary between cloud-specific IMDS HTTP details and local consumers.
- **Risks/study notes:** `systemd.imds.network=locked|unlocked` materially changes local exposure to metadata endpoint.

## `sources/base-system/systemd/man/systemd-import-generator.xml`
- **Purpose:** Boot-time generator to auto-download/import images (tar/raw) via importd based on kernel cmdline/credentials.
- **Important symbols/config:** `systemd.pull=` triplet with option set (`rw/ro`, `verify=`, class `sysext|confext|machine|portable`, format `tar|raw`, `blockdev`, `bootorigin`, `runtime=`); success/failure actions; credential `import.pull`.
- **Dependencies:** `systemd-importd.service`, `systemd-loop@.service`, networking, optional initrd path (`rd.` prefix).
- **Integration role:** declarative provisioning of images during boot, including boot-from-downloaded-image workflows.
- **Risks/study notes:** disabling verification is explicitly unsafe; `blockdev` + `rootdisk` naming and initrd timing are easy to misconfigure.

## `sources/base-system/systemd/man/systemd-importd.service.xml`
- **Purpose:** D-Bus backend service for image import/export/download operations used by `importctl`.
- **Important symbols/config:** implements pull/import/export verbs for raw/tar/fs.
- **Dependencies:** D-Bus interface `org.freedesktop.import1`, image consumers (`machined`, `nspawn` workflows).
- **Integration role:** shared privileged transfer/conversion service for machine/portable image lifecycle.
- **Risks/study notes:** API-level trust and transport validation policies determine supply-chain exposure.

## `sources/base-system/systemd/man/systemd-inhibit.xml`
- **Purpose:** Run commands while holding logind inhibition locks, or list active locks.
- **Important symbols/config:** `--what=`, `--mode=block|delay|block-weak`, `--who=`, `--why=`, `--list`; default inhibits `idle:sleep:shutdown`.
- **Dependencies:** logind inhibitor lock infrastructure and policy (`logind.conf` delay limits).
- **Integration role:** coordination primitive to avoid disruptive power actions during critical operations.
- **Risks/study notes:** `delay` only for sleep/shutdown; `block-weak` intentionally bypassable by privileged/same-owner operations.

## `sources/base-system/systemd/man/systemd-integritysetup-generator.xml`
- **Purpose:** Converts `/etc/integritytab` entries into `systemd-integritysetup@.service` units.
- **Important symbols/config:** conditional `HAVE_LIBCRYPTSETUP`; generator executable path.
- **Dependencies:** integritytab config + integritysetup service template.
- **Integration role:** declarative dm-integrity activation during boot.
- **Risks/study notes:** minimal documentation here; operational behavior is mostly in service/integritytab docs.

## `sources/base-system/systemd/man/systemd-integritysetup@.service.xml`
- **Purpose:** Service/binary wrapper for attaching/detaching integrity-protected block devices.
- **Important symbols/config:** commands `attach volume device [key-file] [options]`, `detach volume`, `help`.
- **Dependencies:** generated from `integritytab`, kernel dm-integrity, `integritysetup` userspace semantics.
- **Integration role:** per-volume activation unit in block stack before dependent mounts.
- **Risks/study notes:** key/options correctness directly affects availability and data integrity path.

## `sources/base-system/systemd/man/systemd-journal-gatewayd.service.xml`
- **Purpose:** HTTP/HTTPS gateway exposing journal data streams and queries.
- **Important symbols/config:** socket-activated service on port `19531`; TLS options `--cert`, `--key`, `--trust`; source filters (`--system`, `--user`, `--merge`, `--directory`, `--file`); endpoints `/entries`, `/machine`, `/fields/*`, `/boots`, `/browse`; media types (`text/plain`, `application/json`, SSE, export format).
- **Dependencies:** journald storage/read APIs, socket activation, optional libmicrohttpd/TLS material.
- **Integration role:** remote log access and streaming interface for tooling/observability.
- **Risks/study notes:** network exposure of logs is sensitive; endpoint filtering/authn/authz and TLS deployment are critical; range/follow can produce high-volume streams.

