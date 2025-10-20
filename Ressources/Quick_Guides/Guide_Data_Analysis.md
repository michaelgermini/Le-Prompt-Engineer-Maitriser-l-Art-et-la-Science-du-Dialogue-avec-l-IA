# 📊 Quick Guide: Data Analysis & Business Intelligence avec PE

**Durée:** 1 heure | **Niveau:** Intermédiaire | **ROI:** 100x temps d'analyse**

---

## 🎯 Template Principal: Dataset Analysis

### Complete Framework:

```prompt
Analyze this dataset and provide insights:

DATASET SCHEMA:
[Paste your column names and types]

SAMPLE DATA:
[Paste first 5 rows]

ANALYSIS OBJECTIVES:
1. Primary question: [What do you want to know]
2. Secondary questions: [List 2-3]
3. Business goal: [Why does this matter]

ANALYSIS DEPTH:
- Level: [Quick insights / Deep dive / Executive summary]
- Format: [Tables / Charts / Narrative]
- Audience: [Technical / Executive / Sales]

REQUIREMENTS:
- Metrics: [Specific KPIs to calculate]
- Filters: [Any subsets to analyze]
- Comparisons: [What to compare against]
- Anomalies: [What to flag as unusual]

DELIVERABLES:
1. Key findings (3-5 bullet points)
2. Root causes (analysis of why)
3. Recommendations (actionable next steps)
4. Impact (estimated value if implemented)

Format: 
- Executive summary (1 paragraph)
- Detailed findings with metrics
- Visualizations (describe as code)
- Action items
```

---

## 💡 3 Real Workflows

### Workflow 1: Customer Churn Analysis (30 min)

```prompt
Analyze customer churn data:

Dataset: Customer table with fields:
- customer_id, signup_date, churn_date
- plan_type, monthly_spend, support_tickets
- country, product_usage_hours, features_used

Question: Why are we losing customers?

Analysis needed:
1. Churn rate overall + by segment
2. Which plan types have highest churn?
3. Correlation between support_tickets and churn
4. Cohort analysis: retention by signup month
5. RFM analysis: recency, frequency, monetary

Output:
- Churn by segment (table)
- Top 3 churn drivers
- 5 retention recommendations
- Estimated revenue at risk
- Estimated revenue recovery
```

### Workflow 2: Sales Performance Dashboard (45 min)

```prompt
Create a sales analytics summary:

Data: Sales transactions with:
- date, rep_id, deal_size, stage, product
- industry, customer_size, closed

Analysis:
1. Revenue by rep (YTD + this month)
2. Win rate by stage
3. Average deal cycle time
4. Product mix analysis
5. Industry performance
6. Sales pipeline health

Output:
1. Dashboard metrics (big numbers)
2. Performance vs targets
3. Trends (monthly progression)
4. Underperforming areas
5. Recommendations to improve

Include: Charts, KPIs, anomalies
```

### Workflow 3: Product Analytics (1 hour)

```prompt
Analyze product usage patterns:

Data: User events with:
- user_id, event_type, timestamp, feature
- session_duration, conversion_flag

Questions:
1. Funnel analysis: signup → activation → retention
2. Feature adoption: which features drive retention?
3. Engagement metrics: DAU, WAU, MAU
4. Churn predictors: what signals predict churn?
5. Cohort analysis: how do cohorts perform?

Deliverables:
1. Current funnel metrics + drop-off analysis
2. Feature impact on retention
3. Engagement trends
4. Churn risk scoring
5. Recommendations to improve each stage
```

---

## 🛠️ Advanced Techniques

### Technique 1: SQL Query Generation from Questions

```prompt
Generate SQL queries for these questions:

Database schema:
[Describe tables, columns, relationships]

Question 1: "How many new users signed up this month?"
Question 2: "What's the average session duration by device?"
Question 3: "Which products have highest churn?"

For each:
- Generate efficient SQL
- Explain the query
- Suggest indexes if needed

Format: Separate code blocks per query
```

### Technique 2: Statistical Significance Testing

```prompt
Do these metrics show real improvement?

Metric: Conversion rate
Control: 3.2% (n=10,000)
Test: 3.8% (n=10,000)

Analyze:
1. Is this statistically significant?
2. P-value calculation
3. Confidence interval
4. Minimum sample size needed
5. Can we declare winner?

Include: Statistical reasoning
```

### Technique 3: Predictive Modeling Brief

