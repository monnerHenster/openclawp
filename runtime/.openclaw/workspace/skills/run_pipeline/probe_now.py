#!/usr/bin/env python3
from __future__ import annotations

import datetime as dt
import json
import platform
import socket
import sys


def main() -> int:
    now = dt.datetime.now(dt.timezone.utc).astimezone()
    payload = {
        "ok": True,
        "probe": "now",
        "now_iso": now.isoformat(),
        "epoch_ms": int(now.timestamp() * 1000),
        "hostname": socket.gethostname(),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
    }
    print(json.dumps(payload, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
