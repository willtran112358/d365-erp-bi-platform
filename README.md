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

Vertical data flow: **D365 sources → SSIS → SQL DWH → SSAS → SSRS / Excel**.

```mermaid
flowchart TB
    subgraph SOURCES["🏢 LAYER 1 — D365 ERP Sources (VN Enterprise Tenants)"]
        direction TB
        AX["📊 AX / SQL Replica<br/>Sales Orders · General Ledger · Inventory"]
        TEL["📡 D365 Cloud Telemetry<br/>Partner module usage & performance events"]
    end

    subgraph ETL["⚙️ LAYER 2 — SSIS ETL (On-Prem SQL Server 2016)"]
        direction TB
        SSIS["📦 SSIS Packages<br/>pkg_d365_incremental_load.dtsx"]
        WM["🔖 Watermark & Batch Control<br/>modified_datetime · etl_batch_id"]
    end

    subgraph WAREHOUSE["🗃️ LAYER 3 — SQL Server Data Warehouse"]
        direction TB
        STG["🔵 Staging — stg.d365_*<br/>sales_order · general_ledger · inventory"]
        DWH["🟢 Mart Views — dwh.*<br/>vw_sales_performance · vw_gl_pnl_summary"]
    end

    subgraph OLAP["📐 LAYER 4 — SSAS OLAP (Multidimensional)"]
        direction TB
        CUBE["⭐ FinanceSales Cube<br/>Revenue · Order Count · GL measures · KPIs"]
        PROC["🔄 Nightly Process Partitions<br/>Post-SSIS SSAS processing task"]
    end

    subgraph CONSUME["📄 LAYER 5 — BI Consumption"]
        direction TB
        SSRS["📑 SSRS Reports<br/>Executive sales summary · parameterized RDL"]
        EXCEL["📈 Excel Pivot / Partner Dashboards<br/>Slice & dice cube + SQL views"]
    end

    AX --> SSIS
    TEL --> SSIS
    SSIS --> WM
    WM --> STG
    STG --> DWH
    DWH --> PROC
    PROC --> CUBE
    CUBE --> SSRS
    CUBE --> EXCEL
    DWH --> SSRS

    style SOURCES fill:#e8eaf6,stroke:#283593,stroke-width:3px,color:#1a237e
    style ETL fill:#fff8e1,stroke:#f9a825,stroke-width:3px,color:#e65100
    style WAREHOUSE fill:#e0f7fa,stroke:#00838f,stroke-width:3px,color:#004d40
    style OLAP fill:#f3e5f5,stroke:#6a1b9a,stroke-width:3px,color:#4a148c
    style CONSUME fill:#fce4ec,stroke:#ad1457,stroke-width:3px,color:#880e4f

    style AX fill:#c5cae9,stroke:#283593,stroke-width:2px
    style TEL fill:#c5cae9,stroke:#283593,stroke-width:2px
    style SSIS fill:#ffecb3,stroke:#f9a825,stroke-width:2px
    style WM fill:#ffecb3,stroke:#f9a825,stroke-width:2px
    style STG fill:#b2dfdb,stroke:#00838f,stroke-width:2px
    style DWH fill:#b2dfdb,stroke:#00838f,stroke-width:2px
    style CUBE fill:#e1bee7,stroke:#6a1b9a,stroke-width:2px
    style PROC fill:#e1bee7,stroke:#6a1b9a,stroke-width:2px
    style SSRS fill:#f8bbd0,stroke:#ad1457,stroke-width:2px
    style EXCEL fill:#f8bbd0,stroke:#ad1457,stroke-width:2px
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
