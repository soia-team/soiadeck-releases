<div align="center">

# SoiaDeck Releases

**SoiaDeck 桌面端与 CLI 官方公开签名版本分发仓库**

仅托管不可篡改的签名安装包、更新清单与公开验证公钥；零业务源码，开箱支持匿名下载与自动更新

[English](README.en.md) · 中文

<p align="center">
  <img alt="platform" src="https://img.shields.io/badge/platform-macOS%20arm64-blue">
  <img alt="signing" src="https://img.shields.io/badge/signing-Ed25519%20Offline-brightgreen">
  <img alt="license" src="https://img.shields.io/github/license/soia-team/soiadeck-releases?color=blue">
</p>

</div>

---

## 本仓内容

本仓库不包含应用源码与插件源码，仅提供：
- **GitHub Releases 二进制产物**：签名后的桌面端 `.dmg` / `.zip`、CLI `.tar.gz`、`.sha256` 校验和、`manifest.json` 及 Ed25519 分离签名 `.sig`；
- **`keys/`**：官方 Ed25519 公开验证密钥与通道说明（仅公钥，绝不含私钥）；
- **`tools/verify_repo.py`**：仓库卫生与防误提交门禁。

## 版本号规范（SemVer 2.0）

- **正式里程碑版本**：`X.Y.Z`、`X.Y.Z-alpha.N`、`X.Y.Z-rc.N`（禁止前导零与 `+` 元数据，tag 为 `v<版本>`，如 `v0.0.1-alpha.1`）。
- **日常测试构建**：`<上个已发版本>.dev.<YYYYMMDD>.<序号>`（UTC 日期，如 `0.0.1-alpha.0.dev.20261222.1`），按 SemVer 2.0 严格排在下个里程碑之前，不进入稳定通道（`desktop-stable`）。

## 自动更新通道

| 通道 | 清单地址形态 | 说明 |
|---|---|---|
| `stable` | `releases/download/desktop-stable/manifest.json`（配 `.sig`） | 稳定通道，仅接受正式发布公钥签名与严格校验清单 |
| `test` | 仅测试构建显式配置的通道 | 预览与测试验证，不污染稳定通道 |

## 本地校验

```bash
python3 tools/verify_repo.py
git diff --check
```

## 许可协议

采用 [Apache License 2.0](LICENSE)。
