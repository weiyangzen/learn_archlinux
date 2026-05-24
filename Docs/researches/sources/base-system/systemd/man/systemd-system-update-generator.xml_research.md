# Research: sources/base-system/systemd/man/systemd-system-update-generator.xml

Source group: `group-008452-8fc7469550ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/systemd-stub.xml`
- **Purpose:** Documents the UEFI UKI boot stub (`linux*.efi.stub`) that loads kernel resources from PE sections and companion files, then transitions to Linux.
- **Key symbols/config:** UKI sections (`.linux`, `.cmdline`, `.initrd`, `.ucode`, `.dtb`, `.dtbauto`, `.hwids`, `.efifw`, `.pcrsig`, `.pcrpkey`, `.profile`), companion dirs (`*.efi.extra.d`, `/loader/{addons,credentials,extensions}`), EFI vars (e.g., `StubProfile`, `LoaderDevicePartUUID`), PCR mapping (4/9/11/12/13).
- **Dependencies:** UEFI firmware/Secure Boot, TPM2 measurement flow, `ukify`, `systemd-cryptsetup`, `systemd-creds`, `systemd-sysext/confext`, `systemd-boot`.
- **Integration role:** Central bridge between firmware trust chain and systemd early boot policy (credentials, sysext/confext, profile selection, measured boot metadata handoff).
- **Risks:** Addon ordering depends on filenames (rename attacks can alter behavior/order); Secure Boot cmdline override restrictions can surprise operators; multi-profile measurement semantics are subtle.
- **Study notes:** Cross-read with `ukify(1)`, `systemd-measure(1)`, Boot Loader Interface, and TPM PCR docs before changing boot-time trust assumptions.

### `sources/base-system/systemd/man/systemd-suspend.service.xml`
- **Purpose:** Defines suspend/hibernate/hybrid logic units and `systemd-sleep` behavior.
- **Key symbols/config:** Units (`systemd-suspend.service`, `...hibernate...`, `...hybrid-sleep...`, `...suspend-then-hibernate...`), hooks in `/usr/lib/systemd/system-sleep/`, `SYSTEMD_SLEEP_ACTION`, `sleep.conf` `[Sleep]`.
- **Dependencies:** `suspend.target` family, kernel `/sys/power/state`, `systemctl`, optional inhibitors.
- **Integration role:** Orchestrates pre/post sleep hook execution and actual kernel sleep-state trigger.
- **Risks:** Hook scripts run in parallel and block resume path; `user.slice` is frozen, so hook-user-session IPC can deadlock/fail.
- **Study notes:** Prefer inhibitor locks over system-sleep hooks for app logic.

### `sources/base-system/systemd/man/systemd-sysctl.service.xml`
- **Purpose:** Applies sysctl settings at boot and on demand via `systemd-sysctl`.
- **Key symbols/config:** `sysctl.d` search semantics, `--prefix=`, `--strict=`, `--inline`, credential `sysctl.extra`.
- **Dependencies:** `/proc/sys/*`, config layering (`/etc`, `/run`, `/usr/lib`), service credential framework.
- **Integration role:** Early-boot kernel tunable enforcement with optional targeted reapply workflows.
- **Risks:** Non-strict mode can hide bad keys/permission failures; precedence/filename resolution can cause unintended overrides.
- **Study notes:** Use `--prefix` for safe partial reloads during ops; audit credential-injected lines in secure environments.

### `sources/base-system/systemd/man/systemd-sysext.xml`
- **Purpose:** Describes runtime overlay-based extension systems: `sysext` (`/usr`,`/opt`) and `confext` (`/etc`).
- **Key symbols/config:** Commands (`merge`, `unmerge`, `refresh`, `list`, `status`), compatibility files (`extension-release.*`), `--mutable=*`, `--image-policy=`, masking via empty dir.
- **Dependencies:** overlayfs, extension image stores (`/var/lib/extensions`, `/var/lib/confexts`, etc.), initrd services, `systemd-stub` `.extra/sysext`.
- **Integration role:** Additive image-layer mechanism for immutable/managed systems and runtime config overlays.
- **Risks:** `refresh` briefly removes overlay; mutable modes can blur immutability guarantees; version checks may be bypassed with `--force`.
- **Study notes:** Understand mutable routing under `/var/lib/extensions.mutable/` before enabling writes in production.

