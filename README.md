<div align="center">

# SoiaDeck Releases

**只放签名安装包与更新清单，把二进制分发和业务源码彻底解耦**

SoiaDeck 桌面端（macOS arm64）与 CLI 官方公开分发仓库；零业务源码、零私钥，开箱支持匿名下载、离线验签与原子自动更新

[English](README.en.md) · 中文

<p align="center">
  <img alt="platform" src="https://img.shields.io/badge/platform-macOS%20arm64-blue">
  <img alt="signing" src="https://img.shields.io/badge/signing-Ed25519%20Offline-brightgreen">
  <img alt="semver" src="https://img.shields.io/badge/versioning-SemVer%202.0-purple">
  <img alt="license" src="https://img.shields.io/github/license/soia-team/soiadeck-releases?color=blue">
</p>

</div>

---

## 它解决什么

桌面应用发版如果直接挂在源码仓或插件仓，会带来三个问题：Git 历史膨胀、未开源期间无法支持客户端匿名自动更新、以及桌面包与外置插件产物混杂。本仓作为**纯公开分发仓库**，让所有客户端与 CLI 通过固定通道拉取签名清单，完成离线公钥验签、校验和核对、原子替换与失败自动回滚。

```mermaid
flowchart LR
    BUILD["SoiaDeck 构建产线\n生成 DMG / ZIP / CLI 包"] --> SIGN["离线 Ed25519 签名\n私钥永不入库、不上云"]
    SIGN --> REL["soiadeck-releases\nGitHub Releases + manifest.json + .sig"]
    REL --> DESK["SoiaDeck 桌面端\n自动检查 · 验签 · 原子替换 · 回滚"]
    REL --> CLI["sode CLI\nsode app update check / install"]
```

## 本仓包含什么

| 资产 / 路径 | 说明 | 存放位置 |
|---|---|---|
| 桌面端与 CLI 安装包 | 签名后的 `.dmg`、`.zip`、`sode` CLI `.tar.gz` 与 `.sha256` 校验文件 | GitHub Releases（严禁入 Git 历史） |
| 更新清单与分离签名 | `manifest.json` 与对应 Ed25519 分离签名 `manifest.json.sig` | GitHub Releases（通道标签如 `desktop-stable`） |
| [`keys/`](keys/README.md) | 官方 Ed25519 公开验证密钥、Key ID、通道绑定与撤回状态（仅公钥） | Git 仓库跟踪 |
| [`tools/verify_repo.py`](tools/verify_repo.py) | 仓库卫生与安全边界门禁（防二进制/私钥/本机路径误提交） | Git 仓库跟踪 |

## 不负责什么

- **不含应用源码**：桌面端、守护进程、CLI 与前端源码位于 `soia-team/soiadeck`。
- **不含官方插件**：官方外置插件源码与市场索引位于 [`soia-team/soiadeck-plugins`](https://github.com/soia-team/soiadeck-plugins)，绝不与桌面包混放。
- **不存任何私钥**：Ed25519 签名私钥仅离线保管，不进 Git、不进 CI Secrets、不进日志。
- **不存研发治理资产**：任务书、原型与内部复盘不在本仓。

## 版本号规范（SemVer 2.0）

| 发布类型 | 版本格式 | 示例 | 是否进入 `desktop-stable` |
|---|---|---|---|
| 正式版 / 预发布里程碑 | `X.Y.Z` / `X.Y.Z-alpha.N` / `X.Y.Z-rc.N` | `0.0.1-alpha.1` → `0.0.1-rc.1` → `0.0.1` | 正式里程碑按通道策略发布 |
| 日常高频测试构建 | `<上个已发版本>.dev.<YYYYMMDD>.<序号>`（UTC） | `0.0.1-alpha.0.dev.20261222.1` | **否**（仅测试通道，严格排在下一个里程碑之前） |

- 禁止前导零（如 `0.0.001`）与 `+` 构建元数据，确保 Electron / npm / PyPI / 自动更新器比较规则完全一致。
- 已发布的版本标签与清单**不可篡改、不可静默覆写**；发现缺陷一律发布更高版本或撤回条目。

## 目录结构

```text
soiadeck-releases/
├── README.md                  # 中文总览（本文件）
├── README.en.md               # 英文总览
├── AGENTS.md                  # 仓库级协作边界与门禁入口
├── LICENSE                    # Apache-2.0 许可协议
├── keys/
│   └── README.md              # 公开验证密钥说明与轮换约定
├── tools/
│   └── verify_repo.py         # 仓库卫生与防误提交门禁
├── .agents/rules/             # 导出规则副本（勿手改）
├── .claude/rules/             # 导出规则副本（勿手改）
└── .github/workflows/ci.yml   # PR / Push 自动门禁
```

## 快速开始与本地校验

提交 PR 前必须独立运行并确保退出码为 `0`：

```bash
python3 tools/verify_repo.py
git diff --check
```

## SoiaDeck 生态仓库

| 仓库 | 定位 | 许可协议 |
|---|---|---|
| `soia-team/soiadeck` | 核心守护进程、桌面端、CLI 与内置作业台 | Apache-2.0 |
| **`soia-team/soiadeck-releases`**（本仓） | 官方签名安装包与自动更新通道 | Apache-2.0 |
| [`soia-team/soiadeck-plugins`](https://github.com/soia-team/soiadeck-plugins) | 官方外置插件源码与市场索引 | Apache-2.0 / MIT |
| `soia-team/soiadeck-relay` | 独立 E2EE 零明文中继服务 | Apache-2.0 |
| `soia-team/soiadeck-mobile` | 跨端移动伴侣应用（iOS / Android / Web） | Apache-2.0 |

## 许可协议

采用 [Apache License 2.0](LICENSE)。
