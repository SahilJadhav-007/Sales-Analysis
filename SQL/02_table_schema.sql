
-- =====================================================
-- Project: End-to-End Sales Analytics
-- File: 02_table_schema.sql
-- Purpose: Database table definitions
-- Database: inventory_db
-- =====================================================

USE inventory_db;

-- 1. Beginning Inventory

CREATE TABLE `begin_inventory` (
    `InventoryId` TEXT,
    `Store` BIGINT DEFAULT NULL,
    `City` TEXT,
    `Brand` BIGINT DEFAULT NULL,
    `Description` TEXT,
    `Size` TEXT,
    `onHand` BIGINT DEFAULT NULL,
    `Price` DOUBLE DEFAULT NULL,
    `startDate` TEXT
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 2. Ending Inventory

CREATE TABLE `end_inventory` (
    `InventoryId` TEXT,
    `Store` BIGINT DEFAULT NULL,
    `City` TEXT,
    `Brand` BIGINT DEFAULT NULL,
    `Description` TEXT,
    `Size` TEXT,
    `onHand` BIGINT DEFAULT NULL,
    `Price` DOUBLE DEFAULT NULL,
    `endDate` TEXT
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;

-- 3. Purchase Prices

CREATE TABLE `purchase_prices` (
    `Brand` BIGINT DEFAULT NULL,
    `Description` TEXT,
    `Price` DOUBLE DEFAULT NULL,
    `Size` TEXT,
    `Volume` TEXT,
    `Classification` BIGINT DEFAULT NULL,
    `PurchasePrice` DOUBLE DEFAULT NULL,
    `VendorNumber` BIGINT DEFAULT NULL,
    `VendorName` TEXT
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;

-- 4. Purchases

CREATE TABLE `purchases` (
    `InventoryId` TEXT,
    `Store` BIGINT DEFAULT NULL,
    `Brand` BIGINT DEFAULT NULL,
    `Description` TEXT,
    `Size` TEXT,
    `VendorNumber` BIGINT DEFAULT NULL,
    `VendorName` TEXT,
    `PONumber` BIGINT DEFAULT NULL,
    `PODate` TEXT,
    `ReceivingDate` TEXT,
    `InvoiceDate` TEXT,
    `PayDate` TEXT,
    `PurchasePrice` DOUBLE DEFAULT NULL,
    `Quantity` BIGINT DEFAULT NULL,
    `Dollars` DOUBLE DEFAULT NULL,
    `Classification` BIGINT DEFAULT NULL
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 5. Sales

CREATE TABLE `sales` (
    `InventoryId` TEXT,
    `Store` BIGINT DEFAULT NULL,
    `Brand` BIGINT DEFAULT NULL,
    `Description` TEXT,
    `Size` TEXT,
    `SalesQuantity` BIGINT DEFAULT NULL,
    `SalesDollars` DOUBLE DEFAULT NULL,
    `SalesPrice` DOUBLE DEFAULT NULL,
    `SalesDate` TEXT,
    `Volume` DOUBLE DEFAULT NULL,
    `Classification` BIGINT DEFAULT NULL,
    `ExciseTax` DOUBLE DEFAULT NULL,
    `VendorNo` BIGINT DEFAULT NULL,
    `VendorName` TEXT
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 6. Vendor Invoice

CREATE TABLE `vendor_invoice` (
    `VendorNumber` BIGINT DEFAULT NULL,
    `VendorName` TEXT,
    `InvoiceDate` TEXT,
    `PONumber` BIGINT DEFAULT NULL,
    `PODate` TEXT,
    `PayDate` TEXT,
    `Quantity` BIGINT DEFAULT NULL,
    `Dollars` DOUBLE DEFAULT NULL,
    `Freight` DOUBLE DEFAULT NULL,
    `Approval` TEXT
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 7. Vendor Sales Summary
-- Generated through SQL aggregation and Python cleaning

CREATE TABLE `vendor_sales_summary` (
    `VENDORNUMBER` int NOT NULL,
    `VENDORNAME` varchar(100) DEFAULT NULL,
    `BRAND` int NOT NULL,
    `DESCRIPTION` varchar(255) DEFAULT NULL,
    `PURCHASEPRICE` decimal(10,2) DEFAULT NULL,
    `ACTUAL_PRICE` decimal(10,2) DEFAULT NULL,
    `VOLUME` decimal(10,2) DEFAULT NULL,
    `TOTAL_PURCHASE_QUANTITY` bigint DEFAULT NULL,
    `TOTAL_PURCHASE_DOLLARS` decimal(15,2) DEFAULT NULL,
    `TOTAL_SALES_QUANTITY` bigint DEFAULT NULL,
    `TOTAL_SALES_DOLLARS` decimal(15,2) DEFAULT NULL,
    `TOTAL_SALES_PRICE` decimal(15,2) DEFAULT NULL,
    `TOTAL_EXCISE_TAX` decimal(15,2) DEFAULT NULL,
    `FREIGHTCOST` decimal(15,2) DEFAULT NULL,
    `GROSS_PROFIT` decimal(15,2) DEFAULT NULL,
    `PROFIT_MARGIN` decimal(10,2) DEFAULT NULL,
    `STOCK_TURNOVER` decimal(15,4) DEFAULT NULL,
    `SALES_TO_PURCHASE_RATIO` decimal(15,4) DEFAULT NULL,
    PRIMARY KEY (`VENDORNUMBER`, `BRAND`)
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;