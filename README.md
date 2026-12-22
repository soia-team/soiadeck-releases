# SoiaDeck Releases

`soia-team/soiadeck-releases` 是 **SoiaDeck** 桌面端（macOS arm64）与 CLI 的官方公开签名版本分发仓库。

本仓库**不包含业务源码与插件源码**，仅托管：
- **GitHub Releases 二进制产物**：签名后的桌面端 `.dmg` / `.zip`、CLI `.tar.gz`、`.sha256` 校验和、更新清单 `manifest.json` 及 Ed25519 分离签名 `.sig`；
- **`keys/`**：官方 Ed25519 公钥与发布通道信任说明（仅公开验证公钥，绝不含私钥）；
- **`tools/verify_repo.py`**：仓库卫生与防误提交门禁。

## 版本号规范（SemVer 2.0）

- **正式里程碑发版**：`X.Y.Z`、`X.Y.Z-alpha.N`、`X.Y.Z-rc.N`（严禁前导零与 `+` 构建元数据，Git tag 格式为 `v<版本>`，例如 `v0.0.1-alpha.1`）。
- **日常测试构建**：`<上个已发版本>.dev.<YYYYMMDD>.<序号>`（UTC 日期，例如 `0.0.1-alpha.0.dev.20261222.1`），按 SemVer 2.0 严格排在下个里程碑之前，不进入稳定通道（`desktop-stable`）。

## 自动更新通道

| 通道 | 清单地址形态 | 说明 |
|---|---|---|
| `stable` | `releases/download/desktop-stable/manifest.json`（配 `.sig`） | 正式稳定通道，仅接受正式发布公钥签名与严格校验清单 |
| `test` | 仅限测试构建显式配置通道 | 预览与测试验证，不污染稳定通道 |

## 本地校验

```bash
python3 tools/verify_repo.py
git diff --check
```

## 许可协议

本仓库元信息与校验工具采用 [Apache License 2.0](LICENSE)。
