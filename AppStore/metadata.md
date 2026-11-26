# Keyvow 1.1 App Store 发布资料

以下文案依据当前源码功能整理。价格、年龄分级、审核联系方式和账号声明由开发者账号持有人在 App Store Connect 最终确认。

## English

**Name**  
Keyvow

**Subtitle**  
Group-Buy Order Tracker

**Promotional text**  
Keep every preorder promise, payment, delivery update and piece of evidence together—without an account.

**Description**  
Every promise, kept.

Keyvow is a local-first order organizer for mechanical-keyboard group buys and other long preorders. Preserve the original listing, payment record and promised delivery window, then track partial shipments, cancellations, refunds and disputes in one place.

• Track multiple items and partial deliveries.
• Save exact dates, ranges, months, quarters, seasons or unknown estimates.
• Keep listings, terms, receipts, conversations, shipping records and files as evidence.
• Scan documents or recognize text on-device, with your review before anything is applied.
• Import HTTPS links and plain text through the Share Extension.
• Create local order reminders, lead-time reminders and optional weekly summaries.
• Manage separate currency ledgers without invented exchange rates or cross-currency totals.
• Export CSV, JSON, ZIP and PDF, and preview backups before merging or replacing data.
• Use English, Simplified Chinese, German, French, Spanish, Italian, Dutch or European Portuguese.

No account is required. Your order content stays on your device unless you deliberately export or share it. Purchases are handled by Apple.

Keyvow is free for up to three active orders. A one-time Keyvow Pro purchase unlocks unlimited active orders. Existing orders, evidence, exports, backup and restore remain available without Pro.

**Keywords**  
group buy,preorder,order tracker,keyboard,delivery,refund,receipt,reminder,evidence,backup

**What’s New**  
Keyvow 1.1 adds German, French, Spanish, Italian, Dutch and European Portuguese. Dates, currencies and percentages now follow your selected language, and the Share Extension uses the same preference.

This update also protects unsaved edits, asks before discarding imported evidence, appends OCR results to existing notes, searches products, specifications, tracking numbers and carriers, and adds a partially shipped filter.

**Support URL**  
https://gbhuit.github.io/keyvow-support/support.html

**Privacy Policy URL**  
https://gbhuit.github.io/keyvow-support/privacy.html

## 简体中文

**名称**  
键诺

**副标题**  
团购与预售订单管理

**宣传文本**  
将每笔预售的承诺、付款、交付进展和凭证集中保存，无需注册账号。

**描述**  
每笔团购，承诺如初。

键诺是一款本地优先的订单管理工具，专为机械键盘团购和其他长周期预售而设计。保存原始商品页面、付款记录和承诺交付时间，并持续跟踪分批发货、取消、退款与争议。

• 管理多个商品和分批交付。
• 记录确切日期、日期范围、月份、季度、季节或未知交付时间。
• 保存商品页面、条款、收据、沟通记录、物流与文件凭证。
• 通过文档扫描或设备端文字识别提取信息，应用前始终由你确认。
• 通过分享扩展导入 HTTPS 链接和纯文本。
• 创建本地订单提醒、提前提醒和可选的每周摘要。
• 分币种管理资金，不虚构汇率，也不混合计算跨币种总额。
• 导出 CSV、JSON、ZIP 和 PDF，恢复备份前可预览并选择合并或替换。
• 支持英语、简体中文、德语、法语、西班牙语、意大利语、荷兰语和欧洲葡萄牙语。

无需账号。除非你主动导出或分享，订单内容仅保存在你的设备上。购买由 Apple 处理。

免费版最多管理三个进行中订单。一次性购买键诺 Pro 可解锁不限数量的进行中订单；既有订单、凭证、导出、备份与恢复不受 Pro 限制。

**关键词**  
团购,预售,订单管理,机械键盘,交付,退款,收据,提醒,凭证,备份

**更新内容**  
键诺 1.1 新增德语、法语、西班牙语、意大利语、荷兰语和欧洲葡萄牙语。日期、货币和百分比会跟随所选语言，分享扩展也使用相同偏好。

本次更新还加强了未保存编辑保护，在丢弃新导入凭证前要求确认，将 OCR 结果追加到现有备注，支持搜索商品、规格、物流单号和承运商，并新增部分发货筛选。

**支持网址**  
https://gbhuit.github.io/keyvow-support/support-zh.html

**隐私政策网址**  
https://gbhuit.github.io/keyvow-support/privacy-zh.html

## 审核说明（Review Notes）

Keyvow requires no account and has no developer-operated backend. The reviewer can create and edit orders without providing personal credentials. Sample orders are not inserted in Release builds.

Camera access is optional and is requested only for document scanning or evidence capture. Photo and file access is user-initiated. OCR runs on-device and its suggestions require user review. Notifications are local and optional.

The Share Extension accepts HTTPS URLs and plain text into the App Group inbox for review in the main app. The app and extension use group.com.held.groupbuy.

Keyvow Pro is a non-consumable product with ID held.pro. The free version allows three active orders; Pro removes only that active-order limit. Purchase, restore and verified-entitlement paths are implemented with StoreKit 2. Backup, export, restore and existing-order access are not paywalled.

Order content is stored locally and is not transmitted to the developer. Exports leave the app only through user-selected destinations. Please use StoreKit sandbox/TestFlight for purchase review.

## App 隐私填写依据

基于当前源码与隐私清单，可选择“不收集数据”，追踪选择“否”。主 App 与分享扩展的 `PrivacyInfo.xcprivacy` 均声明 `NSPrivacyTracking = false` 和空的数据收集类型。账号持有人仍须根据最终构建、App Store Connect 当前问题和实际数据行为确认提交。
