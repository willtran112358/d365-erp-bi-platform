"""Simulate D365 cloud telemetry → staging for partner insights (2017-era pattern)."""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterator

import pandas as pd


@dataclass
class TelemetryEvent:
    tenant_id: str
    environment: str
    module_name: str
    event_name: str
    duration_ms: int
    success: bool
    event_time: datetime


def read_telemetry_ndjson(path: Path) -> Iterator[TelemetryEvent]:
    with path.open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            yield TelemetryEvent(
                tenant_id=row["tenantId"],
                environment=row.get("environment", "PROD"),
                module_name=row["module"],
                event_name=row["event"],
                duration_ms=int(row.get("durationMs", 0)),
                success=bool(row.get("success", True)),
                event_time=datetime.fromisoformat(row["timestamp"]),
            )


def aggregate_partner_kpis(events: list[TelemetryEvent]) -> pd.DataFrame:
    df = pd.DataFrame([e.__dict__ for e in events])
    if df.empty:
        return df
    return (
        df.groupby(["tenant_id", "module_name"])
        .agg(
            event_count=("event_name", "count"),
            avg_duration_ms=("duration_ms", "mean"),
            success_rate=("success", "mean"),
        )
        .reset_index()
    )


def write_staging_batch(df: pd.DataFrame, out_dir: Path) -> Path:
    batch_id = uuid.uuid4()
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"telemetry_batch_{batch_id}.csv"
    df.assign(etl_batch_id=str(batch_id)).to_csv(path, index=False)
    return path
