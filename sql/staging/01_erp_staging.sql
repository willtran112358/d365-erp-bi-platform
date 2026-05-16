-- Dynamics 365 ERP → staging (on-prem SQL Server)
CREATE SCHEMA stg;
GO

CREATE TABLE stg.d365_sales_order (
    order_id            NVARCHAR(40) NOT NULL,
    customer_account    NVARCHAR(20) NOT NULL,
    order_date          DATE NOT NULL,
    delivery_date       DATE,
    currency_code       CHAR(3) DEFAULT 'VND',
    order_amount        DECIMAL(18,2),
    tax_amount          DECIMAL(18,2),
    status_code         NVARCHAR(20),
    data_area_id        NVARCHAR(10),  -- company / legal entity
    modified_datetime   DATETIME2,
    etl_batch_id        UNIQUEIDENTIFIER
);

CREATE TABLE stg.d365_general_ledger (
    voucher             NVARCHAR(40) NOT NULL,
    account_num         NVARCHAR(20) NOT NULL,
    posting_date        DATE NOT NULL,
    amount_mst          DECIMAL(18,2),
    dimension_cost      NVARCHAR(30),
    dimension_dept      NVARCHAR(30),
    description         NVARCHAR(255),
    data_area_id        NVARCHAR(10),
    etl_batch_id        UNIQUEIDENTIFIER
);

CREATE TABLE stg.d365_inventory_transaction (
    item_id             NVARCHAR(40),
    warehouse_id        NVARCHAR(20),
    qty                 DECIMAL(18,4),
    cost_amount         DECIMAL(18,2),
    transaction_date    DATE,
    reference_id        NVARCHAR(40),
    data_area_id        NVARCHAR(10),
    etl_batch_id        UNIQUEIDENTIFIER
);
GO
