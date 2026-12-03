#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 https://example.com/health"
    exit 2
fi

URL="$1"

if [[ ! "$URL" =~ ^https?:// ]]; then
    echo "Error: URL must use http:// or https://"
    exit 2
fi

echo "Checking endpoint: $URL"

HTTP_CODE="$(
    curl --silent --show-error \
         --output /dev/null \
         --write-out '%{http_code}' \
         --connect-timeout 5 \
         --max-time 15 \
         "$URL"
)" || {
    echo "FAIL: Connection or HTTP request failed."
    exit 1
}

echo "HTTP status: $HTTP_CODE"

if [[ "$HTTP_CODE" =~ ^2[0-9][0-9]$ ]]; then
    echo "PASS: Endpoint returned a successful HTTP status."
else
    echo "FAIL: Endpoint did not return a 2xx status."
    exit 1
fi
