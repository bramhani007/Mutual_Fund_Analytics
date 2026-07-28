-- ===============================
-- Fund Master Table
-- ===============================
CREATE TABLE IF NOT EXISTS fund_master (
    amfi_code INTEGER PRIMARY KEY,
    scheme_name TEXT,
    fund_house TEXT,
    category TEXT,
    sub_category TEXT,
    plan TEXT,
    option_type TEXT,
    risk_category TEXT,
    benchmark TEXT,
    launch_date TEXT,
    fund_manager TEXT,
    expense_ratio REAL,
    exit_load TEXT,
    minimum_investment REAL,
    aum_cr REAL
);

-- ===============================
-- NAV History Table
-- ===============================
CREATE TABLE IF NOT EXISTS nav_history (
    amfi_code INTEGER,
    date TEXT,
    nav REAL
);

-- ===============================
-- Investor Transactions Table
-- ===============================
CREATE TABLE IF NOT EXISTS investor_transactions (
    investor_id INTEGER,
    transaction_date TEXT,
    amfi_code INTEGER,
    transaction_type TEXT,
    amount_inr REAL,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    annual_income_lakh REAL,
    payment_mode TEXT,
    kyc_status TEXT
);

-- ===============================
-- Scheme Performance Table
-- ===============================
CREATE TABLE IF NOT EXISTS scheme_performance (
    amfi_code INTEGER PRIMARY KEY,
    scheme_name TEXT,
    category TEXT,
    returns_1y REAL,
    returns_3y REAL,
    returns_5y REAL,
    expense_ratio REAL,
    fund_size_cr REAL
);