### `sources/base-system/systemd/man/systemd-sysinstall.xml`
- **Purpose:** Terminal-first OS installer orchestrating repartitioning, credential propagation, kernel/bootloader install.
- **Key symbols/config:** Steps around `systemd-repart`, `bootctl link/install`, credential options (`--set-credential`, `--load-credential`), interactivity toggles (`--confirm`, `--erase`, `--variables`, `--reboot`).
- **Dependencies:** `systemd-creds`, `systemd-repart`, `bootctl`, UKI availability, optional TPM for encrypted credentials.
- **Integration role:** Installer frontend that composes existing systemd building blocks for automated deployment.
- **Risks:** Non-interactive flags can cause destructive disk actions; sensitive data should use `--load-credential`, not inline values.
- **Study notes:** Verify definitions source (`/usr/lib/repart.sysinstall.d/` vs default) and kernel selection behavior before automation.

### `sources/base-system/systemd/man/systemd-system-update-generator.xml`
- **Purpose:** Generator that redirects boot to `system-update.target` when update markers exist.
- **Key symbols/config:** Marker files `/system-update` or `/etc/system-update`.
- **Dependencies:** Generator pipeline and `systemd.offline-updates(7)` semantics.
- **Integration role:** Boot-time switch enabling atomic/offline update flow.
- **Risks:** Stale marker can repeatedly divert boot.
- **Study notes:** Pair with updater logic that reliably clears markers on completion/failure.

### `sources/base-system/systemd/man/systemd-system.conf.xml`
- **Purpose:** Master config reference for system and user service manager behavior.
- **Key symbols/config:** `[Manager]` defaults (logging, timeouts, limits, accounting, environment, watchdog, security hardening knobs like `RestrictFileSystemAccess=`), drop-in precedence.
- **Dependencies:** Broad: unit semantics (`systemd.exec`, `systemd.service`, `systemd.resource-control`), kernel cmdline overrides, cgroup model.
- **Integration role:** Global policy baseline inherited by units and manager runtime.
- **Risks:** Misconfigured global hardening/limits can break core services; some options (e.g., filesystem access restriction) require strict boot-chain/kernel prerequisites.
- **Study notes:** Treat as policy layer; test in staging with explicit rollback path, especially for security and watchdog changes.

### `sources/base-system/systemd/man/systemd-sysupdate.xml`
- **Purpose:** Atomic A/B-style updater for files, directories, partitions using `sysupdate.d`.
- **Key symbols/config:** Commands (`list`, `check-new`, `acquire`, `update`, `vacuum`, `pending`, `reboot`, `components`), options (`--component`, `--definitions`, `--instances-max`, `--verify`, `--offline`, `--image`).
- **Dependencies:** Transfer definitions, optional network metadata (`SHA256SUMS`), partition layout tooling (`systemd-repart`), system services/timers.
- **Integration role:** Core update engine for image-based OS and other versioned resources.
- **Risks:** Disabling `--verify`/`--sync` weakens integrity; component split can desynchronize resources that should update together.
- **Study notes:** Model update sets carefully; use `components` only for independently safe update domains.

### `sources/base-system/systemd/man/systemd-sysupdated.service.xml`
- **Purpose:** D-Bus service exposing update targets to unprivileged clients.
- **Key symbols/config:** `org.freedesktop.sysupdate1` API, target abstraction mapping to `systemd-sysupdate` operations.
- **Dependencies:** D-Bus, `systemd-sysupdate`, log-control API.
- **Integration role:** Privilege-separated update control plane (`updatectl` client side).
- **Risks:** Target discovery/scope controls are security-sensitive; broad exposure could permit unintended update operations.
- **Study notes:** Review bus policy and target enumeration rules when integrating UI or multi-tenant use.

