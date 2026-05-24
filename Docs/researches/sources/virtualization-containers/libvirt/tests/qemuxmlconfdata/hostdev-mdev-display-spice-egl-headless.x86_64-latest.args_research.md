# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-egl-headless.x86_64-latest.args

Source group: `group-029808-52494c264410`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl.x86_64-latest.xml`
Purpose: normalized/expanded SDL graphics domain for x86_64 test output. Symbols/config: `<graphics type='sdl' display=':0.1' xauth=...>`, explicit CPU model, PCI addresses, `memballoon model='none'`. Deps: QEMU SDL frontend + X11 auth file. Integration: expected post-format XML for qemuxml2argv/qemuxml2xml regression checks. Risks: host X display/Xauthority coupling. Study: compare with non-latest input to see auto-added defaults/addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl.xml`
Purpose: source XML fixture for SDL graphics conversion tests. Symbols/config: minimal controllers, SDL display + xauth, VGA video. Deps: libvirt XML parser, SDL capability path. Integration: baseline input transformed into `*.x86_64-latest.xml`. Risks: implicit defaults may hide behavior drift. Study: diff against latest variant for normalization rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-agent-file-xfer.x86_64-latest.args`
Purpose: expected QEMU CLI for SPICE with agent file transfer disabled. Symbols/config: `-spice ... disable-agent-file-xfer=on`, secure/insecure channel split, dual QXL devices, spice audiodev. Deps: SPICE server, TLS cert dir, qxl devices. Integration: argv golden file asserting XML->CLI mapping. Risks: channel security misconfiguration if defaults change. Study: map `<filetransfer enable='no'/>` to `disable-agent-file-xfer=on`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-agent-file-xfer.x86_64-latest.xml`
Purpose: normalized XML for SPICE file-transfer-off scenario. Symbols/config: `<channel name='main' secure>`, `<channel name='inputs' insecure>`, `<filetransfer enable='no'/>`, two QXL videos. Deps: SPICE + QXL support. Integration: canonical XML paired with argv expected file. Risks: mixed channel modes require careful policy handling. Study: verify audio + balloon defaults insertion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-agent-file-xfer.xml`
Purpose: source fixture for SPICE file transfer disable behavior. Symbols/config: minimal controllers, SPICE channels + `<filetransfer enable='no'/>`, two qxl models. Deps: libvirt SPICE XML handling. Integration: input for expansion into latest normalized XML/args. Risks: missing explicit audio in input may surprise readers. Study: inspect where audio element gets auto-added.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-agentmouse.x86_64-latest.args`
Purpose: expected CLI for SPICE agent mouse disabled/server mode with vdagent channel. Symbols/config: `agent-mouse=off`, `virtio-serial-pci`, `spicevmc name=vdagent`, cirrus vga. Deps: SPICE agent channel stack, virtio-serial. Integration: validates graphics mouse policy translation to QEMU flags. Risks: agent channel mismatch breaks pointer behavior. Study: correlate `<mouse mode='server'/>` with `agent-mouse=off`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-agentmouse.x86_64-latest.xml`
Purpose: normalized XML for SPICE mouse-mode + vdagent case. Symbols/config: `<mouse mode='server'/>`, virtio-serial controller/channel, cpuset retained, spice audio. Deps: SPICE, virtio-serial. Integration: canonical expected XML for parser/formatter tests. Risks: cpuset parsing edge cases unrelated but present. Study: note explicit PCI slot `0x0a` for virtio-serial.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-agentmouse.xml`
Purpose: compact source fixture for SPICE server mouse mode. Symbols/config: `<graphics ...><mouse mode='server'/></graphics>`, spicevmc channel target. Deps: SPICE agent plumbing. Integration: feeds normalization + argv generation. Risks: old-style memory unit omission (`<memory>219136</memory>`) tests compatibility. Study: compare with latest to see inserted CPU/audio/input defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-auto-socket-cfg.x86_64-latest.args`
Purpose: expected CLI when SPICE auto socket config policy is active. Symbols/config: `-spice unix=on,addr=/var/lib/libvirt/.../spice.sock`, no fixed TCP ports. Deps: filesystem socket path creation in domain runtime dir. Integration: validates config-driven socket autogeneration path. Risks: stale socket path conflicts. Study: distinguish from explicit `<listen type='socket'/>` fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-auto-socket-cfg.x86_64-latest.xml`
Purpose: normalized XML for autoport SPICE config-driven behavior. Symbols/config: `<graphics type='spice' autoport='yes'><listen type='address'/></graphics>`. Deps: libvirt daemon config deciding socket backend. Integration: XML side of policy-driven CLI translation test. Risks: XML alone under-specifies runtime transport choice. Study: inspect why args become unix socket despite `listen type='address'`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-auto-socket-cfg.xml`
Purpose: source fixture for SPICE auto socket via global config behavior. Symbols/config: minimal SPICE `autoport='yes'` with empty address listen. Deps: daemon config, not XML explicit fields. Integration: regression coverage for config influence on argv. Risks: brittle across daemon default changes. Study: compare with `graphics-spice-auto-socket*` explicit socket listen fixtures.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-auto-socket.x86_64-latest.args`
Purpose: expected CLI for explicit SPICE socket auto behavior. Symbols/config: same unix socket path under domain dir, spice audiodev. Deps: SPICE unix socket backend. Integration: ensures `<listen type='socket'/>` maps to `unix=on,addr=...`. Risks: runtime dir permissions. Study: compare with `-cfg` variant to separate explicit vs policy behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-auto-socket.x86_64-latest.xml`
Purpose: normalized explicit socket-listen SPICE XML. Symbols/config: `<graphics type='spice'><listen type='socket'/></graphics>`. Deps: SPICE backend socket support. Integration: canonical output fixture. Risks: no explicit socket path means generated name semantics matter. Study: observe auto-generated path format in args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-auto-socket.xml`
Purpose: source fixture for explicit SPICE socket transport without fixed path. Symbols/config: `<listen type='socket'/>`. Deps: libvirt socket path generator. Integration: input for normalization/argv checks. Risks: environment-specific socket dir assumptions. Study: diff with `graphics-spice-socket.xml` (explicit `/tmp/spice.sock`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-compression.x86_64-latest.args`
Purpose: expected CLI for SPICE compression/tuning parameters. Symbols/config: `image-compression`, `jpeg-wan-compression`, `zlib-glz-wan-compression`, `playback-compression`, `streaming-video`. Deps: SPICE server supports those flags. Integration: validates detailed graphics subelement translation. Risks: option name drift across QEMU versions. Study: map each XML compression node to exact CLI key.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-compression.x86_64-latest.xml`
Purpose: normalized XML with full SPICE compression knobs. Symbols/config: `<image/> <jpeg/> <zlib/> <playback/> <streaming/>`, dual QXL cards. Deps: SPICE + qxl. Integration: canonical expected XML for tuning test. Risks: semantic differences between `auto` modes and runtime link quality. Study: compare with base `graphics-spice.xml` superset.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-compression.xml`
Purpose: source fixture for SPICE compression mapping tests. Symbols/config: same compression subtree in user-facing XML. Deps: parser for nested graphics subelements. Integration: input to generate latest XML and argv. Risks: none beyond option compatibility. Study: see if defaults inserted include audio and PCI addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-egl-headless.x86_64-latest.args`
Purpose: expected CLI for SPICE + EGL headless display combo. Symbols/config: `-spice ...`, plus `-display egl-headless,rendernode=/dev/dri/foo`. Deps: DRM render node availability, QEMU EGL-headless support. Integration: validates dual graphics elements behavior. Risks: rendernode path validity. Study: relation to invalid multiple-OpenGL test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-egl-headless.x86_64-latest.xml`
Purpose: normalized XML with SPICE network display plus secondary `<graphics type='egl-headless'/>`. Symbols/config: qxl primary video + spice audio. Deps: SPICE and EGL headless capabilities. Integration: expected XML for hybrid display modes. Risks: OpenGL display-count restrictions. Study: compare against invalid egl-headless+gl test fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-egl-headless.xml`
Purpose: source fixture for SPICE + egl-headless combination. Symbols/config: two `<graphics>` entries, one SPICE one egl-headless. Deps: multi-graphics parser path. Integration: feeds CLI generation with `-spice` + `-display`. Risks: capability gating differs by QEMU build. Study: confirm no `<gl>` node under SPICE here.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-gl-auto-rendernode.x86_64-latest.args`
Purpose: expected CLI for SPICE with OpenGL enabled and auto rendernode selection. Symbols/config: `-spice port=0,gl=on,rendernode=/dev/dri/foo`. Deps: GL-capable SPICE, render node. Integration: tests `<gl enable='yes'/>` translation when no listen endpoint. Risks: implicit listen none can surprise operators. Study: compare to explicit rendernode XML omission in latest output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-gl-auto-rendernode.x86_64-latest.xml`
Purpose: normalized XML for SPICE GL no-listen configuration. Symbols/config: `<listen type='none'/>`, `<gl enable='yes'/>`. Deps: SPICE GL support. Integration: expected normalization target for auto GL rendernode test. Risks: rendernode detail absent in XML output yet present in args from config/caps. Study: inspect where rendernode is sourced.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-gl-auto-rendernode.xml`
Purpose: source XML requesting SPICE GL with `autoport='no'` and no endpoint details. Symbols/config: `<gl enable='yes'/>` only, minimal devices. Deps: parser defaults. Integration: input for resolving to listen-none + CLI `port=0`. Risks: ambiguous operator intent. Study: useful for defaulting behavior documentation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-invalid-egl-headless.x86_64-latest.err`
Purpose: golden error for unsupported multiple OpenGL display backends. Symbols/config: message about “multiple OpenGL displays”. Deps: validation logic in libvirt/qemu driver. Integration: negative test expected stderr/text. Risks: wording changes can break brittle tests. Study: ties directly to fixture containing SPICE GL + egl-headless.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-invalid-egl-headless.xml`
Purpose: invalid source fixture combining SPICE GL and egl-headless simultaneously. Symbols/config: `<graphics type='spice'><gl enable='yes'/></graphics>` plus `<graphics type='egl-headless'/>`. Deps: validation path for OpenGL display count. Integration: drives negative validation case. Risks: none; intentionally invalid. Study: ensure test asserts failure before argv stage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-no-args.x86_64-latest.args`
Purpose: expected minimal SPICE CLI with no user graphics attrs. Symbols/config: `-spice port=0`, `listen none` semantics, basic cirrus and balloon. Deps: SPICE default plumbing. Integration: validates default graphics expansion from sparse XML. Risks: defaults vary across versions. Study: contrast with input using `autoport='no'` but no listen.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-no-args.x86_64-latest.xml`
Purpose: normalized XML for default SPICE settings. Symbols/config: `<listen type='none'/>` inserted; explicit controllers/audio/video addresses. Deps: normalization defaults logic. Integration: canonical output fixture. Risks: silent conversion to non-listening SPICE endpoint may confuse users. Study: compare with `graphics-spice.xml` full config.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-no-args.xml`
Purpose: sparse source fixture (`<graphics type='spice' autoport='no'/>`). Symbols/config: minimal display declaration with few devices. Deps: defaulting in libvirt. Integration: baseline for no-args behavior. Risks: under-specified security/network exposure. Study: verify why result becomes `listen none` + `port=0`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-qxl-vga.x86_64-latest.args`
Purpose: expected CLI for SPICE with primary qxl-vga + secondary qxl. Symbols/config: TLS main secure, inputs insecure, two QXL devices with different VRAM. Deps: SPICE + qxl-vga support. Integration: validates multi-video SPICE mapping. Risks: mixed channel security expectations. Study: compare to base SPICE fixture with extra compression/filetransfer flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-qxl-vga.x86_64-latest.xml`
Purpose: normalized XML for dual-qxl SPICE setup. Symbols/config: `<channel main secure>`, `<channel inputs insecure>`, two video models with primary attr on first. Deps: qxl multihead support. Integration: expected XML for qxl-vga test. Risks: guest driver dependency on QXL. Study: check slot assignment (`0x2`, `0x4`) consistency.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-qxl-vga.xml`
Purpose: source fixture for qxl-vga SPICE scenario. Symbols/config: SPICE with explicit channels; two qxl models. Deps: XML parser for multi-video arrangement. Integration: input for normalized XML/args generation. Risks: no explicit audio in source. Study: expansion adds audio and controller addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-sasl.x86_64-latest.args`
Purpose: expected CLI for SPICE with SASL auth + TLS default secure channel mode. Symbols/config: env `SASL_CONF_PATH`, `-spice ... sasl=on ... tls-channel=default`. Deps: SASL config and SPICE certs. Integration: auth-related graphics regression test. Risks: auth config path portability. Study: note XML does not show sasl flag directly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-sasl.x86_64-latest.xml`
Purpose: normalized XML for SPICE SASL-secure default mode case. Symbols/config: `defaultMode='secure'`, listen address 127.0.0.1, qxl + spice audio. Deps: SPICE security mode mapping. Integration: expected XML when SASL/TLS policy enabled. Risks: auth semantics partially external to XML. Study: verify CLI includes SASL despite identical graphics XML shape to non-SASL secure setups.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-sasl.xml`
Purpose: source fixture for SPICE secure default mode that pairs with SASL-enabled test env. Symbols/config: `defaultMode='secure'`, fixed ports/listen. Deps: test harness env toggles SASL behavior. Integration: input to auth-sensitive argv generation. Risks: coupling to environment knobs rather than XML fields. Study: compare with non-SASL `graphics-spice-qxl-vga.xml`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-socket.x86_64-latest.args`
Purpose: expected CLI for SPICE using explicit unix socket path. Symbols/config: `-spice unix=on,addr=/tmp/spice.sock`. Deps: filesystem socket accessibility. Integration: validates `listen type='socket' socket='...'` mapping. Risks: hardcoded `/tmp` path conflicts. Study: compare to auto-socket generated path behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-socket.x86_64-latest.xml`
Purpose: normalized XML for explicit SPICE socket listener. Symbols/config: `<listen type='socket' socket='/tmp/spice.sock'/>`. Deps: SPICE socket mode. Integration: canonical output fixture. Risks: path security/cleanup responsibility. Study: confirm no TCP port/tls fields in this mode.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-socket.xml`
Purpose: source fixture for explicit SPICE unix socket endpoint. Symbols/config: same socket listen definition with minimal devices. Deps: parser support for socket attribute. Integration: input for socket argv generation. Risks: path contains absolute host FS dependency. Study: compare with VNC socket fixtures for common mapping patterns.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-timeout.x86_64-latest.args`
Purpose: expected CLI for richer KVM guest using SPICE with password/connected policy encoded elsewhere. Symbols/config: `-spice port=5900,addr=127.0.0.1`, AC97 sound + spice audiodev, tablet input. Deps: kvm accel, network tap, sound device, SPICE. Integration: regression for legacy f14 domain with many defaults/compat fields. Risks: stale password/time semantics not reflected in args here. Study: contrast XML passwd/connected attrs vs CLI omission.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-timeout.x86_64-latest.xml`
Purpose: normalized XML for legacy SPICE timeout/password fixture. Symbols/config: `passwd='sercet'`, `passwdValidTo='2011-05-31T16:11:22'`, `connected='disconnect'`, rich features/acpi/apic/pae. Deps: legacy XML compatibility. Integration: tests preservation/normalization of older graphics auth fields. Risks: typo-like passwd value is intentional test data. Study: check whether runtime ignores expired password timestamp.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-timeout.xml`
Purpose: source fixture for SPICE password validity/disconnect policy. Symbols/config: same key graphics attrs with less explicit defaults. Deps: parser of deprecated/legacy fields. Integration: input for latest normalization and argv rendering. Risks: ambiguity of `connected='disconnect'` semantics. Study: watch inserted model types and audio element.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-usb-redir.x86_64-latest.args`
Purpose: expected CLI for SPICE USB redirection (tcp + spicevmc redirdevs). Symbols/config: ICH9 EHCI/UHCI stack, `tls-channel=usbredir`, `usb-redir` devices, clipboard off, compression settings. Deps: usbredir support, SPICE channels, multiple USB controllers. Integration: validates complex graphics+redirdev mapping. Risks: controller topology fragile; port assignments matter. Study: map each `<redirdev>` to chardev/device pair.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-usb-redir.x86_64-latest.xml`
Purpose: normalized XML for SPICE usbredir with security/compression settings. Symbols/config: `<channel name='usbredir' mode='secure'/>`, two `<redirdev>` entries (`tcp` and `spicevmc`), explicit ICH9 controller addresses. Deps: SPICE/usbredir/QEMU USB controller models. Integration: expected XML for complex feature test. Risks: mixed transport + fixed usb port can conflict. Study: compare to base source ordering differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice-usb-redir.xml`
Purpose: source fixture for SPICE + USB redirection. Symbols/config: graphics channels/compression/clipboard + EHCI/UHCI controllers + redirdevs. Deps: parser for usbredir schema. Integration: input for normalized XML/argv check. Risks: ordering differences vs normalized output can mask semantic changes. Study: verify controller index/model normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice.x86_64-latest.args`
Purpose: full-feature SPICE expected CLI baseline. Symbols/config: secure default mode, explicit channel security, compression knobs, clipboard/filetransfer disabled. Deps: SPICE, TLS x509 dir, qxl dual video. Integration: canonical “everything enabled/disabled” mapping test. Risks: many flags increase drift risk when QEMU options evolve. Study: use as reference for other SPICE fixtures.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice.x86_64-latest.xml`
Purpose: normalized XML counterpart of full SPICE baseline. Symbols/config: `defaultMode='secure'`, channels, compression subtree, `<clipboard copypaste='no'/>`, `<filetransfer enable='no'/>`. Deps: full graphics schema support. Integration: expected output for parser/formatter and CLI translator. Risks: policy interactions among security/channel settings. Study: compare with reduced variants to isolate single-option effects.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-spice.xml`
Purpose: source fixture for comprehensive SPICE option set. Symbols/config: mirrors most normalized fields but fewer explicit defaults (no audio/controllers addresses). Deps: XML defaulting and expansion logic. Integration: primary input for SPICE regression family. Risks: implicit defaults can hide regressions. Study: diff against latest to see auto-added primary flags and devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-auto-socket-cfg.x86_64-latest.args`
Purpose: expected CLI for VNC auto-socket via config path. Symbols/config: `-vnc vnc=unix:/var/lib/libvirt/.../vnc.sock,audiodev=audio1`, audio driver none. Deps: runtime dir socket handling. Integration: validates config-driven socket generation for VNC. Risks: stale/generated socket cleanup. Study: compare with explicit socket fixture and remove-generated-socket case.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-auto-socket-cfg.x86_64-latest.xml`
Purpose: normalized XML for VNC autoport config scenario. Symbols/config: `<graphics type='vnc' port='-1' autoport='yes'><listen type='address'/></graphics>`, explicit disk/controller/video. Deps: daemon config influences transport. Integration: XML side of policy test. Risks: XML doesn’t reveal eventual unix socket transport. Study: understand config override precedence.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-auto-socket-cfg.xml`
Purpose: sparse source fixture for VNC config-derived socket behavior. Symbols/config: `<graphics type='vnc'/>` with disk/ide. Deps: global libvirt VNC settings. Integration: input to ensure config converts generic VNC to unix socket argv. Risks: environment-dependent output. Study: compare to `graphics-vnc-remove-generated-socket.xml`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-auto-socket.x86_64-latest.args`
Purpose: expected CLI for explicit VNC listen socket auto path. Symbols/config: same generated unix socket path in domain runtime dir. Deps: vnc unix socket backend. Integration: validates `<listen type='socket'/>` with generated path. Risks: permissions/cleanup. Study: distinguish from config-driven variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-auto-socket.x86_64-latest.xml`
Purpose: normalized XML for VNC socket listen without explicit filename. Symbols/config: `<graphics type='vnc'><listen type='socket'/></graphics>`. Deps: path autogeneration logic. Integration: expected expansion output. Risks: unresolved path until runtime. Study: inspect generated path pattern in args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-auto-socket.xml`
Purpose: source fixture for VNC socket transport via listen element. Symbols/config: `<listen type='socket'/>`. Deps: parser + socket-path generator. Integration: conversion test input. Risks: portability of generated path assumptions. Study: compare with explicit socket and cfg variants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-egl-headless.x86_64-latest.args`
Purpose: expected CLI for VNC on IPv6 plus egl-headless display backend. Symbols/config: `-vnc '[2001:...]:3'`, `-display egl-headless,rendernode=...`. Deps: IPv6 parsing + EGL support. Integration: validates dual-display non-GL conflict path for VNC. Risks: IPv6 bracket/port formatting regressions. Study: compare with no-listen-attr fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-egl-headless.x86_64-latest.xml`
Purpose: normalized XML for VNC IPv6 endpoint + egl-headless. Symbols/config: `<graphics type='vnc' listen='2001:...'>` + second `<graphics type='egl-headless'/>`. Deps: multi-graphics schema support. Integration: expected normalized output. Risks: rendernode absent from XML output. Study: check rendernode sourcing from host caps/config.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-egl-headless.xml`
Purpose: source fixture combining VNC and egl-headless with explicit IPv6 listen. Symbols/config: vnc port 5903, address listen node, second graphics element. Deps: parser for IPv6 + multi-graphics. Integration: input for CLI generation. Risks: host not supporting egl-headless. Study: tie with SPICE egl-headless behavior differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-no-listen-attr.x86_64-latest.args`
Purpose: expected CLI ensuring listen address inferred from child `<listen>` when parent attr absent. Symbols/config: `-vnc '[2001:...]:3'`. Deps: XML merge logic between parent and nested listen node. Integration: regression for backward-compatible listen parsing. Risks: divergence between attr and subelement precedence. Study: compare input vs latest normalized that adds parent `listen=`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-no-listen-attr.x86_64-latest.xml`
Purpose: normalized XML adds `listen='...'` on graphics from child listen element. Symbols/config: explicit parent attr inserted. Deps: formatter normalization rules. Integration: expected output for no-listen-attr test. Risks: canonicalization could lose intent if multiple listen nodes existed. Study: confirm address consistency.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-no-listen-attr.xml`
Purpose: source fixture with listen only in nested element, not parent attr. Symbols/config: `<graphics ...><listen type='address' address='...'/></graphics>`. Deps: parser fallback logic. Integration: input to test canonical attr population. Risks: ambiguity if tooling reads only parent attr. Study: useful for schema migration behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-none.x86_64-latest.args`
Purpose: expected CLI for disabled VNC endpoint. Symbols/config: `-vnc none,audiodev=audio1`. Deps: QEMU `none` VNC mode. Integration: validates `<listen type='none'/>` mapping. Risks: confusion with `display none` (different semantic). Study: compare to SPICE `listen none` pattern.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-none.x86_64-latest.xml`
Purpose: normalized XML for VNC with no listener. Symbols/config: `<graphics type='vnc'><listen type='none'/></graphics>`. Deps: graphics schema support for none listen. Integration: canonical output fixture. Risks: operators may expect port field but none used. Study: check auto-added audio/video/controller defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-none.xml`
Purpose: source fixture for VNC disabled-listener mode. Symbols/config: same `<listen type='none'/>` with minimal controllers. Deps: parser + translator. Integration: input for none-mode args test. Risks: none significant. Study: compare with `graphics-vnc-no-args` style for default endpoint behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-policy.x86_64-latest.args`
Purpose: expected CLI for VNC share policy setting. Symbols/config: `-vnc '[::]:59630,share=allow-exclusive'`. Deps: IPv6 stack + QEMU VNC share policies. Integration: validates mapping of `sharePolicy` XML to CLI share parameter. Risks: policy string mapping changes could break compatibility. Study: test high port conversion (`65530` -> `:59630` offset semantics).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-policy.x86_64-latest.xml`
Purpose: normalized XML with VNC share policy. Symbols/config: `sharePolicy='allow-exclusive'`, listen `::`, fixed port 65530. Deps: parser for vnc policy enum. Integration: expected canonical representation. Risks: uncommon port values and IPv6 wildcard handling. Study: correlate VNC display-number math in args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-policy.xml`
Purpose: source fixture for VNC share policy behavior. Symbols/config: same sharePolicy + explicit disk/network basics. Deps: XML-to-argv policy mapping. Integration: input for regression around VNC `share=` flag. Risks: none beyond enum compatibility. Study: compare with powerControl test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-power.x86_64-latest.args`
Purpose: expected CLI for VNC power-control extension. Symbols/config: `-vnc '[::]:59630,power-control=on'`. Deps: QEMU VNC power control support. Integration: validates mapping from XML `powerControl='yes'`. Risks: exposing guest power actions over VNC. Study: compare security implications vs sharePolicy.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-power.x86_64-latest.xml`
Purpose: normalized XML with VNC power control enabled. Symbols/config: `powerControl='yes'`, IPv6 listen, fixed port. Deps: VNC extension support. Integration: expected normalized output. Risks: operational security if unauthenticated VNC. Study: verify CLI conversion to `power-control=on`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-power.xml`
Purpose: source fixture for VNC power control mapping. Symbols/config: same key graphics attrs, less expanded defaults. Deps: parser/translator. Integration: regression input. Risks: same as above. Study: compare with policy fixture to isolate single option behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-remove-generated-socket.x86_64-latest.args`
Purpose: expected CLI when stale generated socket path in source should be replaced by TCP autoport. Symbols/config: `-vnc 127.0.0.1:0` from autoport/listen-address. Deps: cleanup logic for generated-socket markers. Integration: regression for removing obsolete autogenerated socket URI. Risks: accidental removal of user-intended socket paths. Study: compare source socket under `domain-99.../delete.this.socket`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-remove-generated-socket.x86_64-latest.xml`
Purpose: normalized XML after generated socket removal. Symbols/config: rewritten to `port='-1' autoport='yes'` with address listen. Deps: normalization heuristics recognizing generated names. Integration: expected output for migration/cleanup behavior. Risks: heuristic false positives. Study: identify pattern used to classify generated sockets.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-remove-generated-socket.xml`
Purpose: source fixture containing generated-like stale socket path. Symbols/config: `<graphics type='vnc' socket='/var/lib/libvirt/qemu/domain-99.../delete.this.socket'/>`. Deps: cleanup transformation path. Integration: input for sanitization test. Risks: path-based magic behavior can surprise maintainers. Study: key negative/cleanup scenario.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-sasl.x86_64-latest.args`
Purpose: expected CLI for VNC with SASL enabled. Symbols/config: env `SASL_CONF_PATH`, `-vnc 127.0.0.1:3,sasl=on`. Deps: SASL config on host. Integration: auth mapping regression for VNC backend. Risks: XML does not explicitly represent SASL toggle. Study: compare with identical graphics XML in non-SASL tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-sasl.x86_64-latest.xml`
Purpose: normalized XML for VNC SASL case (shape same as normal VNC). Symbols/config: listen 127.0.0.1, fixed port 5903. Deps: test harness security settings. Integration: shows that SASL may be environmental/capability-driven. Risks: hidden auth behavior if relying on XML only. Study: pair with args/env to understand full semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-sasl.xml`
Purpose: source fixture for VNC SASL scenario. Symbols/config: same VNC listen/port as output. Deps: external SASL enable path. Integration: input for args generation with auth. Risks: indistinguishable from non-SASL at XML layer. Study: document env-driven behavior in test harness.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-socket-new-cmdline.x86_64-latest.args`
Purpose: expected CLI for VNC unix socket path containing `=` requiring new key-value syntax. Symbols/config: `-vnc vnc=unix:/tmp/foo=bar.sock`. Deps: QEMU parser quirks for comma/equals-separated options. Integration: regression guarding command-line escaping/formatting. Risks: wrong encoding breaks socket path parsing. Study: important for parser-safe argv generation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-socket-new-cmdline.x86_64-latest.xml`
Purpose: normalized XML preserving special socket path with `=`. Symbols/config: socket attr on graphics and listen node. Deps: XML escaping + argv writer. Integration: expected XML/CLI pair for tricky path encoding. Risks: path round-trip corruption. Study: compare with ordinary `/tmp/vnc.sock` fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-socket-new-cmdline.xml`
Purpose: minimal source fixture for special-char VNC socket path. Symbols/config: only emulator + graphics socket listen. Deps: normalization adds missing defaults/controllers. Integration: focused input for command-line encoding edge case. Risks: sparse XML can obscure issue focus. Study: keep as canonical reproducer for `=` path bug class.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-socket.x86_64-latest.args`
Purpose: expected CLI for regular explicit VNC unix socket. Symbols/config: `-vnc vnc=unix:/tmp/vnc.sock`. Deps: unix socket backend. Integration: baseline socket mapping test. Risks: none beyond path permissions. Study: baseline against new-cmdline special-path case.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-socket.x86_64-latest.xml`
Purpose: normalized XML for explicit `/tmp/vnc.sock` listen socket. Symbols/config: graphics `socket=` and nested listen socket attr. Deps: VNC socket parser/formatter. Integration: canonical output fixture. Risks: duplicated socket info (parent + child) must remain consistent. Study: verify synchronization rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-socket.xml`
Purpose: source fixture for explicit VNC socket via nested listen only. Symbols/config: `<listen type='socket' socket='/tmp/vnc.sock'/>`. Deps: normalization that copies socket to graphics attr in latest output. Integration: input for round-trip behavior. Risks: dual-representation drift in tooling. Study: compare with latest output canonicalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-tls-secret.x86_64-latest.args`
Purpose: expected CLI for VNC TLS credentials using encrypted password secret object + SASL. Symbols/config: `-object secret ...`, `tls-creds-x509 ... passwordid=... priority=...`, `-vnc ... tls-creds=...`. Deps: TLS cert dir, master key secret, SASL. Integration: security-sensitive argv generation regression. Risks: secret handling and cipher policy drift. Study: map secret XML source (not explicit here) from driver config.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-tls-secret.x86_64-latest.xml`
Purpose: normalized XML for VNC TLS+SASL runtime, visually similar to plain VNC XML. Symbols/config: listen 127.0.0.1:5903 only. Deps: external TLS config data store. Integration: ensures CLI can include TLS objects without XML graphics extensions. Risks: hidden security behavior not discoverable from XML alone. Study: inspect driver config inputs for tls-secret injection.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-tls-secret.xml`
Purpose: source fixture used for VNC TLS-secret test path. Symbols/config: plain VNC fixed port/listen. Deps: env/capabilities supply TLS+SASL details. Integration: input to generate security-rich args. Risks: low observability of security options in XML. Study: pair with args to understand full launch context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-tls.x86_64-latest.args`
Purpose: expected CLI for VNC TLS creds object (without password secret) + SASL. Symbols/config: `-object tls-creds-x509 ... verify-peer=true`, `-vnc ... tls-creds=...`. Deps: cert directory and SASL. Integration: regression for TLS object emission. Risks: TLS version defaults may vary. Study: compare with tls-secret variant for password-protected key handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-tls.x86_64-latest.xml`
Purpose: normalized XML for VNC TLS test, same visible graphics schema as plain VNC. Symbols/config: listen 127.0.0.1 port 5903. Deps: external driver-level TLS settings. Integration: confirms XML remains stable while args reflect TLS capabilities. Risks: misleading if users expect XML to encode TLS creds. Study: emphasize separation of policy/config and domain XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-tls.xml`
Purpose: source fixture for VNC TLS mapping path. Symbols/config: plain VNC settings. Deps: daemon/test env for TLS object generation. Integration: input side of TLS CLI regression. Risks: same as above. Study: useful for testing backward compatibility of security defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-websocket.x86_64-latest.args`
Purpose: expected CLI for VNC with websocket proxy port. Symbols/config: `-vnc 127.0.0.1:0,websocket=5700`. Deps: QEMU VNC websocket feature. Integration: validates websocket attr mapping. Risks: exposing additional surface on ws port. Study: confirm display-number to TCP port arithmetic (`:0` => 5900).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-websocket.x86_64-latest.xml`
Purpose: normalized XML with `websocket='5700'` plus fixed VNC port/listen. Symbols/config: graphics port 5900 autoport no, listen address 127.0.0.1. Deps: websocket option support. Integration: canonical output for websocket test. Risks: mismatch between websocket and VNC access controls. Study: compare with base VNC fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc-websocket.xml`
Purpose: source fixture for VNC websocket option. Symbols/config: same main graphics attrs but fewer normalized defaults. Deps: parser for websocket attribute. Integration: input for args generation with websocket flag. Risks: none notable. Study: inspect if controller auto-expansion differs due to no IDE controller.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc.x86_64-latest.args`
Purpose: expected baseline VNC CLI with IPv6 listen and disk-backed guest. Symbols/config: `-vnc '[2001:...]:3'`, audio none. Deps: IPv6 support. Integration: core VNC mapping regression reference. Risks: IPv6 string formatting/escaping. Study: baseline for many VNC option permutations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc.x86_64-latest.xml`
Purpose: normalized XML baseline for VNC over IPv6. Symbols/config: port 5903, listen attr and nested listen node, cirrus video primary. Deps: parser/normalizer. Integration: canonical output for generic VNC case. Risks: dual listen representation consistency. Study: compare with no-listen-attr fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-vnc.xml`
Purpose: source baseline VNC fixture. Symbols/config: same IPv6 graphics endpoint with simpler device specs. Deps: core VNC XML support. Integration: seed for baseline argv+latest checks. Risks: none significant. Study: use as starting point before testing specialized VNC options.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-missing-graphics.x86_64-latest.err`
Purpose: negative expected error when mdev `display='on'` has no graphics device. Symbols/config: explicit validation message. Deps: hostdev/graphics cross-validation logic. Integration: guards against invalid display passthrough configs. Risks: message text churn. Study: pair with corresponding invalid XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-missing-graphics.xml`
Purpose: invalid fixture: mdev with display on but no `<graphics>`. Symbols/config: `<hostdev ... type='mdev' display='on'>`. Deps: mediated device validation. Integration: triggers expected validation failure. Risks: intentionally invalid. Study: demonstrates requirement coupling between hostdev display and graphics frontend.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-ramfb-multiple.x86_64-latest.err`
Purpose: expected error for enabling `ramfb` on multiple vGPU mdevs. Symbols/config: “Only one vgpu device can have 'ramfb' enabled”. Deps: vgpu policy validator. Integration: negative test for resource constraint. Risks: strict constraint may change with QEMU capabilities. Study: verify uniqueness rule scope (per domain).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-ramfb-multiple.xml`
Purpose: invalid fixture with two mdev hostdevs both `display='on' ramfb='on'`. Symbols/config: dual vfio-pci mdev UUIDs + VNC + QXL video. Deps: mdev display policy checks. Integration: drives failure assertion above. Risks: none; intentional invalidity. Study: compare with valid one-on/one-off ramfb fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-ramfb.x86_64-latest.args`
Purpose: expected CLI for valid mdev display with single ramfb-enabled device. Symbols/config: `vfio-pci-nohotplug ... display:on ramfb:true` for first mdev; second with display on ramfb off. Deps: vfio mdev + VNC + QXL. Integration: validates mdev display/ramfb option mapping. Risks: nohotplug model specificity can vary. Study: inspect ramfb boolean translation semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-ramfb.x86_64-latest.xml`
Purpose: normalized XML for dual mdev display with single ramfb. Symbols/config: first hostdev `ramfb='on'`, second `ramfb='off'`, managed=no, explicit PCI slots. Deps: mdev/vfio display support. Integration: canonical expected output. Risks: slot/address collisions with video device. Study: note explicit QXL primary retained alongside mdev displays.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-ramfb.xml`
Purpose: source fixture for valid/invalid ramfb differentiation with two mdevs. Symbols/config: display on both; ramfb on/off split. Deps: mdev parser and validator. Integration: input for argv and normalized XML generation. Risks: if defaults change, managed flags may differ. Study: compare with multiple-ramfb error fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-egl-headless.x86_64-latest.args`
Purpose: expected CLI for mdev display passthrough with SPICE none-listen + egl-headless. Symbols/config: `-spice port=0`, `-display egl-headless`, vfio-pci mdev `display:on`. Deps: mdev/vfio + SPICE + EGL. Integration: validates compatible stack for headless accelerated display. Risks: capability matrix sensitive across QEMU builds. Study: contrast with SPICE OpenGL variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-egl-headless.x86_64-latest.xml`
Purpose: normalized XML for mdev display + SPICE + egl-headless. Symbols/config: two graphics elements, qxl primary, hostdev display on. Deps: multi-graphics and hostdev display validation. Integration: expected normalized structure. Risks: multiple graphics interplay can fail on unsupported OpenGL combos. Study: compare with invalid multiple-OpenGL test family.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-egl-headless.xml`
Purpose: source fixture for mdev display with SPICE + egl-headless. Symbols/config: sparse controllers, hostdev display on, qxl video. Deps: parser expands defaults and addresses. Integration: input for normalized XML/args. Risks: includes domain `id='1'` transient attr; should be ignored in config semantics. Study: check stripping/retention behavior for transient attrs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-opengl.x86_64-latest.args`
Purpose: expected CLI for mdev display with SPICE OpenGL rendernode path. Symbols/config: `-spice ... gl=on,rendernode=/dev/dri/foo`, vfio-pci mdev display on. Deps: SPICE GL + render node + mdev vfio. Integration: validates `<gl rendernode>` mapping with hostdev display. Risks: hardware/rendernode availability. Study: compare with egl-headless variant to see different GL plumbing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-opengl.x86_64-latest.xml`
Purpose: normalized XML for SPICE GL + mdev display. Symbols/config: `<graphics type='spice'><gl enable='yes' rendernode='/dev/dri/foo'/></graphics>`, hostdev display on. Deps: SPICE GL schema. Integration: expected output fixture. Risks: rendernode path hardcoded test value. Study: verify qxl remains primary alongside mdev display device.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-spice-opengl.xml`
Purpose: source fixture for mdev display with SPICE OpenGL settings. Symbols/config: `<gl enable='yes' rendernode='/dev/dri/foo'/>`, hostdev mdev display on. Deps: GL schema + mdev validation. Integration: input for mapping to CLI GL flags. Risks: transient domain id. Study: compare with normalized insertion of inputs/audio.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-vnc-egl-headless.x86_64-latest.args`
Purpose: expected CLI for mdev display with VNC autoport + egl-headless. Symbols/config: `-vnc 127.0.0.1:0` plus `-display egl-headless`. Deps: VNC + EGL + vfio mdev. Integration: validates non-SPICE graphics path for mdev display. Risks: potential OpenGL display limits depending on backend mix. Study: compare with VNC-only mdev display fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-vnc-egl-headless.x86_64-latest.xml`
Purpose: normalized XML for VNC + egl-headless with mdev display enabled. Symbols/config: two graphics entries, qxl primary, hostdev display on. Deps: mdev display validation with graphics present. Integration: canonical expected XML. Risks: duplicate-display complexity. Study: compare with missing-graphics negative fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-vnc-egl-headless.xml`
Purpose: source fixture for VNC + egl-headless + mdev display. Symbols/config: sparse `<graphics type='vnc'/>` + `<graphics type='egl-headless'/>`. Deps: normalization and defaults. Integration: input for args generation. Risks: transient domain id and sparse attrs obscure resulting endpoint. Study: see how autoport/listen become explicit in latest output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-vnc.x86_64-latest.args`
Purpose: expected CLI for mdev display with plain VNC. Symbols/config: `-vnc 127.0.0.1:0`, qxl-vga, vfio-pci mdev display on. Deps: vfio mdev and VNC. Integration: baseline mdev display functional case. Risks: autoport unpredictability in multi-domain environments. Study: compare with generic `hostdev-mdev-display` fixture (same behavior path).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-vnc.x86_64-latest.xml`
Purpose: normalized XML for VNC + mdev display case. Symbols/config: hostdev managed=no model vfio-pci `display='on'`, qxl primary, vnc autoport. Deps: mdev display + graphics. Integration: expected output for VNC-specific variant. Risks: overlapping display devices can confuse guest output routing. Study: compare with spice variants for backend-specific differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display-vnc.xml`
Purpose: source fixture for mdev display on VNC. Symbols/config: `<graphics type='vnc'/>`, hostdev mdev display on, qxl video. Deps: validation requiring graphics presence. Integration: input to produce normalized/argv outputs. Risks: sparse graphics config depends on defaults. Study: compare with missing-graphics error test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display.x86_64-latest.args`
Purpose: expected CLI for generic mdev display-enabled case. Symbols/config: VNC autoport, qxl-vga, vfio-pci mdev display on. Deps: vfio mdev. Integration: central positive-case regression for display attribute. Risks: same as VNC-specific variant; largely duplicate coverage. Study: identify why both fixtures exist (naming/legacy coverage).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display.x86_64-latest.xml`
Purpose: normalized XML positive case for mdev `display='on'`. Symbols/config: hostdev managed=no vfio-pci display on, VNC autoport, qxl primary. Deps: hostdev + graphics parser. Integration: expected output baseline. Risks: potential redundancy with `...display-vnc...`. Study: use as canonical for display attribute semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-display.xml`
Purpose: source fixture for basic mdev display-on configuration. Symbols/config: `<graphics type='vnc'/>`, mdev source uuid, qxl video. Deps: defaulting logic. Integration: input for baseline display-on tests. Risks: no explicit managed flag in input. Study: normalization sets managed='no'.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-duplicate.x86_64-latest.err`
Purpose: expected error on duplicate mdev hostdev assignment. Symbols/config: “Hostdev already exists in the domain configuration”. Deps: duplicate detection logic. Integration: negative validation regression. Risks: strict duplicate criteria must remain stable. Study: check source has same UUID twice with different guest addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-duplicate.xml`
Purpose: invalid fixture with same mdev UUID attached twice. Symbols/config: two hostdev entries identical source UUID, distinct PCI function. Deps: hostdev dedup validator. Integration: triggers duplicate-hostdev error path. Risks: none; intentional invalid. Study: confirms identity based on source device, not guest slot.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-invalid-target-address.x86_64-latest.err`
Purpose: expected error for unsupported guest address type on mdev hostdev. Symbols/config: complains about `address type 'drive'` with model vfio-pci. Deps: address-type validation matrix. Integration: negative parser/validator test. Risks: matrix changes may alter accepted types. Study: pair with invalid XML using drive address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-invalid-target-address.xml`
Purpose: invalid fixture assigning drive address to mdev hostdev. Symbols/config: `<address type='drive' .../>` under mdev hostdev. Deps: hostdev address validator. Integration: source for above error. Risks: none; intentional invalid. Study: useful for documenting allowed target address types (PCI/CCW etc).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-precreated.x86_64-latest.args`
Purpose: expected CLI for precreated mdev without graphics (`display off`) in headless guest. Symbols/config: `-display none`, vfio-pci `display":"off"`, no video device. Deps: mdev device already created in sysfs. Integration: verifies default display=off path. Risks: no console output if no alternative management path. Study: contrast with display-on fixtures requiring graphics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-precreated.x86_64-latest.xml`
Purpose: normalized XML for precreated mdev passthrough. Symbols/config: hostdev managed='no' display='off', no graphics/video, audio none. Deps: mdev sysfs path resolution. Integration: expected normalized output for headless hostdev case. Risks: user may misinterpret missing graphics as error. Study: observe explicit PCI address assignment auto-added.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-precreated.xml`
Purpose: source fixture for minimal precreated mdev attachment. Symbols/config: mdev hostdev only, no graphics. Deps: defaulting sets display off. Integration: input for headless mdev mapping. Risks: under-specified management/access path. Study: compare with latest to see auto-added audio/input/controller elements.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-src-address-invalid.x86_64-latest.err`
Purpose: expected parser error for mdev source address missing UUID attribute. Symbols/config: missing `uuid` in `<address>`. Deps: XML schema validation for mdev source. Integration: negative XML syntax regression. Risks: none. Study: clarifies mdev source uses UUID, not PCI tuple.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-mdev-src-address-invalid.xml`
Purpose: invalid source fixture using PCI-like address fields under mdev source. Symbols/config: `<address domain='...' bus='...' .../>` instead of uuid. Deps: schema validation. Integration: triggers missing-uuid error. Risks: none, intentional invalid. Study: good example of type-specific address schema.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address-device.x86_64-latest.args`
Purpose: expected CLI for PCI hostdev where source includes nonzero function `.5`. Symbols/config: `-device vfio-pci,host=0000:06:12.5`, guest slot 0x2. Deps: vfio-pci host assignment. Integration: tests source PCI address conversion formatting. Risks: device accessibility/ACS groups not represented in fixture. Study: compare with similar `hostdev-pci-address` fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address-device.x86_64-latest.xml`
Purpose: normalized XML for PCI hostdev passthrough plus ide disk and virtio balloon. Symbols/config: host source address includes function 0x5; managed yes. Deps: PCI hostdev path. Integration: expected canonical output. Risks: arch mismatch note (`os arch='i686'` with x86_64 emulator) is intentional test edge. Study: inspect normalization of missing model defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address-device.xml`
Purpose: source fixture for PCI hostdev address-device mapping. Symbols/config: bare hostdev source PCI tuple without guest address. Deps: auto-assignment of guest PCI slot. Integration: input for normalized address insertion and args generation. Risks: implicit placement may vary with device set. Study: compare with latest assigned slot.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address-unassigned.x86_64-latest.args`
Purpose: expected CLI when one multifunction member is marked unassigned and omitted from launch. Symbols/config: vfio devices for functions 0,2,3 emitted; function 1 omitted. Deps: hostdev address assignment logic respecting `type='unassigned'`. Integration: regression for partial-function passthrough groups. Risks: omission semantics could hide user mistakes. Study: compare XML containing four hostdevs vs args emitting three.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address-unassigned.x86_64-latest.xml`
Purpose: normalized XML preserving one hostdev with `<address type='unassigned'/>`. Symbols/config: four hostdev sources on same slot functions 0..3; only one unassigned. Deps: PCI placement allocator. Integration: expected XML for selective omission behavior. Risks: inconsistent grouping may affect guest driver expectations. Study: verify which function is skipped in args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address-unassigned.xml`
Purpose: source fixture for unassigned-hostdev address semantics. Symbols/config: one hostdev explicitly unassigned, others without target addresses. Deps: allocator and omission policy. Integration: input for normalization and argv suppression behavior. Risks: formatting irregular spaces in XML should not matter. Study: check target auto-allocation order.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address.x86_64-latest.args`
Purpose: expected CLI baseline for single PCI hostdev passthrough. Symbols/config: vfio host `0000:06:12.5`, headless display none, ide disk present. Deps: vfio-pci. Integration: core PCI hostdev argv mapping fixture. Risks: none specific. Study: baseline for device/address variants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address.x86_64-latest.xml`
Purpose: normalized XML baseline for single PCI hostdev. Symbols/config: managed yes, host source address, auto-assigned guest pci slot 0x2. Deps: parser + address allocator. Integration: canonical expected XML. Risks: architecture i686 with x86_64 emulator intentional edge. Study: compare with `...address-device...` minimal differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-address.xml`
Purpose: source baseline PCI hostdev fixture. Symbols/config: host source tuple only. Deps: default address assignment. Integration: seed for normalized/argv baseline. Risks: none major. Study: use as simplest PCI passthrough reference.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-display-ramfb.x86_64-latest.args`
Purpose: expected CLI for physical PCI display passthrough with ramfb on first device. Symbols/config: first device uses `vfio-pci-nohotplug display:on ramfb:true`; second `display:off`. Deps: vfio-pci display-capable devices, VNC frontend. Integration: validates display/ramfb mapping for PCI hostdev (not mdev). Risks: nohotplug requirement for ramfb path. Study: compare with mdev ramfb fixture semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-display-ramfb.x86_64-latest.xml`
Purpose: normalized XML for PCI hostdev display + ramfb case. Symbols/config: `<video><model type='none'/></video>`, first hostdev display on/ramfb on, second off/off. Deps: vfio display integration. Integration: expected XML for display passthrough without emulated GPU. Risks: guest console availability depends on passthrough GPU init. Study: note explicit disabling of emulated video model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-display-ramfb.xml`
Purpose: source fixture for PCI display/ramfb hostdev behavior. Symbols/config: two PCI hostdevs with display and ramfb attributes + `video model none`. Deps: hostdev display validator. Integration: input for CLI/normalized mapping tests. Risks: if no compatible host GPU, runtime fail (outside parser scope). Study: compare one-on/one-off policy with mdev variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-duplicate.x86_64-latest.err`
Purpose: expected duplicate-hostdev error for identical PCI source device attached twice. Symbols/config: standard duplicate message. Deps: hostdev duplicate detection. Integration: negative validation test. Risks: message text brittleness. Study: confirms identity key is source PCI address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-duplicate.xml`
Purpose: invalid fixture with same PCI source tuple in two hostdev entries. Symbols/config: both managed=yes, same domain/bus/slot/function. Deps: dedup validation logic. Integration: drives duplicate error path. Risks: none; intentional invalid. Study: compare to mdev/scsi duplicate tests for common logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-multifunction.x86_64-latest.args`
Purpose: expected CLI for many PCI hostdevs including multifunction siblings and mixed domains/buses. Symbols/config: seven `-device vfio-pci,host=...` entries sequentially assigned guest slots 0x2..0x8. Deps: PCI address allocator and vfio mapping. Integration: stress test for multi-device placement. Risks: slot exhaustion/collision in more complex topologies. Study: inspect order preservation from XML input.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-multifunction.x86_64-latest.xml`
Purpose: normalized XML for multi-hostdev PCI passthrough set. Symbols/config: seven hostdevs with explicit guest PCI addresses; virtio balloon at slot 0x9. Deps: allocator deterministic behavior. Integration: expected canonical output under heavy hostdev load. Risks: deterministic ordering dependence. Study: verify one-to-one mapping with argv device sequence.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-pci-multifunction.xml`
Purpose: source fixture for multi-hostdev PCI passthrough without guest addresses. Symbols/config: seven hostdev source tuples across devices/functions. Deps: auto-assignment logic. Integration: input to stress address allocation/normalization. Risks: potential nondeterminism if allocator changes. Study: key for regression protecting stable slot assignment.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-autogen-address.x86_64-latest.args`
Purpose: expected CLI for many SCSI hostdevs with autogen drive addresses across two virtio-scsi controllers. Symbols/config: repeated `scsi-generic` with channel/scsi-id/lun; spills from `scsi0` to `scsi1`. Deps: virtio-scsi controllers, sg devices. Integration: stress test of SCSI address auto-generation logic. Risks: LUN/target packing algorithm regressions. Study: map source units to generated target/lun tuples.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-autogen-address.x86_64-latest.xml`
Purpose: normalized XML showing computed drive addresses for 11 SCSI hostdevs. Symbols/config: controller0 units 0..6, controller1 units including preserved explicit unit 5 for one entry. Deps: SCSI address allocator. Integration: canonical output for autogen algorithm. Risks: algorithm changes will cascade many diffs. Study: important reference for packing rules and controller rollover.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-autogen-address.xml`
Purpose: source fixture for SCSI hostdev autogen-address behavior. Symbols/config: many hostdev scsi entries, mostly no target addresses except one explicit on controller 1/unit 5. Deps: allocator + existing-address preservation. Integration: input for stress regression. Risks: large fixture complexity may hide single-case failures. Study: verify explicit address is not rewritten.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-duplicate.x86_64-latest.err`
Purpose: expected duplicate error for identical SCSI hostdev source. Symbols/config: standard “Hostdev already exists”. Deps: duplicate detection across SCSI identifiers. Integration: negative validation. Risks: if uniqueness key changes (adapter+bus+target+unit). Study: compare with PCI/mdev duplicate fixtures.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-duplicate.xml`
Purpose: invalid fixture duplicating same scsi_host0 bus0 target0 unit0 twice. Symbols/config: two identical hostdev scsi entries. Deps: validator. Integration: triggers duplicate error. Risks: none; intentional invalid. Study: reinforces dedup consistency across hostdev types.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-large-unit.x86_64-latest.args`
Purpose: expected CLI for large encoded SCSI unit value transformed into target/lun. Symbols/config: unit `1074872354` maps to `scsi-id:4,lun:8`. Deps: encoding/decoding logic for unit field. Integration: regression for large-unit decomposition. Risks: integer overflow/endianness bugs. Study: crucial for backward compatibility with packed unit encoding.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-large-unit.x86_64-latest.xml`
Purpose: normalized XML preserving large source unit while using decomposed drive address target/lun. Symbols/config: source unit huge value; target=4 unit=8 in drive address. Deps: converter between legacy unit encoding and bus/target/lun. Integration: expected normalized representation. Risks: ambiguity of source unit semantics. Study: compare with shareable fixture using same decomposed address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-large-unit.xml`
Purpose: source fixture for large SCSI unit encoding test. Symbols/config: huge unit value plus explicit drive target/unit. Deps: parser numeric handling for large integers. Integration: input for conversion checks. Risks: numeric range handling across languages/architectures. Study: verify round-trip stability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-lsi.x86_64-latest.args`
Purpose: expected CLI for SCSI hostdevs on LSI logic controller with local sg + iSCSI backends and secrets. Symbols/config: `-device lsi`, multiple `scsi-generic` scsi-id assignments, `-blockdev iscsi`, secret objects for auth. Deps: lsi controller model, sg, iSCSI, secret management. Integration: complex storage passthrough mapping regression. Risks: secret handling and iSCSI URI/name normalization. Study: compare to virtio-scsi counterpart for id/address differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-lsi.x86_64-latest.xml`
Purpose: normalized XML for LSI SCSI hostdev mix. Symbols/config: controller model `lsilogic`; hostdevs include readonly, iSCSI names normalized with `/lun`, auth secret usage. Deps: storage hostdev schema + auth. Integration: canonical output for broad SCSI backend coverage. Risks: iSCSI name canonicalization differences. Study: inspect how bare target in source becomes `/0` in latest output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-lsi.xml`
Purpose: source fixture for LSI controller SCSI hostdev scenarios. Symbols/config: scsi controller default, local and iSCSI hostdevs, readonly + auth. Deps: parser and canonicalizer. Integration: input for complex normalization and argv. Risks: source iSCSI names inconsistent forms by design. Study: key fixture for canonical name normalization behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-shareable.x86_64-latest.args`
Purpose: expected CLI for shareable SCSI hostdev passthrough. Symbols/config: scsi-generic target/lun mapping similar to large-unit case. Deps: virtio-scsi + sg backend; shareable impacts libvirt policy more than CLI here. Integration: verifies `<shareable/>` accepted and preserved without CLI divergence. Risks: concurrent host access semantics outside CLI visibility. Study: compare with non-shareable large-unit fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-shareable.x86_64-latest.xml`
Purpose: normalized XML preserving `<shareable/>` on SCSI hostdev. Symbols/config: shareable tag, drive address target4/unit8. Deps: XML schema for shareable hostdevs. Integration: canonical output for shareable flag regression. Risks: actual safe sharing depends on storage stack, not XML alone. Study: ensure shareable survives round-trip unchanged.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-shareable.xml`
Purpose: source fixture for shareable SCSI hostdev. Symbols/config: `<shareable/>` present with explicit drive address. Deps: parser support for shareable element on hostdev scsi. Integration: input for normalization/argv check. Risks: misusing shareable can corrupt data. Study: compare CLI with non-shareable to confirm no arg delta.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-rawio-invalid.x86_64-latest.err`
Purpose: expected error for invalid `rawio` usage with vhost-protocol SCSI hostdev. Symbols/config: “rawio is only supported for scsi host device”. Deps: validator distinguishing vhost vs direct scsi host modes. Integration: negative validation path. Risks: wording could be slightly confusing since type is scsi_host but protocol vhost. Study: useful boundary-case semantics test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-rawio-invalid.xml`
Purpose: invalid fixture setting `rawio='yes'` on `<hostdev type='scsi_host'>` with `protocol='vhost'`. Symbols/config: vhost WWPN source. Deps: hostdev attribute policy validator. Integration: drives above error. Risks: none intentional invalid. Study: paired with `sgio-invalid` for similar attribute restriction.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-ccw.s390x-latest.args`
Purpose: expected CLI for s390x CCW vhost-scsi hostdev passthrough. Symbols/config: `vhost-scsi-ccw`, ccw devnos (`fe.0.0002`), virtio-scsi-ccw controller, qemu-system-s390x. Deps: s390x machine type, CCW bus, vhost-scsi support. Integration: architecture-specific mapping regression. Risks: devno conflicts and CCW addressing constraints. Study: compare with PCI vhost-scsi fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-ccw.s390x-latest.xml`
Purpose: normalized XML for s390x vhost-scsi hostdev on CCW bus. Symbols/config: hostdev source protocol vhost WWPN + ccw address; panic model s390. Deps: s390 device model support. Integration: canonical expected XML for CCW translation. Risks: machine-model coupling. Study: note auto-added PCI-root placeholder despite CCW-centric guest.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-ccw.xml`
Purpose: source fixture for s390x vhost-scsi hostdev without explicit hostdev address. Symbols/config: protocol vhost wwpn, disk/controller ccw addresses present. Deps: address auto-assignment on CCW. Integration: input for ccw devno allocation regression. Risks: sparse config may hide required defaults. Study: compare assigned devno in latest output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pci-boot-fail.x86_64-latest.err`
Purpose: expected error when trying to boot from vhost-scsi assigned hostdev. Symbols/config: explicit “booting ... not supported by vhost SCSI devices”. Deps: boot-order validator for hostdev subtype. Integration: negative functional constraint test. Risks: none. Study: clarifies boot-order support matrix.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pci-boot-fail.xml`
Purpose: invalid fixture sets `<boot order='1'/>` on vhost scsi_host hostdev. Symbols/config: protocol vhost wwpn on PCI machine. Deps: validator. Integration: source for unsupported boot-order failure. Risks: intentional invalid. Study: compare with valid vhost-scsi-pci fixture lacking boot element.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pci.x86_64-latest.args`
Purpose: expected CLI for valid vhost-scsi hostdev on PCI bus. Symbols/config: `-device vhost-scsi-pci,wwpn=...`, virtio-scsi controller coexists for other storage. Deps: vhostfd passed by libvirt, PCI topology. Integration: positive mapping regression for vhost scsi hostdev. Risks: vhostfd availability at runtime. Study: note hostdev consumes slot 0x2 while controller at 0x3.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pci.x86_64-latest.xml`
Purpose: normalized XML for PCI vhost-scsi hostdev. Symbols/config: hostdev type scsi_host managed=no with protocol vhost and explicit PCI address. Deps: vhost-scsi device support. Integration: expected canonical output. Risks: managed=no means lifecycle external to libvirt. Study: compare with pcie variant for root-port placement differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pci.xml`
Purpose: source fixture for PCI vhost-scsi hostdev mapping. Symbols/config: vhost wwpn source, no explicit hostdev guest address. Deps: auto-placement logic. Integration: input for normalized and args generation. Risks: placement changes across machine types. Study: baseline for vhost-scsi on legacy PCI machine.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pcie.x86_64-latest.args`
Purpose: expected CLI for vhost-scsi passthrough on q35/PCIe topology. Symbols/config: added pcie-root-port devices, hostdev attached on bus `pci.1`, watchdog and ICH9 global toggles. Deps: q35 machine and PCIe root-port modeling. Integration: regression for hostdev placement in PCIe environment. Risks: root-port numbering/chassis-port mapping drift. Study: compare with pci (pc) variant to learn bus model differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pcie.x86_64-latest.xml`
Purpose: normalized XML for q35 vhost-scsi hostdev with explicit root ports. Symbols/config: controllers index1/2 as pcie-root-port, hostdev on bus 0x01 slot0, watchdog itco reset. Deps: q35 chipset modeling. Integration: expected canonical XML for PCIe mapping. Risks: topology auto-generation sensitive to machine defaults. Study: inspect relationship between controller target port and CLI `port/chassis`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-scsi-pcie.xml`
Purpose: source fixture for minimal q35 vhost-scsi hostdev. Symbols/config: usb none, single vhost scsi_host hostdev, no explicit ports. Deps: auto-topology expansion for q35. Integration: input that yields root-port-rich normalized output. Risks: hidden complexity from machine defaults. Study: good case to understand implicit q35 wiring.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-sgio-invalid.x86_64-latest.err`
Purpose: expected error for invalid `sgio` usage on vhost protocol hostdev. Symbols/config: “sgio is only supported for scsi host device”. Deps: attribute validation by hostdev mode/protocol. Integration: negative test similar to rawio-invalid. Risks: message ambiguity similar to rawio case. Study: paired boundary test for sgio attribute policy.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-vhost-sgio-invalid.xml`
Purpose: invalid fixture with `sgio='filtered'` on vhost scsi_host hostdev. Symbols/config: protocol vhost wwpn plus forbidden sgio attr. Deps: validator. Integration: drives expected failure. Risks: none intentional invalid. Study: compare with valid direct scsi_host cases where sgio/rawio may be allowed.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-virtio-scsi.x86_64-latest.args`
Purpose: expected CLI for comprehensive virtio-scsi hostdev scenarios (local sg, readonly, unmanaged alias, iSCSI with auth/initiator). Symbols/config: many `scsi-generic` devices, multiple `-blockdev iscsi`, secret objects, mixed read-only flags. Deps: virtio-scsi, sg, iSCSI transport, secret handling. Integration: broad integration regression for scsi hostdev mapping. Risks: high complexity; small mapping bugs easy to miss. Study: compare each hostdev XML node to corresponding blockdev/device pair.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-virtio-scsi.x86_64-latest.xml`
Purpose: normalized XML for broad virtio-scsi hostdev matrix. Symbols/config: managed yes/no mix, readonly, alias preserved, iSCSI auth + initiator IQN, explicit drive addresses across targets/luns. Deps: full storage hostdev schema. Integration: canonical expected output for most feature-rich SCSI hostdev test. Risks: normalization of iSCSI names and auth secrets may drift. Study: cornerstone fixture for hostdev SCSI behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-scsi-virtio-scsi.xml`
Purpose: source fixture for comprehensive virtio-scsi hostdev mapping coverage. Symbols/config: same scenario with less normalized iSCSI names and fewer auto details. Deps: parser + canonicalizer + argv emitter. Integration: input for broad regression. Risks: fixture complexity can reduce readability. Study: use diff to understand canonicalization (e.g., iSCSI `/0` suffixing).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-subsys-mdev-vfio-ap-boot-fail.s390x-latest.err`
Purpose: expected error when boot order is set on vfio-ap mediated device. Symbols/config: explicit unsupported booting message for model vfio-ap. Deps: model-specific boot support validation. Integration: negative test for s390 crypto mdev semantics. Risks: none. Study: compare with successful vfio-ap fixture without boot order.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-subsys-mdev-vfio-ap-boot-fail.xml`
Purpose: invalid s390x fixture with vfio-ap mdev hostdev and `<boot order='1'/>`. Symbols/config: model `vfio-ap`, mdev UUID source. Deps: vfio-ap feature constraints. Integration: triggers expected boot-fail validation. Risks: intentional invalidity. Study: highlights difference from storage/network devices where boot order is legal.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-subsys-mdev-vfio-ap.s390x-latest.args`
Purpose: expected CLI for valid vfio-ap mediated device passthrough on s390x. Symbols/config: `-device vfio-ap,sysfsdev=/sys/bus/mdev/devices/...`, headless, virtio-balloon-ccw. Deps: qemu-system-s390x vfio-ap support. Integration: positive coverage for non-PCI mdev model. Risks: host kernel support dependency for vfio-ap. Study: contrast with vfio-pci mdev fixtures.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-subsys-mdev-vfio-ap.s390x-latest.xml`
Purpose: normalized XML for vfio-ap mdev on s390x. Symbols/config: hostdev model vfio-ap managed=no; no graphics; panic model s390 and ccw balloon. Deps: s390 machine defaults and vfio-ap schema. Integration: expected canonical output. Risks: minimal device set may be non-bootable without attached disk (test-only). Study: note implicit pci-root insertion even for s390 guest.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/hostdev-subsys-mdev-vfio-ap.xml`
Purpose: source fixture for basic vfio-ap mdev passthrough. Symbols/config: single hostdev mdev model vfio-ap with UUID source. Deps: mdev parser for non-vfio-pci model. Integration: input to generate normalized XML/args. Risks: sparse config intentionally minimal. Study: useful reference for vfio-ap model syntax.


