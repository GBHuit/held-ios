import Foundation

/// The single place in code that defines what the free version allows.
/// The value must match `money-rules.json` at the repository root;
/// `scripts/check_money_rules.py` enforces that before anything merges.
enum FreeTier {
    static let activeOrderLimit = 30

    static func canSaveActiveOrder(isProUnlocked: Bool, activeOrderCount: Int) -> Bool {
        isProUnlocked || activeOrderCount < activeOrderLimit
    }
}
