# Keyvow 1.1 release candidate

## Version

- App Store version: **1.1**
- Build number: **2**
- Internal identifiers remain unchanged: `Held`, `com.held.groupbuy`, `com.held.groupbuy.ShareExtension`, and `held.pro`.
- The free three-active-order limit and the one-time Keyvow Pro unlock remain unchanged.

## App Store “What’s New” draft

Keyvow 1.1 adds six European interface languages: German, French, Spanish, Italian, Dutch, and European Portuguese. Dates, currencies, and percentages now follow your selected language, and the Share Extension uses the same preference.

This update also makes order editing safer and retrieval easier:

• Protects new orders and edited details from accidental dismissal.
• Requires an explicit choice before discarding unsaved changes or newly imported evidence.
• Appends OCR results to existing notes instead of replacing them.
• Searches products, specifications, tracking numbers, and carriers.
• Adds a partially shipped filter.

No account is required. Your order content remains local to your device unless you choose to export or share it.

## Release scope

- Main app localization catalog: 664 keys, each with English, Simplified Chinese, German, French, Spanish, Italian, Dutch, and European Portuguese entries.
- Share Extension localization catalog: 9 keys, each with the same eight languages.
- Six new `AppLanguage` cases with stable raw values, native display names, resource identifiers, and regional locales.
- Unit-test coverage for the six new language selections and stable fulfillment raw values.
- Xcode project `knownRegions` includes all six added languages.
- All eight project version settings use marketing version 1.1 and build 2.

## Translation quality boundary

The added European translations were produced with offline machine translation, followed by automated completeness/placeholder checks and manual correction of core commerce terminology, primary actions, Share Extension text, and flagged short-label layout risks. They have **not** undergone full native-speaker review. Before broad promotion in each market, review the corresponding screens on small and large devices and correct any remaining tone, truncation, or regional terminology issues.

## Required macOS release steps

This source candidate is not a signed IPA. On a Mac with the Apple Developer signing assets available:

1. Have the build-pipeline owner review the `project.pbxproj` changes because that file is assigned to the build owner in `AGENTS.md`.
2. Open `Held.xcodeproj` in the stable Xcode version used by the release workflow. Confirm that both app and Share Extension targets show version 1.1 and build 2.
3. Run the `Held` unit tests and the native UI tests on an iPhone simulator. Check every new language on a small iPhone and a large iPhone/iPad, especially Settings, editing dialogs, Pro purchase, export, and Share Extension screens.
4. Test upgrade behavior from the installed 1.0 build. Verify saved orders, selected language, pending shared intake, reminders, files, backup/restore, and StoreKit entitlement restoration.
5. Archive with the existing App Store release configuration. Keep both bundle identifiers, the App Group, and `held.pro` unchanged.
6. Export with Apple Distribution signing and separate App Store provisioning profiles for the app and Share Extension. Inspect both embedded signatures.
7. Upload the exported IPA to TestFlight. Wait for processing, install it on physical devices, and repeat sharing, OCR/camera, notifications, file import/export, purchase/restore, and upgrade checks.
8. Create or select App Store Connect version 1.1, attach the processed build 2, paste the “What’s New” text, update screenshots if desired, and submit only after the account holder completes the required declarations and review.

## Verification boundary for this handoff

The accompanying v8 verifier checks source structure, JSON parsing, language/key completeness, printf placeholders, locale mappings, project metadata, test presence, whitespace, and archive/patch integrity in the delivery environment. It does not claim an Xcode compilation, simulator or physical-device run, signature inspection, TestFlight processing, App Store Connect upload, or Apple review approval.
