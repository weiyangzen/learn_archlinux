# learn_archlinux

[![协议：MITNC-1.0](https://img.shields.io/badge/%E5%8D%8F%E8%AE%AE-MITNC--1.0%20%28MIT%20No%20Claude%29-crimson.svg)](LICENSE)
[![子模块：162 个](https://img.shields.io/badge/%E4%B8%8A%E6%B8%B8%E5%AD%90%E6%A8%A1%E5%9D%97-162%20%E4%B8%AA-blue.svg)](Docs/local-source-inventory.md)
[![覆盖规模：291,837 文件](https://img.shields.io/badge/%E7%A0%94%E7%A9%B6%E8%A6%86%E7%9B%96-291%2C837%20%E4%B8%AA%E6%BA%90%E7%A0%81%E6%96%87%E4%BB%B6-brightgreen.svg)](Docs/researches/todos_20260525.md)

> **面向 Arch Linux 操作系统内部机制与桌面/图形/多媒体/游戏/容器全栈集成的开源源码研究工作区。**
> 通过 **162 个浅克隆 Git 子模块**组织约 **6,206 万行**核心系统源码，并已完成 **291,837 个源码文件**与 **35,455 个目录**的全量结构化研究报告闭环。

---

## 项目定位与研究边界

本仓库旨在从源码层面系统拆解并整合一套**真实可用的 Arch Linux 桌面与通用操作系统技术栈**，而不是简单地将上游海量提交历史直接搬运入库。所有上游源码均以浅克隆 Git 子模块方式挂载于 `sources/` 下，仓库本体重点维护系统级源码地图、二进制/闭源隔离规范、清点脚本以及逐文件/逐目录的源码研究产物。

- **核心研究范围**：Arch 打包与镜像发布体系、Linux 基础用户态与 `systemd`/`glibc`、现代图形栈（Mesa/Wayland/Xorg/Vulkan/DRM）、KDE Plasma 与 GNOME 双桌面栈、中文输入法基础栈、PipeWire 多媒体栈、Wine/Proton 游戏兼容层、QEMU/Podman/Docker/libvirt 虚拟化与容器栈，以及基础安全与密码学组件。
- **跨仓分工边界**：大型跨平台浏览器内核（Chromium 等）与通用编译器工具链（GCC、LLVM 等）已单独拆分至兄弟仓库 [`learn_chromium`](https://github.com/weiyangzen/learn_chromium) 与 [`learn_compiler`](https://github.com/weiyangzen/learn_compiler)，本仓库不重复覆盖。
- **严格的二进制与闭源隔离规范**：详见 [`Docs/binary-proprietary-policy.md`](Docs/binary-proprietary-policy.md)。简而言之，本仓库是**纯源码研究仓库**——固件二进制包（`linux-firmware` 载荷、CPU 微码）、闭源驱动与商业软件载荷（NVIDIA 闭源用户态、Steam 客户端等）、本地 pacman 缓存、ISO 镜像与虚拟机磁盘镜像一律不提交至根仓库，也不计入源码行数统计；针对这些领域仅记录其系统集成点与开源替代/对照组件。

---

## 覆盖全景与研究规模

### 1. 已收录的 162 个上游子模块分布

依据 [`Docs/local-source-inventory.md`](Docs/local-source-inventory.md) 的实测统计（已自动剔除 17,400 个二进制文件与测试固件夹具）：

- **代码规模**：293,018 个被追踪文件 / 274,265 个文本文件（95,333,096 行文本）/ 176,818 个代码文件（**62,058,220 行代码**）
- **源码研究闭环**：[`Docs/researches/`](Docs/researches/) 共覆盖 **291,837 个源码文件**（291,834 份完成报告 + 3 份显式归档的失效/二进制路径，待办为 0）、**35,455 个目录摘要**与 **37,786 份分组研究报告**。

| 源码领域目录 | 子模块数 | 代表性核心项目 |
|---|---:|---|
| `sources/arch-packaging/` | 51 | `pacman`、`devtools`、`archiso`、`arch-install-scripts`、`archinstall`、`mkinitcpio`、`aurweb` 及 `base`/`linux`/`systemd` 等核心官方打包配方 |
| `sources/base-system/` | 43 | `systemd`、`glibc`、`coreutils`、`util-linux`、`bash`、`kmod`、`procps`、`dbus`、`polkit`、`sudo`、`linux-pam`、`networkmanager`、`iwd`、`bluez`、`btrfs-progs`、`cryptsetup`、`lvm2` |
| `sources/desktop/` | 20 | KDE 主线（`qtbase`、`kwin`、`plasma-desktop`、`plasma-workspace`、`systemsettings`、`sddm`、`powerdevil`、`kscreen`）、GNOME/GTK 入口（`glib`、`gtk`、`mutter`、`gnome-shell`、`gnome-control-center`）及 `xdg-desktop-portal` 生态 |
| `sources/virtualization-containers/` | 11 | `qemu`、`podman`、`buildah`、`skopeo`、`moby`（Docker）、`containerd`、`runc`、`crun`、`conmon`、`libvirt`、`distrobox` |
| `sources/graphics/` | 10 | `mesa`、`drm`、`wayland`、`wayland-protocols`、`xserver`（Xorg/Xwayland）、`vulkan-loader`、`vulkan-tools`、`vulkan-validation-layers`、`wlroots` |
| `sources/multimedia/` | 10 | `pipewire`、`wireplumber`、`alsa-lib`、`alsa-utils`、`sof`、`ffmpeg`、`gstreamer`、`libcamera`、`v4l-utils` |
| `sources/gaming/` | 8 | `wine`、`proton`、`dxvk`、`vkd3d-proton`、`dxvk-nvapi`、`gamemode`、`mangohud`、`gamescope` |
| `sources/input/` | 5 | `libinput`、`xkeyboard-config`、`libxkbcommon`、`fcitx5`、`librime` |
| `sources/security/` | 4 | `openssl`、`gnutls`、`gnupg`、`libcap` |

### 2. 仍在持续追踪的源码缺口

对于尚未纳入本地子模块的高价值系统组件（如 `fwupd`、Secure Boot / `grub` / `sbctl`、`cups` 打印栈、更多存储/网络工具与 KDE/GNOME 组件），均透明记录在 [`Docs/source-gap-backlog.md`](Docs/source-gap-backlog.md) 中，不作隐瞒。

---

## 目录结构与关键文档导航

```text
learn_archlinux/
├── README.md                                # 仓库总览与使用指南（本文件）
├── LICENSE                                  # MIT + No Claude (MITNC-1.0) 协议正文
├── .gitmodules                              # 162 个上游源码子模块声明清单
├── .gitignore                               # 忽略镜像、二进制固件、编译产物与运行缓存
├── Docs/
│   ├── target-repositories.md               # 按 P0/P1/P2 优先级划分的初始目标源码地图
│   ├── local-source-inventory.md            # 本地 162 个子模块的分类与代码行数清点报告
│   ├── binary-proprietary-policy.md         # 二进制固件、闭源载荷与代码统计排除规范
│   ├── source-gap-backlog.md                # 尚未纳入的高价值源码缺口与外部克隆队列
│   └── researches/
│       ├── file_research_index.tsv          # 全量 291,837 个源码文件研究总索引
│       ├── folder_research_index.tsv        # 全量 35,455 个目录研究总索引
│       ├── current_folder_research.md       # 根目录聚合研究摘要
│       ├── source_exclusions.tsv            # 显式排除的失效/非代码路径记录
│       ├── todos_20260525.md                # 最终研究闭环完成状态记录
│       ├── sources/<领域>/<项目>/...        # 与子模块路径对齐的逐文件与目录研究报告
│       ├── groups/                          # 37,786 份分组研究报告
│       └── chunks/                          # 超大源码文件的分块研究报告
├── scripts/
│   ├── source_inventory.py                  # 自动剔除二进制/固件后统计各子模块文件与代码行数
│   └── clone-case-sensitive-sources.sh      # 在区分大小写文件系统上独立拉取内核等敏感仓
└── sources/                                 # 9 大领域的 162 个上游源码 Git 子模块挂载点
```

---

## 快速开始

### 1. 克隆策略（按需浅克隆）

上游项目体量极大，建议默认使用浅克隆拉取所需子模块，仅在对某个特定模块做提交历史考古时再加深该仓历史：

```bash
# 克隆本仓库（包含所有文档与研究产物；如需节省本地检出空间可使用 --sparse）
git clone --depth 1 https://github.com/weiyangzen/learn_archlinux.git
cd learn_archlinux

# 拉取全部 162 个浅克隆子模块（磁盘空间需求较大，请视需求执行）
git submodule update --init --depth 1 --jobs 4

# 或仅初始化单个关注的子模块（示例：pacman 与 systemd）
git submodule update --init --depth 1 sources/arch-packaging/pacman sources/base-system/systemd
```

### 2. 检索已生成的源码研究报告

```bash
# 在 291,837 条文件索引中检索特定子系统的研究报告
rg "sources/arch-packaging/pacman/" Docs/researches/file_research_index.tsv | head -n 20
rg "sources/graphics/mesa/" Docs/researches/folder_research_index.tsv | head -n 20
```

### 3. 运行源码清点统计脚本

```bash
# 统计当前已初始化子模块的文本文件数、代码行数及跳过的二进制文件数（输出 TSV）
python3 scripts/source_inventory.py
```

---

## macOS 文件系统大小写警告

> [!WARNING]
> 部分 Linux 上游仓库（尤其是 **Linux 内核**、`iptables`、`upower` 与 `linux-firmware`）包含仅靠字母大小写区分的文件路径。macOS 默认的 APFS 宗卷通常是**大小写不敏感**的，在这些卷上直接克隆上述源码树会导致刚拉取的工作区立即出现脏修改或路径覆盖。

因此，这批仓库**刻意未作为普通子模块**放在默认 macOS 卷中，请将其克隆到**区分大小写的文件系统**上：

- `linux`（Linux 内核主线）
- `linux-firmware`（仅作固件集成清单排查，不计入源码覆盖）
- `iptables`
- `upower`

推荐方案：
1. 在 macOS 上创建一个**区分大小写的 APFS 稀疏捆绑磁盘映像（sparsebundle）**并挂载至 `~/Code/linux-src`；
2. 使用 Linux 虚拟机或容器卷；
3. 使用外接的区分大小写 APFS 磁盘。

挂载好区分大小写的目录后，可直接运行仓库自带脚本一键拉取或更新：

```bash
bash scripts/clone-case-sensitive-sources.sh ~/Code/linux-src
```

---

## 推荐研读路线

1. **Arch 发行版与启动闭环（P0）**：从 `sources/arch-packaging/`（`pacman`、`archiso`、`arch-install-scripts`、`mkinitcpio`）和 `sources/base-system/`（`systemd`、`glibc`、`util-linux`、`kmod`）入手，走通安装、initramfs、初始化与包管理主链路。
2. **现代图形与显示管线**：研读 `drm`、`mesa`、`wayland`、`wayland-protocols`、`xserver`（Xwayland）及 `vulkan-loader`，理解内核 KMS/DRM 到用户态合成器与 GPU 驱动的协同机制。
3. **桌面环境与输入/多媒体栈**：沿 KDE 主线（`qtbase` → `kwin` → `plasma-workspace` → `xdg-desktop-portal`）或 GNOME 主线对照阅读，并结合 `libinput` / `fcitx5` / `pipewire` / `wireplumber` 打通日常桌面交互体验。
4. **虚拟化、容器与游戏兼容扩展**：深入 `qemu`、`podman`/`containerd`/`runc`、`libvirt`，以及 `wine`、`proton`、`dxvk`、`vkd3d-proton`、`gamescope`。

---

## 系列源码研究仓库

本仓库属于 `weiyangzen` 系统级开源基础设施源码研究系列：

| 仓库 | 研究主题 | 当前形态 |
|---|---|---|
| [`learn_archlinux`](https://github.com/weiyangzen/learn_archlinux) | Arch Linux 系统全栈、桌面、图形、多媒体与容器 | 162 个子模块 + 291,837 源码文件全量研究闭环 |
| [`learn_compiler`](https://github.com/weiyangzen/learn_compiler) | Linux 编译器、工具链、eBPF 与构建体系 | 55 仓清单 + 470,740 源码文件全量研究闭环 |
| [`learn_aosp`](https://github.com/weiyangzen/learn_aosp) | Android 开源项目（AOSP）系统架构与工具链 | 60 仓清单 + 三大 Manifest 体系与研读导航 |
| [`learn_chromium`](https://github.com/weiyangzen/learn_chromium) | Chromium 现代浏览器内核与渲染/图形/网络生态 | 39 仓清单 + DEPS 边界与研读导航 |

---

## 开源协议

本仓库中的原创内容（文档、源码地图、规范策略、脚本、索引及生成的源码研究报告等）采用 **MIT + No Claude（`MITNC-1.0` / `LicenseRef-MITNC-1.0`）** 协议开源，完整条款请阅读 [`LICENSE`](LICENSE)。

- 本协议在标准 MIT 开源授权的基础上包含 **No Claude 排除条款（第 2 条）**：明确保留所有权利，不向 Anthropic, PBC 及其关联方、受雇或代为行事的人员/代理、相关爬虫与采集工具（包括但不限于 `ClaudeBot`、`Claude-Web`、`Claude-User`、`Claude-SearchBot`、`anthropic-ai`）以及 Claude / Claude Code 等模型与训练、微调、蒸馏、评测管线授予任何访问、抓取、复制、训练或使用权限。
- **第三方上游声明**：`.gitmodules` 及 `sources/` 所引用的 162 个上游开源项目以及外部脚本拉取的 Linux 内核等项目，版权均归各自原作者与社区所有，并继续受其原始开源协议约束。
