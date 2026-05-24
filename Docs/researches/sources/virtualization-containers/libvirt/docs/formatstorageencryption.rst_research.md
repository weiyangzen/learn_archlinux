# Research: sources/virtualization-containers/libvirt/docs/formatstorageencryption.rst

Source group: `group-029537-6ee6b2842c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/docs/formatstorage.rst`
- **Purpose:** Canonical spec for storage pool/volume XML schemas, including per-backend behavior and versioned features.
- **Important symbols/config:** `<pool type=...>`, `<source>`, `<target>`, `<features>`, `<refresh>`, namespace extensions (`fs:mount_opts`, `rbd:config_opts`), `<volume>`, `<backingStore>`, encryption hooks.
- **Dependencies:** Libvirt storage drivers, `virsh` (`pool-refresh`), secret objects (`formatsecret`), storage encryption schema, backend tools (qemu-img, Ceph, iSCSI, LVM, etc.).
- **Integration role:** Core contract between management clients and libvirt storage subsystem; consumed by APIs and virsh for create/define/inspect lifecycle.
- **Risks:** Backend-specific semantics can diverge; many fields are output-only/ignored-on-input; namespace extensions explicitly non-production; complex adapter/WWN settings are error-prone.
- **Study notes:** Track `since/removed` markers carefully; validate required vs optional attributes per pool type before automation.

### `sources/virtualization-containers/libvirt/docs/formatstoragecaps.rst`
- **Purpose:** Documents capabilities XML returned by `virConnectGetStoragePoolCapabilities`.
- **Important symbols/config:** Root `<storagepoolCapabilities>`, per-`<pool type supported>`, `<poolOptions>`, `<volOptions>`, `<defaultFormat>`, `<enum name='sourceFormatType|targetFormatType'>`.
- **Dependencies:** Libvirt connection API and storage driver capability reporting.
- **Integration role:** Discovery endpoint for UI/automation to dynamically constrain valid pool/volume formats.
- **Risks:** Sample XML has malformed self-closing tags (`</>`), so treat examples as conceptual, not literal.
- **Study notes:** Use this schema to avoid hardcoding format lists per backend.

### `sources/virtualization-containers/libvirt/docs/formatstorageencryption.rst`
- **Purpose:** Defines XML for storage volume encryption metadata in storage/domain contexts.
- **Important symbols/config:** `<encryption format=...>`, optional `engine` (`qemu`, `librbd`), repeated `<secret type uuid|usage>`, optional `cipher`/`ivgen` for LUKS creation.
- **Dependencies:** QEMU driver, libvirt secret API (`virSecretSetValue`), Ceph/librbd version requirements for layered/luks2 paths.
- **Integration role:** Bridges secret management and disk format semantics into VM/storage provisioning workflows.
- **Risks:** Engine support differs by driver (`storage` ignores `engine`); `qcow/default` creation deprecated; `luks2/luks-any` constrained to RBD+librbd path.
- **Study notes:** Separate “can parse/use” vs “can create” support; layered RBD encryption needs ordered secret list.

### `sources/virtualization-containers/libvirt/docs/glib-adoption.rst`
- **Purpose:** Internal coding-direction doc to prefer GLib abstractions over legacy libvirt helpers.
- **Important symbols/config:** Replace `VIR_APPEND/INSERT/DELETE_ELEMENT` with `GArray`/`GPtrArray`/`GByteArray`; replace `virObject` with `GObject`.
- **Dependencies:** GLib/GObject.
- **Integration role:** Guides code modernization and consistency in new contributions.
- **Risks:** Mixed old/new patterns in codebase can create style drift.
- **Study notes:** Treat this as policy for new code, not immediate blanket refactor mandate.

### `sources/virtualization-containers/libvirt/docs/goals.rst`
- **Purpose:** Defines core terminology and scope of libvirt APIs.
- **Important symbols/config:** Node/hypervisor/domain definitions; remote-capable single-node management scope; resource APIs in scope.
- **Dependencies:** Conceptual only; informs all API design docs.
- **Integration role:** Architectural north star for deciding what belongs in libvirt vs higher-level orchestration.
- **Risks:** Misreading “single node” can obscure migration/multi-node interaction exceptions.
- **Study notes:** Useful baseline when evaluating feature fit.