### `sources/base-system/systemd/man/systemd-sysusers.xml`
- **Purpose:** Declarative creation of system users/groups from `sysusers.d`.
- **Key symbols/config:** `--root`, `--image`, `--replace`, `--dry-run`, `--inline`; credentials (`passwd.hashed-password.*`, `passwd.plaintext-password.*`, `passwd.shell.*`, `sysusers.extra`).
- **Dependencies:** Local passwd/group DB in target root/image; service credential framework.
- **Integration role:** Early/account provisioning primitive used by package install and first boot flows.
- **Risks:** Plaintext credential usage leaks secrets; settings apply mainly at account creation time (not account mutation), which can surprise automation.
- **Study notes:** Prefer hashed credentials; use `--replace` for packaging scripts with admin override compatibility.

### `sources/base-system/systemd/man/systemd-time-wait-sync.service.xml`
- **Purpose:** Blocks `time-sync.target` dependents until accurate time sync is reported.
- **Key symbols/config:** `/run/systemd/timesync/synchronized` marker; fallback kernel-clock-sync detection.
- **Dependencies:** Primarily `systemd-timesyncd` signaling (or imperfect fallback with other NTP daemons).
- **Integration role:** Boot ordering gate for time-sensitive services.
- **Risks:** With non-timesyncd stacks, fallback detection may be unreliable.
- **Study notes:** Ensure chosen NTP service sets compatible sync state if strict ordering is required.

### `sources/base-system/systemd/man/systemd-timedated.service.xml`
- **Purpose:** D-Bus mediator for time/date/timezone/RTC-localtime and NTP enablement.
- **Key symbols/config:** `timedatectl` client, `org.freedesktop.timedate1`; NTP provider discovery via `ntp-units.d/*.list` or `$SYSTEMD_TIMEDATED_NTP_SERVICES`.
- **Dependencies:** D-Bus activation, available NTP services (timesyncd/chronyd/etc.).
- **Integration role:** Uniform admin/control API decoupling callers from specific NTP implementation.
- **Risks:** Misordered/overridden `ntp-units.d` entries can enable wrong backend.
- **Study notes:** Validate override precedence (`/etc` > `/run` > `/usr/local/lib` > `/usr/lib`) during distro customization.

### `sources/base-system/systemd/man/systemd-timesyncd.service.xml`
- **Purpose:** SNTP-based clock synchronization daemon with monotonicity aid across boots.
- **Key symbols/config:** `timesyncd.conf`, NTP source layering (global + link static + DHCP), files `/var/lib/systemd/timesync/clock` and `/run/systemd/timesync/synchronized`.
- **Dependencies:** Network stack (`systemd-networkd` or other), `timedatectl` control path.
- **Integration role:** Lightweight default time sync and synchronization signaling for boot ordering.
- **Risks:** SNTP scope is limited versus full NTP suites; some precision/discipline use cases need chrony/ntpd.
- **Study notes:** Distinguish `time-set.target` (rough monotonic set) from `time-sync.target` (accurate sync reached).

### `sources/base-system/systemd/man/systemd-tmpfiles.xml`
- **Purpose:** Generic file lifecycle engine (create/remove/clean/purge) via `tmpfiles.d`.
- **Key symbols/config:** Commands (`--create`, `--remove`, `--clean`, `--purge`), targeting (`--prefix`, `--exclude-prefix`, `-E`), roots/images, `--boot`, `--graceful`, credential `tmpfiles.extra`.
- **Dependencies:** tmpfiles config hierarchy, dedicated setup/clean services and timers, user vs system config domains.
- **Integration role:** Boot-time filesystem scaffolding and periodic cleanup.
- **Risks:** `--purge` is destructive and intentionally guarded; user/system cleanup interactions can surprise (e.g., `/tmp`).
- **Study notes:** Use `--dry-run` before destructive ops; remember special exit codes (65 syntax, 73 execution issues).

