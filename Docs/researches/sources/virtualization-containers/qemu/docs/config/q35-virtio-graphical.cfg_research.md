# Research: sources/virtualization-containers/qemu/docs/config/q35-virtio-graphical.cfg

Source group: `group-036164-01e164b97c58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/config/ich9-ehci-uhci.cfg`
- **Purpose:** Minimal reusable USB topology snippet for x86/q35-style guests: one ICH9 EHCI controller with three UHCI companions in a single multifunction PCI slot (`1d.*`).
- **Important symbols/config:**  
  - `[device "ehci"] driver="ich9-usb-ehci1" addr="1d.7" multifunction="on"`  
  - Three UHCI functions at `1d.0/1d.1/1d.2`, each with `masterbus="ehci.0"` and staggered `firstport` (`0/2/4`).
- **Dependencies:** Requires QEMU device models `ich9-usb-ehci1` and `ich9-usb-uhci{1,2,3}`; expected use via `-readconfig`.
- **Integration role:** Meant to be included/replicated in larger machine configs; USB devices must target `bus=ehci.0`.
- **Risks:** PCI address conflicts if another config already uses slot `1d`; wrong `masterbus` name breaks companion wiring; forgetting `multifunction=on` can fail placement.
- **Study notes:** Good reference for how QEMU expresses classic EHCI+UHCI companion mapping and explicit USB port partitioning.

### `sources/virtualization-containers/qemu/docs/config/mach-virt-graphical.cfg`
- **Purpose:** Full `aarch64` `virt` machine profile for modern VirtIO-centric guests with graphical console.
- **Important symbols/config:**  
  - Machine core: `[machine] type="virt" gic-version="host"`, `[accel] accel="kvm"`, `[memory] size="1024"`.  
  - UEFI pflash split: read-only firmware code (`unit=0`) + writable per-guest vars (`unit=1`).  
  - Eight `pcie-root-port` functions at `1c.0..1c.7`.  
  - Storage: `virtio-scsi-pci` + `scsi-hd` (`bootindex=1`) + optional `scsi-cd` (`bootindex=2`).  
  - Net: `virtio-net-pci` on `user` netdev.  
  - Input/USB: `nec-usb-xhci` + `usb-kbd` + `usb-tablet`.  
  - Video: `virtio-gpu` (avoids legacy VGA path on arm64).
- **Dependencies:** Needs `qemu-system-aarch64`, KVM availability, AAVMF/EDK2 firmware files, disk/ISO files, and `-cpu host` supplied on CLI.
- **Integration role:** Baseline “explicit hardware” template with `-nodefaults`; demonstrates a scalable PCIe layout with room for hotplug.
- **Risks:** `CHANGE ME` paths are mandatory; missing/incorrect varstore handling can cause UEFI persistence issues; `user` networking limits inbound connectivity; 1 GiB RAM may be tight.
- **Study notes:** Strong example of clean separation between machine defaults and user-added topology in ARM virt environments.

### `sources/virtualization-containers/qemu/docs/config/mach-virt-serial.cfg`
- **Purpose:** Same ARM VirtIO platform intent as graphical variant, but optimized for serial-console operation.
- **Important symbols/config:**  
  - Same machine/firmware/root-port/storage/net blocks as graphical config.  
  - Usage expects `-display none -serial mon:stdio` to multiplex monitor + guest serial.
- **Dependencies:** Same as graphical variant plus terminal-based console workflow.
- **Integration role:** Headless/server-friendly starter profile; useful for automation and remote hosts without GUI.
- **Risks:** If guest OS not configured for serial console, boot may appear “silent”; same path and firmware pitfalls as graphical variant.
- **Study notes:** Diff vs graphical file is primarily I/O surface (CLI display/serial behavior), not virtual hardware fundamentals.

### `sources/virtualization-containers/qemu/docs/config/q35-emulated.cfg`
- **Purpose:** `x86_64` q35 profile emphasizing broadly emulated “physical-like” devices rather than VirtIO-first minimalism.
- **Important symbols/config:**  
  - Core: `[machine] type="q35"`, KVM, 1 GiB RAM.  
  - PCIe expansion via four `ioh3420` root ports; separate legacy bridge `i82801b11-bridge`.  
  - SATA-based disk/optical via implicit q35 AHCI (`ide-hd`/`ide-cd`).  
  - Two USB controller groups: each EHCI + three UHCIs (`1d.*` and `1a.*`).  
  - Net: `e1000`; Video: `VGA`; Audio: `ich9-intel-hda` + `hda-duplex` with configurable `[audiodev]`.
- **Dependencies:** `qemu-system-x86_64`; host audio backend must be set instead of `audiodev driver="none"` for sound output.
- **Integration role:** Compatibility-oriented reference topology (legacy-friendly PCI mix) for guests/drivers expecting conventional PC hardware.
- **Risks:** More emulation overhead than VirtIO; static PCI addresses can collide with added devices; leaving audio driver as `none` yields no sound; `CHANGE ME` media paths required.
- **Study notes:** Useful contrast file to understand q35 default core devices vs explicitly added “realistic” peripherals.

### `sources/virtualization-containers/qemu/docs/config/q35-virtio-graphical.cfg`
- **Purpose:** `x86_64` q35 graphical profile tuned for modern VirtIO performance while keeping GUI usability.
- **Important symbols/config:**  
  - Eight `pcie-root-port` functions for structured expansion/hotplug.  
  - Storage: `virtio-scsi-pci` + SCSI disk/cd.  
  - Net: `virtio-net-pci` on `user` backend.  
  - USB/input: `nec-usb-xhci` + `usb-tablet` (no explicit usb-kbd; relies on default PS/2 keyboard note).  
  - Video: `qxl-vga`; Audio: ICH9 HDA + duplex codec + configurable `[audiodev]`.
- **Dependencies:** `qemu-system-x86_64`, KVM, disk/ISO files, optional remote display setup (e.g., VNC), and non-`none` audio backend if needed.
- **Integration role:** Practical desktop-oriented VirtIO template balancing performance with compatibility/display tooling.
- **Risks:** `qxl-vga` is legacy-leaning compared to virtio-gpu paths; `user` net limits networking scenarios; audio disabled unless backend changed; fixed PCI layout constraints remain.
- **Study notes:** Shows how q35 VirtIO configs still include selective legacy PCI devices (video/audio) for guest UX/tooling.

### `sources/virtualization-containers/qemu/docs/config/q35-virtio-serial.cfg`
- **Purpose:** Headless/serial counterpart to q35 VirtIO graphical config.
- **Important symbols/config:**  
  - Same machine, PCIe root ports, VirtIO SCSI storage, and VirtIO net structure as graphical sibling.  
  - Intended CLI adds `-display none -serial mon:stdio`.
- **Dependencies:** `qemu-system-x86_64`, KVM, valid disk/ISO artifacts; guest serial console support.
- **Integration role:** Server/CI-friendly baseline for q35 + VirtIO without GUI/audio complexity.
- **Risks:** Missing serial-getty/console kernel args in guest can hinder interaction; path placeholders must be replaced; user-mode net limitations persist.
- **Study notes:** Minimal operational profile for reproducible, scriptable q35 guest bring-up with explicit topology under `-nodefaults`.

