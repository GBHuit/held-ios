import XCTest
@testable import Held

/// Guards the free limit and the product ID. The numbers are written as
/// literals on purpose: if someone changes only `FreeTier.activeOrderLimit`,
/// these tests fail and the change cannot merge silently.
final class MoneyPathTests: XCTestCase {
    func testFreeUserCanSaveWithZeroOneOrTwoActiveOrders() {
        for count in [0, 1, 2] {
            XCTAssertTrue(
                FreeTier.canSaveActiveOrder(isProUnlocked: false, activeOrderCount: count),
                "免费用户已有 \(count) 个进行中订单时应当还能再存 | A free user with \(count) active orders must be able to save another"
            )
        }
    }

    func testFreeUserCannotSaveWithThreeActiveOrders() {
        XCTAssertFalse(
            FreeTier.canSaveActiveOrder(isProUnlocked: false, activeOrderCount: 3),
            "免费用户已有 3 个进行中订单时不应再能存第 4 个（免费额度是 3）| A free user with 3 active orders must not be able to save a 4th (free limit is 3)"
        )
    }

    func testFreeUserCannotSaveWithFourActiveOrders() {
        XCTAssertFalse(
            FreeTier.canSaveActiveOrder(isProUnlocked: false, activeOrderCount: 4),
            "免费用户已有 4 个进行中订单时不应再能存 | A free user with 4 active orders must not be able to save another"
        )
    }

    func testUnlockedUserCanAlwaysSave() {
        for count in [3, 999] {
            XCTAssertTrue(
                FreeTier.canSaveActiveOrder(isProUnlocked: true, activeOrderCount: count),
                "已解锁用户已有 \(count) 个进行中订单时应当还能再存 | An unlocked user with \(count) active orders must be able to save another"
            )
        }
    }

    func testLifetimeProductIDIsHeldPro() {
        XCTAssertEqual(
            PurchaseService.lifetimeProductID, "held.pro",
            "内购商品编号必须是 held.pro | The in-app product ID must be held.pro"
        )
    }
}
