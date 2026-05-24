# Research: sources/base-system/systemd/docs/WRITING_NETWORK_CONFIGURATION_MANAGERS.md

Source group: `group-008418-8c0531ae7675`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/docs/UIDS-GIDS.md`
- **Purpose:** Canonical policy doc for UID/GID semantics on Linux + systemd, including reserved IDs, distro split points, dynamic allocation pools, and container allocation guidance.
- **Important symbols/config:** Core ranges (`0`, `65534`, `65535`, `4294967295`), distro boundary (`999/1000` default), systemd pools (`60001…60513`, `60578…60705`, `61184…65519`, `524288…1879048191`, `0x7FFE0000` block), `pkg-config` variables, `-Dcompat-mutable-uid-boundaries=true`, `nss-user-lookup.target`.
- **Dependencies:** Linux kernel UID behavior, glibc/NSS (`getpwuid`, `lckpwdf`), `nss-systemd`, `systemd-homed`, `systemd-nspawn`, `systemd-machined`, `login.defs`.
- **Integration role:** Shared contract for distro maintainers, container managers, PAM/NSS providers, and services using dynamic users.
- **Risks:** UID collisions if NSS visibility is incomplete; breakage if ranges/boundaries are changed downstream; signed-32-bit pitfalls above `2^31`; early-boot failures if system users are network-only.
- **Study notes:** Treat this as normative for allocator design and collision-avoidance strategy; cross-read with `DynamicUser=` and userdb docs.

## `sources/base-system/systemd/docs/USERDB_AND_DESKTOPS.md`
- **Purpose:** Desktop-environment guidance for adopting `systemd-homed` and JSON user/group records without breaking legacy behavior.
- **Important symbols/config:** `pam_systemd_home` `suspend=` parameter; lock-screen-in-system-context recommendation; `homectl`; `userdb` vs `systemd-homed` vs `accounts-daemon` positioning.
- **Dependencies:** PAM, display manager behavior (GDM example), D-Bus/polkit, `systemd-homed`, optional `accounts-daemon`.
- **Integration role:** Defines practical UX/API expectations for DE maintainers (suspend/resume auth flow, account UI capabilities).
- **Risks:** Resume deadlocks/hangs if lock screen runs in user context while home is suspended; incomplete account UX if only one backend is consumed.
- **Study notes:** Key architectural point: write operations are homed-specific; generic `userdb` is read-only.

## `sources/base-system/systemd/docs/USER_GROUP_API.md`
- **Purpose:** Varlink IPC spec for querying/enumerating JSON user/group records and memberships.
- **Important symbols/config:** Interface `io.systemd.UserDatabase`; methods `GetUserRecord`, `GetGroupRecord`, `GetMemberships`; errors (`NoRecordFound`, `BadService`, etc.); service-name routing via mandatory `service` field.
- **Dependencies:** Varlink over `/run/systemd/userdb/*.socket`, `systemd-userdbd`, providers (`io.systemd.NameServiceSwitch`, `io.systemd.Home`, `io.systemd.DynamicUser`, etc.), NSS bridge (`nss-systemd`).
- **Integration role:** Core lookup bus between record providers and consumers; parallel first-hit semantics for user/group, merged semantics for memberships.
- **Risks:** Conflict handling is weak by design (providers must avoid collisions); missing enumeration support is allowed and must be handled by clients.
- **Study notes:** Membership truth source is `GetMemberships` (not `memberOf`/`members` fields alone).

## `sources/base-system/systemd/docs/USER_NAMES.md`
- **Purpose:** Defines systemd’s strict vs relaxed username/groupname validation strategy for interoperability.
- **Important symbols/config:** Strict regex `^[a-zA-Z_][a-zA-Z0-9_-]{0,30}$`; portability core regex `^[a-z][a-z0-9-]{0,30}$`; length cap rationale via `sysconf(_SC_LOGIN_NAME_MAX)`, `UT_NAMESIZE-1`, `NAME_MAX`.
- **Dependencies:** POSIX/shadow distro conventions, UTF-8/JSON constraints, `/etc/passwd` separators.
- **Integration role:** Validation contract across `systemd-sysusers`, `systemd-homed`, `User=` handling, and consumer-side relaxed parsing.
- **Risks:** Accepting relaxed names can still create CLI/path ambiguity (`.`/embedded punctuation scenarios); differing distro rules can still reject systemd-accepted names.
- **Study notes:** “Conservative send / liberal accept” is explicit design principle here.

## `sources/base-system/systemd/docs/USER_RECORD.md`
- **Purpose:** Full schema/specification for extensible JSON user records (and mapping to classic NSS/shadow concepts).
- **Important symbols/config:** Seven sections (`regular`, `privileged`, `perMachine`, `binding`, `status`, `signature`, `secret`); signing scope excludes host/runtime/secret sections; large field catalog (identity, auth, resource limits, storage, session prefs).
- **Dependencies:** `systemd-homed`, `pam_systemd`, `systemd-logind`, `nss-systemd`, `systemd-userdbd`, cryptography (Ed25519), LUKS/fscrypt/btrfs/ext4/xfs behaviors.
- **Integration role:** Central data model bridging account identity, authentication, home storage, and runtime policy.
- **Risks:** Mishandling privileged/secret sections leaks credentials; wrong precedence rules (`regular` vs `perMachine` vs `binding`) causes misapplied policy; signature normalization mistakes break trust model.
- **Study notes:** Treat precedence and section persistence as critical implementation invariants.

## `sources/base-system/systemd/docs/USER_RECORD_BLOB_DIRS.md`
- **Purpose:** Spec for binary/unstructured per-user assets attached to user records.
- **Important symbols/config:** `blobDirectory`, `blobManifest`; filename charset constraints (URI unreserved), size guidance (64M), world-readable requirement, known filenames (`avatar`, `login-background`).
- **Dependencies:** Owner service semantics (often `systemd-homed`/userdb providers), optional signature enforcement.
- **Integration role:** Standard extension channel for assets not suitable for inline JSON fields.
- **Risks:** Symlink/path traversal and permission bugs in update flows can expose sensitive data; non-enforced conventions may drift across providers.
- **Study notes:** Only owning service should write; everyone else should treat as read-only.

## `sources/base-system/systemd/docs/VARLINK.md`
- **Purpose:** Internal style guide for designing systemd Varlink APIs.
- **Important symbols/config:** camelCase naming; context/runtime output split; nullable context fields; enum exposure via strings + underscore normalization; helper macros (`SD_VARLINK_DEFINE_ENUM_TYPE`, `JSON_BUILD_STRING_UNDERSCORIFY`, `JSON_DISPATCH_ENUM_DEFINE`).
- **Dependencies:** systemd Varlink IDL/tooling and JSON dispatch helpers.
- **Integration role:** Ensures API consistency and future-safe schema evolution.
- **Risks:** Inconsistent enum formatting (dash vs underscore) can create compatibility issues; poor field docs degrade API usability.
- **Study notes:** Important for contributors defining new interfaces, not runtime behavior itself.

## `sources/base-system/systemd/docs/VM_INTERFACE.md`
- **Purpose:** VM-manager-facing integration checklist for systems running systemd inside VMs.
- **Important symbols/config:** SMBIOS Type 11 credentials, `vmm.notify_socket` for `sd_notify()` via `AF_VSOCK`, auto SSH via `systemd-ssh-generator`, machine-id from SMBIOS UUID, kernel cmdline extension strings.
- **Dependencies:** Hypervisor SMBIOS support, vsock transport, systemd boot/stub components.
- **Integration role:** Defines guest/host contract points for provisioning and observability.
- **Risks:** Missing SMBIOS/vsock support reduces integration quality; credential handling errors can impact guest config security.
- **Study notes:** This is a concise entry; detailed mechanics live in linked manpages.

## `sources/base-system/systemd/docs/WRITING_DESKTOP_ENVIRONMENTS.md`
- **Purpose:** Porting guide from ConsoleKit-era assumptions to `systemd-logind` for desktop session managers.
- **Important symbols/config:** `Lock`/`Unlock` handling, `SetIdleHint()`, power action methods, inhibitor locks, `ListInhibitors()`, sd-login helpers.
- **Dependencies:** D-Bus logind API (`org.freedesktop.login1`), `sd-login(7)`.
- **Integration role:** Behavioral contract for DE power/lock/idle/session UX.
- **Risks:** Ignoring idle/inhibitor semantics causes suspend/power UX regressions and data-loss risk.
- **Study notes:** Focus is operational behavior, not schema/API generation.

## `sources/base-system/systemd/docs/WRITING_DISPLAY_MANAGERS.md`
- **Purpose:** Display-manager porting and multiseat enablement guide with logind.
- **Important symbols/config:** PAM session registration with `pam_systemd`, `XDG_SESSION_CLASS=greeter`, seat discovery (`SeatAdded/SeatRemoved`, `ListSeats()`), `CanGraphical`, `XDG_SEAT`, `XDG_VTNR`, X `-seat`, wrapper `systemd-multi-seat-x`.
- **Dependencies:** logind bus + `sd-login`, PAM stack, X server behavior.
- **Integration role:** Defines DM responsibilities for correct session/seat lifecycle tracking.
- **Risks:** Missing seat/property monitoring breaks hot graphical-seat handling; incorrect PAM/session class setup affects accounting/policy.
- **Study notes:** Emphasizes that migration is mostly removal of ConsoleKit code plus minimal environment/session wiring.

## `sources/base-system/systemd/docs/WRITING_NETWORK_CONFIGURATION_MANAGERS.md`
- **Purpose:** Guide for pushing DNS/interface policy into `systemd-resolved` instead of only editing `/etc/resolv.conf`.
- **Important symbols/config:** `SetLinkDNS`, `SetLinkDomains`, `SetLinkDNSSEC`, `SetLinkDNSSECNegativeTrustAnchors`, `SetLinkLLMNR`, `SetLinkMulticastDNS`, `RevertLink`, `GetLink`, `DNSSECSupported`.
- **Dependencies:** `org.freedesktop.resolve1` bus API, ifindex mapping (`if_nametoindex()`), optional captive portal detection logic.
- **Integration role:** Enables per-link DNS, routing/search domains, and DNSSEC/LLMNR/MDNS policy.
- **Risks:** Dual ownership of `/etc/resolv.conf` can cause churn unless symlink strategy is respected; wrong per-link ownership assumptions across daemons can conflict.
- **Study notes:** Recommended compatibility flow: push to resolved first, then fallback file edits only when needed.

## `sources/base-system/systemd/docs/WRITING_RESOLVER_CLIENTS.md`
- **Purpose:** Developer guide for using resolved’s D-Bus resolver APIs, with C `sd-bus` examples.
- **Important symbols/config:** `ResolveHostname`, `ResolveAddress`, `ResolveService`, `ResolveRecord`; `SD_RESOLVED_AUTHENTICATED` flag; response parsing patterns.
- **Dependencies:** `systemd-resolved`, `libsystemd` (`sd-bus`), DNS/LLMNR/mDNS behavior.
- **Integration role:** Client-side integration path when richer async metadata is needed beyond libc resolver calls.
- **Risks:** Reduced portability vs pure glibc; clients must handle bus availability/fallbacks.
- **Study notes:** Examples intentionally parse binary RR payloads and demonstrate DNSSEC-auth signal usage.

## `sources/base-system/systemd/docs/WRITING_VM_AND_CONTAINER_MANAGERS.md`
- **Purpose:** High-level integration map for VM/container managers with systemd on host and guest sides.
- **Important symbols/config:** Machine registration with `machined` (`org.freedesktop.machine1`), host process attribution/scopes, `-M` tooling behavior, references to container and VM interface docs.
- **Dependencies:** `systemd-machined`, host cgroup/unit model, separate guest integration specs.
- **Integration role:** Umbrella doc connecting manager responsibilities to systemd observability/control plane.
- **Risks:** Unregistered machines lose attribution and unified management ergonomics.
- **Study notes:** Distinguishes full-OS containers from app sandboxes (out of scope).

## `sources/base-system/systemd/docs/_config.yml`
- **Purpose:** Jekyll site configuration for systemd docs site.
- **Important symbols/config:** `title`, `baseurl`, `url`, `permalink`, `markdown: kramdown`.
- **Dependencies:** Jekyll build pipeline.
- **Integration role:** Global doc site routing and markdown processor settings.
- **Risks:** Misconfigured `url/baseurl/permalink` can break generated links.
- **Study notes:** Minimal, conventional static-site config.

## `sources/base-system/systemd/docs/favicon.png`
- **Purpose:** Raster favicon asset.
- **Important symbols/config:** PNG, 16x16 RGBA (from header), generated via Inkscape marker in metadata.
- **Dependencies:** Browser favicon loading.
- **Integration role:** Legacy/bitmap favicon fallback.
- **Risks:** Binary asset not review-friendly in diffs; accidental corruption likely undetected until render.
- **Study notes:** Prefer editing the SVG source and regenerating.

## `sources/base-system/systemd/docs/favicon.svg`
- **Purpose:** Vector favicon source.
- **Important symbols/config:** 16x16 SVG with systemd brand-like dark rounded square, green play/circle motif, white stroke accents.
- **Dependencies:** Browser SVG rendering, potential rasterization pipeline to PNG.
- **Integration role:** Canonical icon source for scalable rendering.
- **Risks:** Tiny-canvas edits are precision-sensitive; mismatch with PNG if not regenerated.
- **Study notes:** SPDX tag is embedded as comment.

## `sources/base-system/systemd/docs/index.md`
- **Purpose:** Docs landing page content + category-index generation.
- **Important symbols/config:** Jekyll Liquid grouping (`site.pages` + `site.data.extra_pages`, grouped by `category`), generated category link lists, “See also” links, large styled boot-log `<pre>`.
- **Dependencies:** Jekyll templating/data files/layouts and site CSS classes.
- **Integration role:** Main navigation hub for documentation taxonomy.
- **Risks:** Category metadata quality in pages directly affects homepage discoverability.
- **Study notes:** Contains historical Fedora boot output purely as presentation content.

## `sources/base-system/systemd/docs/rootfs-discovery-flow.svg`
- **Purpose:** Diagram asset illustrating a staged rootfs discovery/boot flow.
- **Important symbols/config:** Visible labeled stages: `1. systemd-boot`, `2. UKI`, `3. rootfs`, plus multiple “sidecar” lanes and additive markers.
- **Dependencies:** SVG-capable rendering in docs site.
- **Integration role:** Visual explanation aid for boot/discovery concepts.
- **Risks:** Large, generator-heavy SVG is hard to hand-edit/merge-review; text/geometry drift likely with manual edits.
- **Study notes:** Looks tool-generated (Excalidraw-like structure and embedded font data).

## `sources/base-system/systemd/docs/style.css`
- **Purpose:** Main stylesheet for docs site typography, layout, theming, and syntax highlighting.
- **Important symbols/config:** Heebo font-face setup; CSS variables for branding; light/dark mode via `prefers-color-scheme`; container/table rules; code highlighting palettes (light + dark); utility classes (`brand-*`, `color-*`, `.page-link::after`).
- **Dependencies:** Local font files, HTML class structure from layouts, Rouge highlighter markup.
- **Integration role:** Defines visual system and readability across all docs pages.
- **Risks:** Large monolithic CSS raises regression surface; highlight/theme overrides can become inconsistent across modes.
- **Study notes:** Clear separation of token variables vs component rules makes targeted theme changes feasible.

