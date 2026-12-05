#!/usr/bin/env bash
# 加密行情 API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Crypto Market Data API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh token_ranking
#   bash examples/curl.sh token_price coingecko:bitcoin  # coingecko:<币的 id> 或 链:合约地址 / coingecko:<id> or chain:contract
#   bash examples/curl.sh token_chart coingecko:ethereum
#   bash examples/curl.sh tokenomics ARB                 # 代币符号 / a token symbol
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <token_ranking|token_price|token_chart|tokenomics> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a token (coingecko:<id> or chain:contract) or a symbol" >&2; exit 2; }; }

case "$action" in
  token_ranking)             params="{}" ;;
  token_price | token_chart) need; params="{\"token\":\"$value\"}" ;;
  tokenomics)                need; params="{\"symbol\":\"$value\"}" ;;
  *) echo "unknown action: $action (use token_ranking, token_price, token_chart or tokenomics)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"crypto_market\",\"action\":\"$action\",\"params\":$params}"
echo
