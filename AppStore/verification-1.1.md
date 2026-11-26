# Keyvow 1.1 源码发布核查

核查日期：2026-11-27。

## 已通过静态检查

- 5 个 plist 可解析：主 App 与分享扩展的 entitlements、隐私清单及扩展 Info.plist。
- 9 个 JSON 可解析：本地化目录、StoreKit 配置和 asset contents。
- 8 处 `MARKETING_VERSION` 均为 1.1，8 处 `CURRENT_PROJECT_VERSION` 均为 2。
- 主 App、分享扩展、App Group、内购 ID 和发布描述文件名称符合发布约定。
- 主 App 664 个本地化键、分享扩展 9 个键，均包含 en、zh-Hans、de、fr、es、it、nl、pt-PT 的非空 translated 条目。
- App 图标为 1024×1024、RGB、无 Alpha；SHA-256 与工程记录一致，PNG 与 Base64 分片重建结果一致。
- 发布工作流包含 XCTest、Release Archive、App Store Connect IPA 导出、主 App 与分享扩展签名校验，以及可选 TestFlight 上传。
- 英文支持和隐私政策网址可访问，内容与本地存储、设备端 OCR、可选通知和 StoreKit 购买的基本行为一致。

## 本次补齐

- 新增 `AppStore/release-setup.md`，修复 `INSTALL.md` 中引用但不存在的发布设置文档。
- 新增双语发布文案、关键词、更新说明、审核说明和隐私填写依据。

## 未在本机验证

当前主机为 Windows，没有 macOS、Xcode 或 iOS Simulator。因此本次未执行 Xcode 编译、XCTest、UI 测试、Archive、签名、IPA 导出、TestFlight 上传或真机测试，也未声称 Apple 审核通过。

仓库 README 记录过 GitHub Actions Build #20 的 13 项 XCTest 通过结果；这是项目随附的历史记录，不是本次重新运行的结果，也不能替代当前候选包的发布验证。
