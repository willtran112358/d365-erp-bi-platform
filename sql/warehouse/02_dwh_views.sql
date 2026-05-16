CREATE SCHEMA dwh;
GO

CREATE VIEW dwh.vw_sales_performance AS
SELECT
    o.data_area_id,
    CAST(DATEFROMPARTS(YEAR(o.order_date), MONTH(o.order_date), 1) AS DATE) AS month_start,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(o.order_amount) AS revenue,
    SUM(o.tax_amount) AS tax_total
FROM stg.d365_sales_order o
WHERE o.status_code IN ('Invoiced', 'Delivered')
GROUP BY o.data_area_id, YEAR(o.order_date), MONTH(o.order_date);

CREATE VIEW dwh.vw_gl_pnl_summary AS
SELECT
    g.data_area_id,
    g.posting_date,
    g.dimension_dept,
    SUM(CASE WHEN g.amount_mst > 0 THEN g.amount_mst ELSE 0 END) AS debit_total,
    SUM(CASE WHEN g.amount_mst < 0 THEN ABS(g.amount_mst) ELSE 0 END) AS credit_total
FROM stg.d365_general_ledger g
GROUP BY g.data_area_id, g.posting_date, g.dimension_dept;
GO
