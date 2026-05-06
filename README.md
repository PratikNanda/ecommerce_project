# E-commerce Sales & Customer Intelligence Platform

## Project Overview

This project is an end-to-end E-commerce Analytics solution built using Python, PostgreSQL, SQL, and Power BI. The objective of the project was to simulate a real-world business analytics workflow by integrating data engineering, analytics engineering, and business intelligence concepts into a single scalable analytics platform.

The project focuses on analyzing customer behavior, product performance, revenue trends, and regional sales patterns for an e-commerce business. It also demonstrates how structured data modeling and SQL analysis can support business decision-making.

The project was developed using the Brazilian E-Commerce Public Dataset by Olist from Kaggle.

---

# Business Problem

An e-commerce company is experiencing inconsistent revenue growth and wants to better understand:

* Customer purchasing behavior
* Product category performance
* Revenue trends over time
* Regional sales distribution
* Repeat customer patterns

The goal of the project is to transform raw transactional data into actionable business insights through structured analytics and visualization.

---

# Business Questions

The following business questions were explored during the analysis:

## Revenue & Growth

* How is revenue trending over time?
* Which months show peak and low sales activity?
* What is the month-over-month revenue growth?
* What is the average order value?

## Product Performance

* Which product categories generate the highest revenue?
* Are revenue contributions concentrated among a few categories?
* Which product categories underperform?

## Customer Analytics

* Who are the top-spending customers?
* What percentage of customers are repeat customers?
* How does customer purchasing behavior vary?

## Regional Analysis

* Which states generate the highest revenue?
* Are there regions with lower sales performance?
* How is revenue distributed geographically?

---

# Tech Stack

| Technology     | Purpose                              |
| -------------- | ------------------------------------ |
| Python         | Data cleaning and transformation     |
| Pandas         | Data manipulation and preprocessing  |
| PostgreSQL     | Data storage and modeling            |
| SQL            | Business analysis and querying       |
| Power BI       | Dashboard creation and visualization |
| VS Code        | Development environment              |
| pgAdmin        | PostgreSQL administration            |
| Kaggle Dataset | Source data                          |

---

# Dataset Information

Dataset Used:
Brazilian E-Commerce Public Dataset by Olist

The dataset contains multiple related tables including:

* Orders
* Customers
* Order Items
* Products
* Payments

The dataset simulates a real-world e-commerce environment with transactional, customer, and product-level information.

---

# Project Architecture

```text
Kaggle Dataset
      ↓
Python Cleaning & Transformation
      ↓
PostgreSQL STAR Schema Modeling
      ↓
SQL Analysis Layer
      ↓
Power BI Dashboard
      ↓
Business Insights & Recommendations
```

---

# Data Cleaning & Transformation

Data preprocessing and transformation were performed using Python and Pandas.

## Cleaning Steps Performed

* Loaded and validated multiple CSV datasets
* Handled missing values in product categories
* Standardized datetime columns
* Created derived revenue columns
* Extracted month and year information
* Merged datasets for validation and exploratory analysis
* Generated a calendar-based date dimension table
* Removed duplicate records before database loading

## Feature Engineering

Additional business-focused columns were created including:

* Revenue
* Order Month
* Order Year
* Day of Week
* Weekend Indicator
* Quarter

---

# Data Modeling

A STAR schema was implemented in PostgreSQL for scalable analytical querying.

## Fact Table

### fact_orders

Contains transactional sales information.

Columns:

* order_id
* customer_id
* product_id
* order_date
* revenue
* payment_value

---

## Dimension Tables

### dim_customers

Customer-level descriptive information.

### dim_products

Product category information.

### dim_date

Calendar table used for time-based analysis.

---

# STAR Schema

```text
                 dim_customers
                        |
                        |
 dim_products ---- fact_orders ---- dim_date
```

---

# SQL Analysis

SQL was used extensively for business analysis and KPI generation.

## SQL Concepts Used

* Joins
* Aggregations
* GROUP BY
* Common Table Expressions (CTEs)
* Window Functions
* Ranking Functions
* Date-based analysis

## Example Analysis Performed