### `sources/base-system/systemd/man/systemd-tpm2-clear.service.xml`
- **Purpose:** Requests firmware-mediated TPM clear on next boot via PPI.
- **Key symbols/config:** `--graceful`, kernel cmdline `systemd.tpm2_allow_clear=`.
- **Dependencies:** TPM hardware + firmware PPI + reboot flow (often factory-reset target).
- **Integration role:** Controlled TPM reset step in factory reset workflows.
- **Risks:** Clear is destructive for TPM-bound secrets; requires user confirmation at firmware stage but still high-impact.
- **Study notes:** Gate usage carefully in reset orchestration and document post-clear recovery steps.

### `sources/base-system/systemd/man/systemd-tpm2-generator.xml`
- **Purpose:** Boot generator inserting `tpm2.target` synchronization when firmware/OS TPM visibility mismatch exists.
- **Key symbols/config:** Kernel cmdline `systemd.tpm2_wait=` and `systemd.tpm2_software_fallback=`.
- **Dependencies:** Firmware TPM reporting, kernel TPM driver availability, optional `systemd-tpm2-swtpm.service`.
- **Integration role:** Ensures TPM-dependent units can order against a meaningful readiness point.
- **Risks:** Forcing wait without usable TPM can delay/break expectations; software fallback lowers security.
- **Study notes:** Validate platform driver support before relying on wait semantics.

### `sources/base-system/systemd/man/systemd-tpm2-setup.service.xml`
- **Purpose:** Initializes TPM2 SRK and optional NvPCR anchors during boot (early and later phases).
- **Key symbols/config:** Services `...setup-early` and `...setup`; output key files in `/run/systemd/` and `/var/lib/systemd/`; NvPCR defs in `/usr/lib/nvpcr/*.nvpcr`; anchor credentials.
- **Dependencies:** TPM2 availability, credential delivery path (`systemd-stub`/loader credentials), boot phase ordering.
- **Integration role:** Establishes TPM key material used by higher-level measured/encrypted workflows.
- **Risks:** Missing early secrets or wrong phase assumptions can produce incomplete initialization state.
- **Study notes:** Track which consumers use PEM vs TPM2B formats and when `/var` persistence becomes available.

### `sources/base-system/systemd/man/systemd-tpm2-swtpm.service.xml`
- **Purpose:** Provides software TPM fallback when hardware TPM is absent.
- **Key symbols/config:** Pulled in by `systemd-tpm2-generator`; optional NVRAM encryption with boot secret (`/.extra/boot-secret` or `/run/systemd/stub/boot-secret`).
- **Dependencies:** `swtpm`, EFI partition storage for TPM state, boot-secret provisioning from `systemd-stub`.
- **Integration role:** Compatibility bridge for TPM-dependent flows on TPM-less systems.
- **Risks:** Security properties are much weaker than hardware TPM; should be explicit fallback only.
- **Study notes:** Treat as functional compatibility, not equivalent trust anchor.

### `sources/base-system/systemd/man/systemd-tty-ask-password-agent.xml`
- **Purpose:** Interactive or broadcast agent for pending systemd password requests.
- **Key symbols/config:** Modes `--list`, `--query`, `--watch`, `--wall`, `--plymouth`, `--console[=]`.
- **Dependencies:** Password agent protocol, producers like `systemd-ask-password`, optional `plymouth`/`wall`.
- **Integration role:** Human input bridge for boot/runtime secret prompts (e.g., LUKS, keys).
- **Risks:** Choice of channel impacts confidentiality/usability (`--wall` is broad broadcast).
- **Study notes:** Use channel selection intentionally for headless vs local-console recovery workflows.

### `sources/base-system/systemd/man/systemd-udev-settle.service.xml`
- **Purpose:** Wraps `udevadm settle` to wait for an empty udev event queue.
- **Key symbols/config:** Unit is a synchronization barrier only.
- **Dependencies:** `udev` event processing.
- **Integration role:** Legacy compatibility point for services expecting “hardware settled” state.
- **Risks:** Explicitly discouraged; can significantly slow boot and still cannot guarantee full hardware readiness.
- **Study notes:** Prefer event-driven device handling with service-specific timeouts instead of global settle waits.

