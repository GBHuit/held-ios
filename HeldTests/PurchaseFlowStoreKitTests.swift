import XCTest
import StoreKit
import StoreKitTest
import SwiftData
@testable import Held

/// Runs the real purchase path against the repository's StoreKit test
/// configuration. Unit tests are hosted in the app, so the test session
/// applies to the same process that runs PurchaseService.
@MainActor
final class PurchaseFlowStoreKitTests: XCTestCase {
    private func storeKitConfigurationURL() -> URL? {
        let repoRoot = URL(fileURLWithPath: #filePath)
            .deletingLastPathComponent()
            .deletingLastPathComponent()
        let candidates = [
            repoRoot.appendingPathComponent("Keyvow.storekit"),
            repoRoot.appendingPathComponent("Held/Keyvow.storekit"),
        ]
        if let found = candidates.first(where: { FileManager.default.fileExists(atPath: $0.path) }) {
            return found
        }
        return Bundle.main.url(forResource: "Keyvow", withExtension: "storekit")
    }

    private func makeSession() throws -> SKTestSession {
        let url = try XCTUnwrap(
            storeKitConfigurationURL(),
            "找不到 StoreKit 测试配置 Keyvow.storekit | Keyvow.storekit test configuration not found"
        )
        let session = try SKTestSession(contentsOf: url)
        session.resetToDefaultState()
        session.disableDialogs = true
        session.clearTransactions()
        return session
    }

    func testProductLoadsAsLifetimePurchaseAt1999() async throws {
        let session = try makeSession()
        defer { session.clearTransactions() }

        let products = try await Product.products(for: ["held.pro"])
        let product = try XCTUnwrap(products.first, "取不到 held.pro 商品 | held.pro could not be loaded")
        XCTAssertEqual(product.id, "held.pro")
        XCTAssertEqual(product.type, .nonConsumable, "held.pro 必须是买断（非消耗型）| held.pro must be non-consumable")
        XCTAssertEqual(product.price, Decimal(string: "19.99"), "held.pro 的价格必须是 19.99 | held.pro must cost 19.99")
    }

    func testPurchaseUnlocksProAndClearingTransactionsLocksAgain() async throws {
        let session = try makeSession()
        defer { session.clearTransactions() }

        let container = try ModelContainer(
            for: AppSettings.self,
            configurations: ModelConfiguration(isStoredInMemoryOnly: true)
        )
        let settings = AppSettings()
        container.mainContext.insert(settings)

        let service = PurchaseService()
        // A purchase that waits on a real App Store sign-in never returns; give it
        // 60 seconds so the check fails with a message instead of hanging the job.
        let outcome: Bool? = await withCheckedContinuation { continuation in
            let gate = ResumeOnce(continuation)
            Task { @MainActor in gate.resume(await service.purchase(settings: settings)) }
            Task {
                try? await Task.sleep(nanoseconds: 60_000_000_000)
                gate.resume(nil)
            }
        }
        let purchased = try XCTUnwrap(
            outcome,
            "购买 60 秒没有返回（StoreKit 测试配置可能没有生效，购买走到了真实 App Store）| Purchase did not return within 60 s (StoreKit test configuration likely not in effect)"
        )
        XCTAssertTrue(purchased, "购买没有成功：\(service.errorMessage ?? service.statusMessage ?? "") | Purchase did not succeed")
        XCTAssertTrue(service.isPro, "购买后应当是 Pro | Must be Pro after purchase")
        XCTAssertTrue(settings.proUnlocked, "购买后设置里应当记为已解锁 | Settings must record the unlock after purchase")

        session.clearTransactions()
        await service.refreshEntitlements()
        XCTAssertFalse(service.isPro, "交易清空后不应再是 Pro | Must not be Pro after transactions are cleared")
    }
}

/// Resumes a continuation exactly once, whichever side finishes first.
private final class ResumeOnce: @unchecked Sendable {
    private let lock = NSLock()
    private var continuation: CheckedContinuation<Bool?, Never>?

    init(_ continuation: CheckedContinuation<Bool?, Never>) {
        self.continuation = continuation
    }

    func resume(_ value: Bool?) {
        lock.lock()
        let pending = continuation
        continuation = nil
        lock.unlock()
        pending?.resume(returning: value)
    }
}