### `sources/virtualization-containers/libvirt/docs/golang.rst`
- **Purpose:** Routing page for modern Go bindings and deprecation notice for old packages.
- **Important symbols/config:** Modern modules `libvirt.org/go/libvirt`, `libvirt.org/go/libvirtxml`; obsolete `libvirt-go`, `libvirt-go-xml`.
- **Dependencies:** Go modules ecosystem and pkg.go.dev docs.
- **Integration role:** Migration pointer for Go developers.
- **Risks:** Minor typo/format issue in obsolete package bullet (`))`), but intent is clear.
- **Study notes:** Prefer module-based imports for future compatibility.

### `sources/virtualization-containers/libvirt/docs/governance.rst`
- **Purpose:** Community governance model, roles, conduct, and decision process.
- **Important symbols/config:** Roles (`users`, `contributors`, `committers`, `security team`), “rough consensus”, DCO requirement.
- **Dependencies:** Links to contact/security/hacking process docs.
- **Integration role:** Operational policy for accepting work and resolving disputes.
- **Risks:** “Rough consensus” is intentionally flexible; requires social judgment not strict procedural checks.
- **Study notes:** Essential for contributor onboarding and escalation norms.

### `sources/virtualization-containers/libvirt/docs/hacking.rst`
- **Purpose:** Practical contribution workflow (build, test, submit, DCO).
- **Important symbols/config:** `ninja test`, mailing-list patch flow, Signed-off-by/DCO, release notes/testing expectations.
- **Dependencies:** GitLab repos, Weblate, CI, contributing subdocs.
- **Integration role:** Main contributor entrypoint.
- **Risks:** Explicit policy to decline AI-generated content in patches is strict and high-impact for contributor workflow.
- **Study notes:** Patch-by-patch green tests and mailing-list process are non-optional norms.

### `sources/virtualization-containers/libvirt/docs/hooks.rst`
- **Purpose:** Hook-script API for daemon/domain/network lifecycle integration.
- **Important symbols/config:** Hook paths (`/etc/libvirt/hooks/*` and `*.d/`), argv contract (object/op/subop/extra), stdin XML payload rules, driver-specific call sequences.
- **Dependencies:** Libvirt daemon lifecycle, driver events (qemu/lxc/libxl/bhyve/network), host scripting runtime.
- **Integration role:** Extension point for site-specific orchestration/policy gates.
- **Risks:** Synchronous execution can block startup; nonzero exits abort some operations; calling libvirt from hooks can deadlock.
- **Study notes:** Migration/restore hooks can filter XML via stdout; ordering and failure semantics in `.d/` chains matter.

### `sources/virtualization-containers/libvirt/docs/index.rst`
- **Purpose:** Docs site landing page and navigation hub.
- **Important symbols/config:** Platform list, quick links, XML docs index, blog planet embed.
- **Dependencies:** Many internal docs plus external blog script.
- **Integration role:** Top-level user orientation.
- **Risks:** Raw JS embed can fail independently of docs build.
- **Study notes:** Good map of the documentation taxonomy.

### `sources/virtualization-containers/libvirt/docs/issue-handling.rst`
- **Purpose:** GitLab issue triage/state model for upstream maintenance.
- **Important symbols/config:** `kind::` labels (`bug/enhancement/support/discussion`), state labels (`confirmed/unconfirmed/needinfo`), triage checklist.
- **Dependencies:** GitLab labeling/search links, governance code of conduct.
- **Integration role:** Keeps backlog queryable and actionable.
- **Risks:** Typos/inconsistencies (`state:needinfo` vs `state::needinfo`, spelling errors) may cause label misuse.
- **Study notes:** Core workflow is label-first triage and timely closure of stale `needinfo`.

### `sources/virtualization-containers/libvirt/docs/libvirt-go-xml.rst`
- **Purpose:** Deprecation page for legacy non-module Go XML bindings.
- **Important symbols/config:** Legacy import `libvirt.org/libvirt-go-xml`; replacement `libvirt.org/go/libvirtxml`; frozen past 7.4.0.
- **Dependencies:** Go tooling, semver/modules transition.
- **Integration role:** Migration guidance with compatibility caveat.
- **Risks:** Users staying on legacy package miss new schema fields permanently.
- **Study notes:** API shape mostly compatible; import path migration is primary task.

### `sources/virtualization-containers/libvirt/docs/libvirt-go.rst`
- **Purpose:** Deprecation page for legacy non-module Go CGo bindings.
- **Important symbols/config:** Legacy `libvirt.org/libvirt-go`; replacement `libvirt.org/go/libvirt`; frozen past 7.4.0.
- **Dependencies:** Native libvirt C API via CGo.
- **Integration role:** Versioning/toolchain migration pointer.
- **Risks:** Legacy users lose access to new API constants/features.
- **Study notes:** Conceptual 1:1 mapping to native API remains reference model.

