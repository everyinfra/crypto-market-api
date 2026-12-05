"""加密行情 API 示例（Crypto Market Data API in Python）。

  python main.py ranking --out ranking.csv                # 市值排行 / ranking
  python main.py price coingecko:bitcoin --out price.csv  # 当前价格 / price
  python main.py chart coingecko:ethereum --out chart.csv # 历史价格 / price history
  python main.py unlocks ARB --out unlocks.csv            # 解锁时间表 / unlocks
"""
import argparse

from everyinfra import fetch, report

CATEGORYS = ["ai", "ai_agents", "base_eco", "defi", "depin", "gaming", "l1", "l2", "lst", "meme", "rwa", "sol_eco", "stablecoin"]
SORTS = ["change_24h", "market_cap", "volume_24h"]
PERIODS = ["12h", "15m", "1d", "1h", "1w", "4h", "5m"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("ranking", help="代币市值排行 / token ranking")
    r.add_argument("--category", choices=CATEGORYS, help="只看一个类别 / one category")
    r.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    pr = sub.add_parser("price", help="代币当前价格 / current price")
    pr.add_argument("token")
    c = sub.add_parser("chart", help="代币历史价格 / price history")
    c.add_argument("token")
    c.add_argument("--period", choices=PERIODS, help="两个价格点的间隔 / interval")
    u = sub.add_parser("unlocks", help="代币解锁时间表 / unlock schedule")
    u.add_argument("symbol")
    for x in (r, pr, c, u):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "ranking":
        params = {**({"category": a.category} if a.category else {}), **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("token_ranking", params)
    elif a.cmd == "price":
        rows, charged = fetch("token_price", {"token": a.token})
    elif a.cmd == "chart":
        params = {"token": a.token, **({"period": a.period} if a.period else {})}
        rows, charged = fetch("token_chart", params)
    else:
        rows, charged = fetch("tokenomics", {"symbol": a.symbol})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
