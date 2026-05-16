# Microsoft Vietnam — Dynamics 365 ERP BI Platform

On-premise **Microsoft BI stack** (2015–2018 era) for **Dynamics 365 Finance & Operations** telemetry and transactional ERP data from enterprise clients in Vietnam. ETL via **SSIS**, analytical layer via **SSAS OLAP cubes**, operational reporting via **SSRS**.

**Role:** Data Engineer · **Period:** Jan 2017 – Sep 2018  
**Outcomes:** Custom D365 data modules for partners · D365 telemetry insights · OLAP cubes cutting query time ~35%

## Tech Stack

| Layer | Technology |
|-------|------------|
| Source | Dynamics 365 ERP (AX DB / OData), cloud telemetry stream |
| ETL | SQL Server Integration Services (SSIS 2016) |
| Warehouse | SQL Server staging + `dwh` views |
| Analytics | SQL Server Analysis Services (SSAS multidimensional) |
| Reporting | SQL Server Reporting Services (SSRS) |
| Ops | SQL Agent, incremental watermark loads |

## Architecture

```mermaid
flowchart LR
    subgraph ERP["🏢 D365 ERP Tenants"]
        AX["AX / SQL Replica<br/>Sales • GL • Inventory"]
        TEL["Cloud Telemetry<br/>Partner usage events"]
    end

    subgraph ETL["⚙️ SSIS ETL Layer"]
        SSIS["SSIS Packages<br/>Incremental CDC loads"]
        WM["Watermark /<br/>Batch control"]
    end

    subgraph SQL["🗃️ SQL Server DWH"]
        STG["stg.d365_*<br/>staging tables"]
        DWH["dwh views<br/>sales • P&L"]
    end

    subgraph OLAP["📐 SSAS OLAP"]
        CUBE["FinanceSales Cube<br/>KPIs • Partitions"]
    end

    subgraph REPORT["📄 Consumption"]
        SSRS["SSRS Reports<br/>Executive summaries"]
        EXCEL["Excel Pivot /<br/>Partner dashboards"]
    end

    AX --> SSIS
    TEL --> SSIS
    SSIS --> WM --> STG
    STG --> DWH
    DWH --> CUBE
    CUBE --> SSRS
    CUBE --> EXCEL
    DWH --> SSRS

    style ERP fill:#e8eaf6,stroke:#283593,stroke-width:2px
    style ETL fill:#fff8e1,stroke:#f9a825,stroke-width:2px
    style SQL fill:#e0f7fa,stroke:#00838f,stroke-width:2px
    style OLAP fill:#f3e5f5,stroke:#6a1b9a,stroke-width:2px
    style REPORT fill:#fce4ec,stroke:#ad1457,stroke-width:2px
```

## Repository Layout

```
d365-erp-bi-platform/
├── ssis/packages/          # SSIS .dtsx package definitions
├── ssas/FinanceSales/      # OLAP cube XMLA
├── ssrs/reports/           # SSRS .rdl templates
├── sql/staging|warehouse/  # DDL + analyst views
├── src/etl/                # Telemetry KPI helper (demo)
└── scripts/demo_etl.py
```

## Pipeline Flow

1. **SSIS** extracts changed rows from D365 replica using `modified_datetime` watermark.
2. **Staging** tables retain `data_area_id` (legal entity) for multi-tenant VN clients.
3. **SSAS** processes cube partitions nightly; KPIs include revenue vs target, DSO.
4. **SSRS** serves parameterized executive reports from `dwh` views and cube slices.

## Quick Start

```bash
pip install -r requirements.txt
python scripts/demo_etl.py
```

## Interview Talking Points

- Designed **OLAP** models that reduced ad-hoc query latency for finance users.
- Built **partner telemetry** aggregates to improve implementation feedback loops.
- Operated fully **on-prem** before Azure-native D365 analytics was mainstream in VN.

---

*Portfolio reconstruction. No Microsoft or client confidential data included.*