### `sources/virtualization-containers/libvirt/docs/logging.rst`
- **Purpose:** Logging model and config for library + daemon.
- **Important symbols/config:** Levels 1–4, env vars (`LIBVIRT_DEBUG`, `LIBVIRT_LOG_FILTERS`, `LIBVIRT_LOG_OUTPUTS`), daemon config (`log_level`, `log_filters`, `log_outputs`), output syntaxes, journald fields/message IDs.
- **Dependencies:** Syslog/journald/filesystem, systemd detection, libvirt categories.
- **Integration role:** Debugging/operability backbone.
- **Risks:** Misconfigured filters/outputs silently reduce visibility; SIGHUP does not reload daemon logging config.
- **Study notes:** For deep debugging, combine low-level filter with matching low-threshold output sink.

### `sources/virtualization-containers/libvirt/docs/macos.rst`
- **Purpose:** macOS support and minimal setup guide.
- **Important symbols/config:** Homebrew install, `hvf` domain type (since 8.1.0), QEMU >=2.12 for acceleration.
- **Dependencies:** Homebrew packages, Hypervisor.framework, QEMU.
- **Integration role:** Platform-specific quickstart.
- **Risks:** Scope is concise; omits advanced macOS caveats.
- **Study notes:** Distinguishes client and server usage on macOS.

### `sources/virtualization-containers/libvirt/docs/manifest.json`
- **Purpose:** Web app manifest for docs site assets/theme.
- **Important symbols/config:** App name `Libvirt`, icon set, `theme_color`/`background_color` white, `display: standalone`.
- **Dependencies:** Referenced PNG assets at root.
- **Integration role:** Browser install/PWA metadata for docs frontend.
- **Risks:** Only two icon sizes; missing fields (start_url, scope) may limit PWA behavior.
- **Study notes:** Pure static metadata, consumed by `page.xsl` via `<link rel="manifest">`.

### `sources/virtualization-containers/libvirt/docs/meson.build`
- **Purpose:** Full docs build/install pipeline definition in Meson.
- **Important symbols/config:** `docs_rst_files` registry, asset install list, docutils `rst2html5` validation workaround, XSLT generation loop, API XML generation target, `install-web` target, HTML link checker test.
- **Dependencies:** Meson, Python tools, `rst2html5` (docutils variant), `xsltproc`, generated API sources, subdirs (`css/js/fonts/...`).
- **Integration role:** Central orchestrator for producing/publishing documentation site.
- **Risks:** Toolchain/version sensitivity (explicit rst2html5 binary discrimination); long static file lists can drift.
- **Study notes:** Any new doc page must be added to `docs_rst_files` to enter build and install.

### `sources/virtualization-containers/libvirt/docs/migration.rst`
- **Purpose:** Detailed migration architecture and operational guidance.
- **Important symbols/config:** Native vs tunnelled transport, direct vs p2p/unmanaged control flows, flags (`VIR_MIGRATE_*`), URI triad semantics, storage copy options, config persistence flags.
- **Dependencies:** Hypervisor-specific migration support (primarily QEMU/Xen/VMware/VirtualBox), remote transport, network/security setup.
- **Integration role:** Design and runbook reference for migration tooling.
- **Risks:** Feature availability varies by mode; credential context differs in p2p; incorrect URI/interface/firewall choices cause failures.
- **Study notes:** Read flag/mode matrix before implementing orchestration logic.

### `sources/virtualization-containers/libvirt/docs/mstile-150x150.png`
- **Purpose:** Static image asset (Windows tile icon) for docs site branding.
- **Important symbols/config:** Binary PNG, nominally 150x150.
- **Dependencies:** Referenced by site assets/browser metadata.
- **Integration role:** UI/favicon ecosystem only.
- **Risks:** Binary not human-reviewable in text workflow.
- **Study notes:** Validate dimensions/format via image tooling if needed.

### `sources/virtualization-containers/libvirt/docs/newapi.xsl`
- **Purpose:** XSLT to transform libvirt API XML into per-module HTML API docs.
- **Important symbols/config:** `symbols` key, tokenized cross-linking (`dumptext`/`dumptoken`), text/code block formatting, templates for typedef/enum/struct/function/macro, ACL section rendering, multi-document output via `xsl:document`.
- **Dependencies:** EXSLT (`common`, `strings`), `page.xsl`, generated API XML.
- **Integration role:** API reference generation engine.
- **Risks:** Complex XSLT string logic is brittle; punctuation-token linking heuristics may miss/overlink.
- **Study notes:** Good place to modify API doc presentation uniformly.

