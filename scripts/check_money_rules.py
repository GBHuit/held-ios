#!/usr/bin/env python3
"""Check that the money path in code matches money-rules.json.

Run from the repository root:  python3 scripts/check_money_rules.py
Standard library only, no network. Exit 0 when everything matches, 1 otherwise.
Each mismatch prints one line: Chinese first, then English.
"""
import json
import os
import re
import sys

RULES_FILE = "money-rules.json"
PURCHASE_SERVICE = "Held/Services/PurchaseService.swift"
FREE_TIER = "Held/Models/FreeTier.swift"
SOURCE_DIR = "Held"
XCSTRINGS = "Held/Localizable.xcstrings"

problems = []
checked = 0


def rel(path):
    return path.replace(os.sep, "/")


def fail(zh, en):
    problems.append(f"不一致：{zh} | Mismatch: {en}")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def check(ok, zh, en):
    global checked
    checked += 1
    if not ok:
        fail(zh, en)


def main():
    global checked
    try:
        rules = json.loads(read(RULES_FILE))
    except (OSError, ValueError) as e:
        print(f"不一致：读不到收钱规则表 {RULES_FILE}（{e}）| Mismatch: cannot read {RULES_FILE} ({e})")
        return 1
    pid = rules["product_id"]
    ptype = rules["product_type"]
    price = str(rules["display_price_usd"])
    limit = int(rules["free_active_order_limit"])

    # a. product ID in PurchaseService
    src = read(PURCHASE_SERVICE)
    m = re.search(r'static\s+let\s+lifetimeProductID\s*=\s*"([^"]*)"', src)
    found = m.group(1) if m else None
    check(found == pid,
          f"代码里的内购商品编号是 {found}，收钱规则表 {RULES_FILE} 写的是 {pid}（{PURCHASE_SERVICE}）",
          f"product ID in code is {found}, {RULES_FILE} says {pid} ({PURCHASE_SERVICE})")

    # b. every .storekit file
    storekits = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("build", "DerivedData")]
        storekits += [rel(os.path.relpath(os.path.join(root, f))) for f in files if f.endswith(".storekit")]
    storekits.sort()
    check(bool(storekits),
          "仓库里一份 .storekit 测试配置都没找到",
          "no .storekit test configuration found in the repository")
    for path in storekits:
        try:
            data = json.loads(read(path))
        except ValueError as e:
            check(False, f"{path} 不是合法的 JSON（{e}）", f"{path} is not valid JSON ({e})")
            continue
        matches = [p for p in data.get("products", []) if p.get("productID") == pid]
        for group in data.get("subscriptionGroups", []):
            matches += [p for p in group.get("subscriptions", []) if p.get("productID") == pid]
        check(len(matches) == 1,
              f"{path} 里商品 {pid} 出现了 {len(matches)} 次，应当恰好 1 次",
              f"{path} has {len(matches)} products with ID {pid}, expected exactly 1")
        if len(matches) != 1:
            continue
        p = matches[0]
        check(p.get("type") == ptype,
              f"{path} 里 {pid} 的类型是 {p.get('type')}，收钱规则表写的是 {ptype}",
              f"{path}: {pid} type is {p.get('type')}, {RULES_FILE} says {ptype}")
        check(str(p.get("displayPrice")) == price,
              f"{path} 里 {pid} 的价格是 {p.get('displayPrice')}，收钱规则表写的是 {price}",
              f"{path}: {pid} price is {p.get('displayPrice')}, {RULES_FILE} says {price}")

    # c. free limit constant
    m = re.search(r"static\s+let\s+activeOrderLimit\s*=\s*(\d+)", read(FREE_TIER)) if os.path.exists(FREE_TIER) else None
    found = int(m.group(1)) if m else None
    check(found == limit,
          f"代码里的免费额度是 {found}，收钱规则表 {RULES_FILE} 写的是 {limit}（{FREE_TIER}）",
          f"free active-order limit in code is {found}, {RULES_FILE} says {limit} ({FREE_TIER})")

    # d. no hard-coded limit comparisons outside FreeTier.swift
    # e. "up to N active orders" in Swift UI text
    hardcoded = [
        re.compile(r"activeCount\s*[<>]=?\s*\d+"),
        re.compile(r"filter\(\\\.isActive\)\.count\s*[<>]=?\s*\d+"),
    ]
    ui_text = re.compile(r"up to (\d+) active orders")
    for root, dirs, files in os.walk(SOURCE_DIR):
        for f in sorted(files):
            if not f.endswith(".swift"):
                continue
            path = rel(os.path.join(root, f))
            for n, line in enumerate(read(path).splitlines(), 1):
                if path != FREE_TIER:
                    for pat in hardcoded:
                        hit = pat.search(line)
                        if hit:
                            check(False,
                                  f"{path}:{n} 绕过 FreeTier 直接把进行中订单数和数字比较（{hit.group(0)}），请改为调用 FreeTier.canSaveActiveOrder",
                                  f"{path}:{n} compares the active-order count with a literal ({hit.group(0)}); use FreeTier.canSaveActiveOrder")
                for hit in ui_text.finditer(line):
                    check(int(hit.group(1)) == limit,
                          f"{path}:{n} 界面文案写着最多 {hit.group(1)} 个进行中订单，收钱规则表写的是 {limit}",
                          f"{path}:{n} UI text says up to {hit.group(1)} active orders, {RULES_FILE} says {limit}")
    checked += 1  # the scan for hard-coded comparisons counts as one rule

    # e. Localizable.xcstrings: English and Simplified Chinese
    zh_pat = re.compile(r"最多\S{0,3}?\s*(\d+)\s*[个笔]进行中订单")
    strings = json.loads(read(XCSTRINGS)).get("strings", {})
    for key, entry in strings.items():
        if not ui_text.search(key):
            continue
        locs = entry.get("localizations", {})
        en = locs.get("en", {}).get("stringUnit", {}).get("value", key)
        for hit in ui_text.finditer(en):
            check(int(hit.group(1)) == limit,
                  f"{XCSTRINGS} 英文文案写着最多 {hit.group(1)} 个进行中订单，收钱规则表写的是 {limit}：「{en[:50]}」",
                  f"{XCSTRINGS} English text says up to {hit.group(1)} active orders, {RULES_FILE} says {limit}: \"{en[:50]}\"")
        zh = locs.get("zh-Hans", {}).get("stringUnit", {}).get("value")
        if zh is None:
            continue
        zh_hits = zh_pat.findall(zh)
        check(bool(zh_hits),
              f"{XCSTRINGS} 中文译文里找不到“最多 N 个进行中订单”的说法，无法核对：「{zh[:40]}」",
              f"{XCSTRINGS} Chinese text has no recognisable limit to check: \"{key[:50]}\"")
        for n in zh_hits:
            check(int(n) == limit,
                  f"{XCSTRINGS} 中文文案写着最多 {n} 个进行中订单，收钱规则表写的是 {limit}：「{zh[:40]}」",
                  f"{XCSTRINGS} Chinese text says up to {n} active orders, {RULES_FILE} says {limit}")

    if problems:
        for line in problems:
            print(line)
        print(f"共 {len(problems)} 处不一致，合并前必须改好 | {len(problems)} mismatch(es); fix before merging")
        return 1
    print(f"收钱规则 {checked} 项全部一致 | All {checked} money-rule checks match")
    return 0


if __name__ == "__main__":
    sys.exit(main())
