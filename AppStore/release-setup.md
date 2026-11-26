# Keyvow 1.1 App Store 发布设置

本文件对应源码内已有的 **Keyvow App Store release** 工作流。它可以完成 XCTest、Release Archive、Apple Distribution IPA 导出、主 App 与分享扩展签名校验，并可选择上传 TestFlight。

> 当前源码包不包含证书、描述文件、API 密钥或已签名 IPA。不要把密码、私钥、`.p12`、`.p8` 或 `.mobileprovision` 文件提交到仓库或发送到聊天中。

## 一、保持不变的标识

| 项目 | 值 |
|---|---|
| Xcode project / scheme | `Held.xcodeproj` / `Held` |
| App Store 版本 / Build | `1.1` / `2` |
| 主 App Bundle ID | `com.held.groupbuy` |
| Share Extension Bundle ID | `com.held.groupbuy.ShareExtension` |
| App Group | `group.com.held.groupbuy` |
| 内购产品 ID | `held.pro` |
| 主 App 描述文件名 | `Held AppStore` |
| Share Extension 描述文件名 | `Held Share AppStore` |

这些是既有持久化数据和发布标识，不要为了把内部名称 `Held` 改成 `Keyvow` 而更换。

## 二、Apple Developer 与 App Store Connect 准备

1. 使用已加入 Apple Developer Program 的账号，确认 Team ID。工作流默认值为 `FLVKJ8ZLZV`，只有确认它属于当前发布团队时才使用。
2. 在 Apple Developer 后台创建或确认两个 App ID，并为二者启用同一个 App Group：`group.com.held.groupbuy`。
3. 创建 Apple Distribution 证书。
4. 分别创建 App Store 类型的描述文件，名称必须与本页表格完全一致，并关联正确的 App ID、证书和 App Group。
5. 在 App Store Connect 创建 App，选择主 Bundle ID `com.held.groupbuy`。若这是 1.1 更新，则使用现有 App 记录并创建 1.1 版本。
6. 创建非消耗型内购 **Keyvow Pro**，产品 ID 必须为 `held.pro`，填写价格、各语言显示名称与描述，并按 App Store Connect 要求提供内购审核截图。免费版最多三个进行中订单；Pro 解锁不限数量，备份、导出、恢复和既有订单访问不收费。
7. 创建 App Store Connect API 密钥，并记录 Key ID、Issuer ID 和 `.p8` 内容。权限只需覆盖构建上传所需范围，由账号持有人按团队权限策略确定。

## 三、在 GitHub 私有仓库配置 Secrets

将本目录的**内容**上传到私有仓库根目录，使 `Held.xcodeproj` 与 `.github` 位于同一级。然后在 **Settings → Secrets and variables → Actions** 新建以下 Repository secrets：

| Secret | 内容 |
|---|---|
| `IOS_DISTRIBUTION_CERTIFICATE_BASE64` | Apple Distribution `.p12` 文件的 Base64 |
| `IOS_DISTRIBUTION_CERTIFICATE_PASSWORD` | 导出 `.p12` 时设置的密码 |
| `IOS_APP_STORE_PROVISIONING_PROFILE_BASE64` | `Held AppStore.mobileprovision` 的 Base64 |
| `IOS_SHARE_APP_STORE_PROVISIONING_PROFILE_BASE64` | `Held Share AppStore.mobileprovision` 的 Base64 |
| `APP_STORE_CONNECT_API_KEY_ID` | App Store Connect API Key ID |
| `APP_STORE_CONNECT_API_ISSUER_ID` | App Store Connect API Issuer ID |
| `APP_STORE_CONNECT_API_KEY_P8` | `.p8` 文件的完整文本，包括 BEGIN/END 行 |

仅生成 IPA 而不上传时，最后三个 API Secrets 可以不配置；其余签名 Secrets 必须配置。

在 Mac 上可用以下命令生成 Base64：

```bash
base64 -i Apple-Distribution.p12 | pbcopy
base64 -i "Held AppStore.mobileprovision" | pbcopy
base64 -i "Held Share AppStore.mobileprovision" | pbcopy
```

Windows PowerShell 可用：

```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes("Apple-Distribution.p12")) | Set-Clipboard
```

## 四、生成并上传

1. 打开仓库 **Actions → Keyvow App Store release → Run workflow**。
2. 输入确认过的 Team ID。
3. 第一次建议将 `upload_testflight` 设为 `false`。成功后下载 `keyvow-app-store-release-candidate`，其中包含 `Keyvow.ipa`、测试日志和 Archive 日志。
4. 需要直接上传 TestFlight 时，将 `upload_testflight` 设为 `true`。工作流只有在测试、Archive、导出和双签名校验全部成功后才会调用上传步骤。
5. 在 App Store Connect → TestFlight 等待构建处理完成，处理出口合规与测试信息，然后在真机安装测试。
6. 最终提交 App Store 时，在 App Store Connect 的 1.1 版本中选择已处理的 Build 2，填写发布资料、隐私声明、年龄分级、审核联系信息与内购资料，再手动提交审核。

工作流上传到 TestFlight不等于已提交 App Store 审核，也不代表 Apple 已批准。

## 五、真机发布前检查

- 从 1.0 升级后，订单、语言、分享收件箱、提醒、附件、备份恢复与 Pro 权益均保留。
- 主 App 与 Share Extension 能共享 HTTPS 链接和纯文本。
- 相机、文档扫描、OCR 确认、照片与文件导入正常。
- 本地通知、CSV/JSON/ZIP/PDF 导出、合并与替换恢复正常。
- 免费三个进行中订单限制、Pro 购买、恢复与已验证权益正常。
- 检查八种语言在小屏 iPhone、大屏 iPhone 和 iPad 上的截断与布局。
- 使用 `KeyvowScreenshots` scheme 或 `ios-screenshots.yml` 生成原生截图，并按 App Store Connect 当前要求的尺寸上传。
- 更新公开支持页中“仅 System / English / 简体中文”的旧描述，使其与 1.1 的八种语言一致。
- 按当前产品填写隐私与年龄分级；若功能、SDK 或数据行为变化，必须重新核查。

## 六、Mac 本地替代路径

也可在配置好同一证书与两个描述文件的 Mac 上打开 `Held.xcodeproj`，选择 **Held → Any iOS Device → Product → Archive**，然后用 **Distribute App → App Store Connect → Export/Upload** 完成发布。不要上传 Simulator `.app`、开发签名 IPA 或仅主 App 已签名的旧开发包。