### `sources/virtualization-containers/libvirt/docs/newreposetup.rst`
- **Purpose:** Checklist for creating/locking new libvirt repos in GitLab + GitHub.
- **Important symbols/config:** Branch/tag protection patterns, merge settings, push rules (`Signed-off-by`), mirroring credentials, CI variables, GitHub lockdown expectations.
- **Dependencies:** Admin access to both orgs; operational secrets/tokens.
- **Integration role:** Governance/infra standardization for new project repos.
- **Risks:** Contains operationally sensitive path reference for token location; settings can become stale as platform UIs evolve.
- **Study notes:** Treat as baseline template, then verify against current platform policy.

### `sources/virtualization-containers/libvirt/docs/nss.rst`
- **Purpose:** Documents libvirt NSS modules for hostname resolution to guest IPs.
- **Important symbols/config:** `libvirt` vs `libvirt_guest` NSS modules, `nsswitch.conf` order, `authselect` feature toggle, NAT/dnsmasq dependency, debug env `LIBVIRT_NSS_DEBUG`.
- **Dependencies:** libc NSS, dnsmasq-managed NAT networks, distro packaging.
- **Integration role:** Improves SSH/usability without per-tool libvirt integration.
- **Risks:** Only works for NATed libvirt networks; behavior depends on guest/DHCP naming quality.
- **Study notes:** Prefer combined module order for best fallback behavior; SSH proxy is documented alternative.

### `sources/virtualization-containers/libvirt/docs/page.xsl`
- **Purpose:** Master HTML page wrapper template used by docs generation.
- **Important symbols/config:** Global layout (nav/search/footer), asset links, manifest/favicon references, page metadata injection, docutils container compatibility logic, heading permalink injection.
- **Dependencies:** XSLT processor, source HTML from rst conversion, `main.css`/`main.js`.
- **Integration role:** Shared presentation shell for all docs pages.
- **Risks:** Assumes specific docutils HTML structures; UI breakage propagates site-wide.
- **Study notes:** Central file for global docs UX changes.

### `sources/virtualization-containers/libvirt/docs/pci-addresses.rst`
- **Purpose:** Explains why domain XML PCI addresses may differ from guest-visible addresses.
- **Important symbols/config:** Controller models (`pcie-expander-bus`, `spapr-pci-host-bridge`, zPCI), `busNr`, `uid/fid`, source vs target addresses for hostdev.
- **Dependencies:** QEMU machine/arch behavior and guest PCI enumeration.
- **Integration role:** Prevents misdiagnosis in topology/device-assignment debugging.
- **Risks:** Address assumptions can break automation that expects literal XML-to-guest identity.
- **Study notes:** Track topology relationships, not raw BDF equivalence.

### `sources/virtualization-containers/libvirt/docs/pci-hotplug.rst`
- **Purpose:** Planning guide for PCI topology to support hotplug per machine/architecture.
- **Important symbols/config:** Required controller preallocation (`pcie-root-port`, `pcie-to-pci-bridge`, extra `pci-root` on pseries), default topologies by `q35`, `i440fx`, `pseries`, `virt`.
- **Dependencies:** QEMU machine type and architecture semantics.
- **Integration role:** Capacity planning input for guest XML design.
- **Risks:** Under-provisioned controllers block future hotplug; adding controllers can be consumed by initial devices unexpectedly.
- **Study notes:** Decide hotplug envelope up front and encode it explicitly in XML.

### `sources/virtualization-containers/libvirt/docs/platforms.rst`
- **Purpose:** Policy for supported host OS/build targets and hypervisor-version windows.
- **Important symbols/config:** Distros considered for baseline, support lifetime rules, Windows toolchain/API target, 5-year policy for non-distro hypervisors.
- **Dependencies:** Upstream distro packaging ecosystems, Repology references.
- **Integration role:** Sets compatibility floor for dependency/version decisions.
- **Risks:** Policy-oriented; concrete versions are external and moving.
- **Study notes:** Use with current distro package inventories when proposing minimum bumps.