* Total Revenue Analysis
* Monthly Revenue Trend
* Month-over-Month Growth
* Top Product Categories
* Top Customers by Revenue
* Repeat Customer Analysis
* Revenue by State
* Average Order Value

---

# Important Analytical Learning

One of the most important findings during the project was identifying the difference between:

* customer_id (transaction-level identifier)
* customer_unique_id (actual business-level customer identifier)

Initially, repeat customer analysis produced incorrect results because the transactional customer identifier was used instead of the business-level customer identifier.

This highlighted the importance of:

* Understanding business keys
* Correctly identifying data grain
* Validating analytical assumptions

---

# Power BI Dashboard

An interactive Power BI dashboard was developed with four major analytical sections.

## Dashboard Pages

### 1. Executive Overview

* Total Revenue
* Total Orders
* Average Order Value
* Revenue Trend Over Time

### 2. Product Insights

* Revenue by Product Category
* Top Performing Categories
* Revenue Distribution Analysis

### 3. Customer Insights

* Repeat Customer Analysis
* Top Customers
* Customer Revenue Distribution

### 4. Regional Insights

* Revenue by State
* Geographic Sales Distribution
* Regional Performance Analysis

---

# Key Insights

## Revenue Trends

Revenue analysis revealed noticeable monthly fluctuations, indicating seasonal purchasing behavior and varying demand patterns throughout the year.

## Product Performance

A limited number of product categories contributed disproportionately to total revenue, suggesting strong dependence on high-performing categories.

## Customer Behavior

Repeat customer analysis highlighted the importance of using business-level customer identifiers instead of transactional identifiers for accurate retention analysis.

## Customer Concentration

Top-spending customers contributed a significant share of total revenue, indicating opportunities for targeted retention and loyalty strategies.

## Regional Analysis

Regional sales distribution showed concentrated revenue generation across select states, highlighting both strong-performing and underpenetrated markets.

## Data Modeling Insight

Implementing a STAR schema improved analytical query structure and enabled scalable reporting across customer, product, and time dimensions.

---

# Business Recommendations

* Focus retention campaigns on high-value repeat customers.
* Expand inventory and marketing efforts for top-performing product categories.
* Investigate underperforming regions for operational or pricing inefficiencies.
* Implement customer segmentation strategies to improve targeted promotions.
* Use seasonal demand trends for better inventory planning and forecasting.
* Improve regional targeting strategies based on revenue concentration patterns.

---

# Challenges Faced

Several real-world data engineering and analytics challenges were encountered during the project:

* Duplicate key violations during database loading
* Schema mismatch issues between Python and PostgreSQL
* Handling duplicate transactional rows
* Understanding fact table grain
* Correctly identifying business-level customer identifiers
* Designing a proper calendar dimension table

These challenges helped strengthen practical understanding of ETL pipelines, data modeling, and analytical validation.

---

# Skills Demonstrated

## Data Analysis

* KPI Analysis
* Business Intelligence
* Trend Analysis
* Customer Analytics
* Product Analytics

## SQL

* Joins
* Aggregations
* Window Functions
* CTEs
* Ranking Functions

## Data Engineering

* ETL Workflow
* Data Cleaning
* Data Transformation
* STAR Schema Modeling
* Database Loading

## Visualization

* Dashboard Design
* Business Storytelling
* Interactive Reporting

---

# Future Enhancements

Potential future improvements for the project include:

* RFM Customer Segmentation
* Sales Forecasting
* Recommendation System
* dbt Integration
* Workflow Automation using Airflow
* Real-time Data Pipeline Integration

---

# Conclusion

This project demonstrates an end-to-end analytics workflow involving data cleaning, data modeling, SQL analysis, and dashboard reporting.

The project strengthened practical understanding of:

* Data Analytics
* Analytics Engineering
* Business Intelligence
* Data Modeling
* SQL-based analysis
* End-to-end reporting workflows

It also provided hands-on exposure to solving real-world data challenges involving schema design, business key identification, and scalable analytics architecture.

---

# Author

Pratik

Aspiring Data Analyst / Analytics Engineer

Tech Stack:
Python | SQL | PostgreSQL | Power BI
