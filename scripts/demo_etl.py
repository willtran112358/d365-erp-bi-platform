"""Generate sample D365 telemetry and partner KPI aggregates."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.etl.telemetry_ingest import (
    aggregate_partner_kpis,
    read_telemetry_ndjson,
    write_staging_batch,
)

RAW = ROOT / "data" / "raw" / "telemetry_sample.ndjson"


def main() -> None:
    RAW.parent.mkdir(parents=True, exist_ok=True)
    events = [
        {
            "tenantId": "vn-retail-01",
            "module": "SalesOrder",
            "event": "PostInvoice",
            "durationMs": 420,
            "success": True,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
        {
            "tenantId": "vn-mfg-02",
            "module": "Inventory",
            "event": "TransferOrder",
            "durationMs": 890,
            "success": False,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    ]
    with RAW.open("w", encoding="utf-8") as f:
        for e in events:
            f.write(json.dumps(e) + "\n")

    parsed = list(read_telemetry_ndjson(RAW))
    kpi = aggregate_partner_kpis(parsed)
    out = write_staging_batch(kpi, ROOT / "data" / "staging")
    print(kpi.to_string(index=False))
    print(f"Wrote staging file: {out.name}")


if __name__ == "__main__":
    main()