### `sources/virtualization-containers/libvirt/docs/programming-languages.rst`
- **Purpose:** Language policy for repo contributions.
- **Important symbols/config:** Preferred `C` and `Python`; new `Perl`/`Shell` discouraged for build scripts.
- **Dependencies:** Build tooling and maintainer capacity considerations.
- **Integration role:** Reduces long-term maintenance surface.
- **Risks:** Mentions Python 2.7 compatibility, which may be legacy-sensitive.
- **Study notes:** Treat as strategic simplification policy.

### `sources/virtualization-containers/libvirt/docs/python.rst`
- **Purpose:** Describes Python bindings model and C-to-Python API mapping patterns.
- **Important symbols/config:** `virConnect`/`virDomain` class method mapping, mapping exceptions (`listDomainsID`, `info()` tuple semantics), example usage with exceptions.
- **Dependencies:** Auto-generated bindings from XML API description.
- **Integration role:** Developer orientation for Python consumers.
- **Risks:** Doc style suggests older idioms; may lag newer Python binding ergonomics.
- **Study notes:** Core concept is near-1:1 native API mapping with minor convenience transformations.

### `sources/virtualization-containers/libvirt/docs/remote.rst`
- **Purpose:** Remote connection architecture, transport options, and daemon config.
- **Important symbols/config:** Remote URIs, transports (`tls/unix/ssh/ext/tcp/libssh2/libssh`), `libvirtd.conf` knobs (`listen_*`, ports, socket perms, TLS files, DN ACL), IPv6 behavior.
- **Dependencies:** `libvirtd`, network/security stack, certificates, SSH tools/netcat.
- **Integration role:** Foundation for distributed management and migration flows.
- **Risks:** Insecure transport (`tcp`) can be enabled accidentally; listener mode and cert/DN config are common misconfiguration points.
- **Study notes:** URI scheme decides transport; peer credential contexts matter operationally.

### `sources/virtualization-containers/libvirt/docs/secretencryption.rst`
- **Purpose:** Secret-at-rest encryption behavior and configuration for libvirt secret storage.
- **Important symbols/config:** `encrypt_data`, `secrets_encryption_key`, systemd credential sealing (`LoadCredentialEncrypted`), manual key generation, downgrade incompatibility warning.
- **Dependencies:** `virtsecretd`, optional systemd creds and TPM policies, `secret.conf`.
- **Integration role:** Security-hardening layer for persistent secret objects.
- **Risks:** Turning encryption off can orphan encrypted secrets; encrypted format not backward compatible with older libvirt.
- **Study notes:** Migration strategy must include explicit re-write/decrypt planning before downgrade.

### `sources/virtualization-containers/libvirt/docs/securityprocess.rst`
- **Purpose:** Responsible disclosure workflow and security team operating model.
- **Important symbols/config:** Report channel `security@lists.libvirt.org`, embargo timelines, CVE assignment, notice publication repo/site.
- **Dependencies:** Security team governance and vendor coordination.
- **Integration role:** Project-level incident response and coordinated release process.
- **Risks:** Embargo handling requires strict confidentiality discipline.
- **Study notes:** Distro maintainers backport from published fixes; master-first policy.

### `sources/virtualization-containers/libvirt/docs/site.xsl`
- **Purpose:** Site-level XSL wrapper extending `page.xsl` and enabling include fragments.
- **Important symbols/config:** Imports `page.xsl`, `include` template pulling generated docs from build dir, passes page params through.
- **Dependencies:** EXSLT `node-set`, generated intermediary HTML files.
- **Integration role:** Final assembly layer for static docs pages.
- **Risks:** Path assumptions (`$builddir/docs/...`) can break if build layout changes.
- **Study notes:** Keeps common page chrome centralized while allowing content composition.

### `sources/virtualization-containers/libvirt/docs/ssh-proxy.rst`
- **Purpose:** Explains libvirt SSH proxy for guest access via VSOCK when normal networking lookup is insufficient.
- **Important symbols/config:** SSH config drop-in (`30-libvirt-ssh-proxy.conf`), address forms (`qemu:system/...`, `qemu/...`), guest lookup rules, guest-side VSOCK SSH requirements.
- **Dependencies:** `libvirt-ssh-proxy` package, QEMU domains, VSOCK device in domain XML, guest SSH daemon/systemd or forwarding service.
- **Integration role:** Host-to-guest command/access path independent of guest IP connectivity.
- **Risks:** Currently QEMU-only; requires guest-side SSH over VSOCK configuration.
- **Study notes:** Useful fallback/complement to NSS-based name resolution.