```prompt
Help design a predictive model:

Goal: Predict [what outcome]

Data available:
- Historical data: [time period, size]
- Features: [list key variables]
- Target: [what to predict]

Questions:
1. What model type is best?
2. What's expected accuracy?
3. What features matter most?
4. How to handle [specific issue]?
5. Deployment strategy?

Format: Clear recommendations + reasoning
```

---

## 📈 Analysis Templates by Type

### Template A: Trend Analysis

```prompt
Analyze trends in [metric] over [time period]:

Data: [Provide data or schema]

Questions:
- What's the overall trend (up/down)?
- Seasonality patterns?
- Anomalies or inflection points?
- Correlation with other factors?
- Forecast for next [period]?

Output: Narrative + chart description
```

### Template B: Segmentation Analysis

```prompt
Segment this customer base:

Data: [Customer data with fields]

Segmentation criteria:
- Behavioral: [based on actions]
- Demographic: [based on attributes]
- Value-based: [RFM or LTV]

For each segment, calculate:
- Size (% of total)
- Key characteristics
- Revenue contribution
- Churn rate
- Engagement metrics

Output: Segment profiles with strategies
```

### Template C: Benchmarking Analysis

```prompt
How do we compare to industry?

Our metrics:
[Your KPIs with values]

Industry benchmarks:
[Provide benchmark data or ask LLM to infer]

Analysis:
- Where are we ahead/behind?
- What's the gap?
- Root causes of gaps?
- Recommendations to close gaps?

Output: Competitive positioning analysis
```

---

## 💡 Advanced Hacks

### Hack 1: Instant Dashboard Generation

```prompt
Create SQL dashboard queries:

I need these metrics on a dashboard:
1. Total revenue (YTD)
2. Customer count
3. Avg customer LTV
4. Monthly recurring revenue
5. Churn rate

Database: [Your schema]

Generate:
- 5 SQL queries
- Expected refresh frequency
- Visualization recommendations

Format: Copy-paste ready
```

### Hack 2: Anomaly Detection Brief

```prompt
Help set up anomaly detection:

Metric: [What to monitor]
Normal range: [Typical values]
Warning threshold: [Alert level]
Critical threshold: [Emergency level]

Current value: [Today's value]

Is this an anomaly?
If yes:
- Likely causes?
- Who to alert?
- What's the impact?
- Recommended actions?
```

### Hack 3: Multi-Metric Correlation

```prompt
Which metrics are correlated?

Metrics: [List of 5-10 KPIs]

Analyze:
- Which move together?
- Which are leading/lagging?
- Any unexpected correlations?
- Implications for strategy?

Output: Correlation matrix + narrative
```

---

## ✅ Analysis Quality Checklist

```
□ Data is clean? (checked for nulls, outliers)
□ Metrics are correctly calculated?
□ Comparisons are apples-to-apples?
□ Confidence intervals provided?
□ Assumptions stated?
□ Limitations acknowledged?
□ Recommendations are actionable?
□ Impact is quantified in $ or %?
□ Visual clear and labeled?
□ Executive summary is crisp?
```

---

## 📊 Common Metrics by Industry

### SaaS
- MRR (Monthly Recurring Revenue)
- CAC (Customer Acquisition Cost)
- LTV (Lifetime Value)
- Churn rate
- NRR (Net Revenue Retention)

### E-commerce
- Average Order Value
- Conversion Rate
- Cart Abandonment Rate
- Customer LTV
- Repeat Purchase Rate

### Marketplace
- GMV (Gross Merchandise Value)
- Take Rate
- Seller/Buyer growth
- Active transaction rate
- Retention cohorts

### Analytics Tools

```
Recommended:
- Spreadsheets: Simple data (Excel/Google Sheets)
- SQL: Medium complex (databases)
- Python: Advanced (Pandas, Jupyter)
- BI tools: Dashboards (Tableau, Looker)

PE reduces time by 10-100x for each!
```

---

## 📈 Expected ROI

```
Analysis Type              Time Without AI    With PE    Productivity Gain
────────────────────────────────────────────────────────────────────────
Quick dashboard            4 hours            30 min     8x
Churn analysis             8 hours            45 min     10x
Customer segmentation      6 hours            30 min     12x
Predictive model brief     10 hours           1 hour     10x
Executive summary          5 hours            30 min     10x

MONTHLY IMPACT:
Analyst: 40 hours → 4 hours = 36 hours saved
Value: 36 hours × $100/hr = $3,600/month!
```

---

## 🚀 Getting Started

1. **Today:** Analyze 1 dataset using templates
2. **This week:** Automate 1 recurring analysis
3. **This month:** Build 1 dashboard with insights
4. **Ongoing:** Use for decision-making

**Let data guide your decisions!** 📊
