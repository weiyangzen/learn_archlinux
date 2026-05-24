# Research: sources/virtualization-containers/containerd/contrib/aws/snapshotter_bench_readme.md

Source group: `group-028356-052ee1aa0d23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/contrib/aws/snapshotter_bench_cf.yml`

**Purpose**
- CloudFormation template to provision a single EC2 benchmark host for containerd snapshotter performance tests.
- Standardizes storage layout so overlay/native/device-mapper runs use comparable EBS characteristics.

**Important Symbols / Configuration**
- `AWSTemplateFormatVersion: "2010-09-09"`.
- Parameters:
  - `Key`, `SecurityGroups`, `InstanceType`, `AMI` (default Amazon Linux 2 AMI ID), `VolumesIOPS`, `VolumesSize`, `VolumeType`, `ContainerStorageSetup`.
- EC2 resource `Instance`:
  - `EbsOptimized: true`.
  - Root volume `/dev/xvda`: fixed `64 GiB`, `io1`, `1000 IOPS`.
  - Benchmark volumes `/dev/sdb`, `/dev/sdc`, `/dev/sdd`: same size/type/IOPS from parameters.
  - Thin-pool backing volume `/dev/sde`: same parameterized characteristics.
- `UserData` bootstrap:
  - Installs build deps (`gcc`, `git`, `btrfs-progs-devel`, `libseccomp-devel`) and `golang1.11`.
  - Downloads and installs `container-storage-setup`.
  - Formats/mounts `/dev/sdb`..`/dev/sdd` to `/mnt/disk1`..`/mnt/disk3`.
  - Sets group ownership/permissions (`wheel`, `2775`) on mountpoints.
  - Configures thin pool via `/etc/sysconfig/docker-storage-setup` with `DEVS=/dev/sde`, `VG=bench`, then runs `container-storage-setup`.

**Dependencies**
- AWS CloudFormation + EC2/EBS.
- Amazon Linux extras repo for Go 1.11.
- External tarball URL for `container-storage-setup`.
- LVM/device-mapper tooling implied by `container-storage-setup`.

**Integration Role**
- Infrastructure bootstrap companion to snapshot benchmark docs; prepares host disks and device-mapper thin pool expected by `snapshots/benchsuite` flags in README.

**Risks / Caveats**
- AMI default and Go 1.11 are legacy and may be outdated/unavailable.
- `VolumeType` allows `gp2/sc1/st1` while template always sets `Iops`; some EBS types do not use provisioned IOPS the same way.
- Device naming assumptions (`/dev/sdb` etc.) can vary on Nitro/NVMe-backed instances.
- Pulling installer from remote URL at boot introduces reproducibility/supply risk.
- Broad recursive `chmod/chgrp` on mountpoints may be too permissive for shared environments.
- Resource cost risk if stack not deleted.

**Study Notes**
- This file encodes benchmark reproducibility via symmetric storage provisioning.
- Thin-pool setup is central for device-mapper benchmark path and should align with `-dm.thinPoolDev` naming used later.

---

## FILE: `sources/virtualization-containers/containerd/contrib/aws/snapshotter_bench_readme.md`

**Purpose**
- Operational runbook for launching, using, and tearing down AWS-based snapshotter benchmarks.

**Important Symbols / Configuration**
- Runtime note: `DM_DISABLE_UDEV=1` workaround when udev is inaccessible (e.g., containerized runs).
- Stack creation command includes key parameters: `Key`, `SecurityGroups`, `VolumesSize`, `VolumesIOPS`.
- Instance discovery via `aws cloudformation describe-stack-resources` + `aws ec2 describe-instances`.
- Build/run flow:
  - Create `/mnt/disk{1,2,3}/data`.
  - Build containerd from source with `make`.
  - Run benchmark from `snapshots/benchsuite/`:
    - `-dm.thinPoolDev=bench-docker--pool`
    - `-dm.rootPath=/mnt/disk1/data`
    - `-overlay.rootPath=/mnt/disk2/data`
    - `-native.rootPath=/mnt/disk3/data`

**Dependencies**
- AWS CLI configured with permissions for CloudFormation/EC2.
- SSH access via EC2 keypair.
- Go toolchain and build dependencies on host.
- `dmsetup`/LVM behavior for device-mapper benchmarks.

**Integration Role**
- Human-facing procedure that consumes the CloudFormation template outputs and maps prepared disks/thin-pool into benchmark CLI flags.
- Bridges infra provisioning to containerd snapshot testsuite execution and result interpretation.

**Risks / Caveats**
- Template filename in command (`benchmark_aws.yml`) may not match actual file name here (`snapshotter_bench_cf.yml`), risking operator error.
- `go get`-based source retrieval is old workflow; may fail depending on modern Go/module behavior.
- Running benchmarks as `root` (`sudo su -`) can mask permission assumptions vs non-root environments.
- Ongoing AWS costs if teardown step is missed.

**Study Notes**
- The README confirms intended disk-role separation: dm/overlay/native each get distinct roots for cleaner performance comparison.
- Sample output demonstrates benchmark structure (`run`, `prepare`, `write`, `commit`) and expected metric types (`ns/op`, `MB/s`).

