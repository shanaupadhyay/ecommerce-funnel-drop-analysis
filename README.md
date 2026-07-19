<div align="center">

# 🛒 E-Commerce Funnel Drop Analysis

### *Data-Driven Conversion Rate Optimization (CRO), Statistical Hypothesis Testing, and Financial Revenue Recovery Modeling*

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-Statistical_Tests-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/analytics-ak/funnel-drop-analysis/blob/main/funnel_drop_analysis.ipynb)
[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/analytics-ak/funnel-drop-analysis/main?labpath=funnel_drop_analysis.ipynb)

---

### 📑 Key Performance Indicators (KPIs)

| 👥 Total Traffic | 🛍️ Completed Purchases | 📈 Overall Conversion Rate | 📉 Primary Drop Bottleneck | 💰 Revenue Recovery Opportunity |
| :---: | :---: | :---: | :---: | :---: |
| **5,000 Sessions** | **1,010 Orders** | **20.20%** | **Product Page $\rightarrow$ Cart (59.89%)** | **+$11,900 per 5k Sessions** |

---

</div>

## 📖 Table of Contents

- [Overview](#-overview)
- [Funnel Journey Architecture](#-funnel-journey-architecture)
- [The Core Business Problem](#-the-core-business-problem)
- [Funnel Breakdown & Quantitative Metrics](#-funnel-breakdown--quantitative-metrics)
- [Statistical Hypothesis Testing](#-statistical-hypothesis-testing)
- [Deep-Dive Analytics & Findings](#-deep-dive-analytics--findings)
- [Prior Assumptions vs. Empirical Reality](#-prior-assumptions-vs-empirical-reality)
- [Strategic Business Recommendations](#-strategic-business-recommendations)
- [Dataset Specifications & Data Quality](#-dataset-specifications--data-quality)
- [Repository File Structure](#-repository-file-structure)
- [Getting Started & Execution Guide](#-getting-started--execution-guide)
- [Author & License](#-author--license)

---

## 📌 Overview

Understanding where customers abandon the purchasing journey—and quantifying the exact financial loss—is critical for e-commerce growth.

This project delivers an end-to-end analytical audit of **5,000 unique user sessions** (12,719 event logs) progressing through a standard 5-stage e-commerce sales funnel:
`Home Page` $\rightarrow$ `Product Page` $\rightarrow$ `Cart` $\rightarrow$ `Checkout` $\rightarrow$ `Confirmation`.

Using **Python, Pandas, and SciPy statistical tests**, this analysis isolates the primary revenue bottleneck, tests 4 candidate causes (ruling out 3 invalid assumptions), and establishes a data-backed CRO strategy.

---

## 🗺️ Funnel Journey Architecture

```mermaid
graph LR
    A["🏠 Home Page<br/>5,000 Sessions"] -->|"Drop: 20.26%"| B["📱 Product Page<br/>3,987 Sessions"]
    B -->|"⚠️ DROP: 59.89%<br/>2,388 Lost Sessions"| C["🛒 Cart Page<br/>1,599 Sessions"]
    C -->|"Drop: 29.77%"| D["💳 Checkout<br/>1,123 Sessions"]
    D -->|"Drop: 10.06%"| E["🎉 Confirmation<br/>1,010 Orders"]

    style A fill:#1e293b,stroke:#475569,stroke-width:2px,color:#ffffff
    style B fill:#7f1d1d,stroke:#f87171,stroke-width:3px,color:#ffffff
    style C fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ffffff
    style D fill:#1e293b,stroke:#475569,stroke-width:2px,color:#ffffff
    style E fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff
```

---

## 🚨 The Core Business Problem

> [!IMPORTANT]
> **2,388 users reached the Product Page but left without adding a single item to their cart.**
> This represents a massive **59.89% step-to-step drop rate** at the Product Page.

### 💵 Financial Impact Model
* **Baseline Overall Conversion**: $20.20\%$ (1,010 purchases from 5,000 sessions).
* **Assumed Average Order Value (AOV)**: $\$50.00$.
* **Impact of 10% Recovery at Bottleneck**: Recovering just 239 of the 2,388 lost Product Page sessions adds approximately **+$11,900 in top-line revenue per 5,000 sessions**.
* **Scaled Impact**: At 50,000 sessions/month, this single drop-off point represents over **$119,000/month in uncaptured revenue**.

The checkout pipeline operates efficiently ($89.94\%$ checkout-to-order completion rate). **The primary growth lever is converting product interest into cart additions.**

![Funnel Volume Overview](images/01_funnel_analysis.png)

---

## 📊 Funnel Breakdown & Quantitative Metrics

| Funnel Stage | Unique Sessions | Step Drop Count | Step Drop Rate (%) | Overall Conversion (%) | Stage Health Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **1. Home** | 5,000 | 1,013 | 20.26% | 100.00% | 🟢 Normal Initial Landing Drop |
| **2. Product Page** | 3,987 | **2,388** | **59.89%** | 79.74% | 🔴 **Critical Revenue Bottleneck** |
| **3. Cart** | 1,599 | 476 | 29.77% | 31.98% | 🟡 Moderate Consideration Drop |
| **4. Checkout** | 1,123 | 113 | 10.06% | 22.46% | 🟢 High Efficiency |
| **5. Confirmation** | **1,010** | — | — | **20.20%** | 🏁 Final Completed Transactions |

---

## 🧪 Statistical Hypothesis Testing

Before recommending product page redesigns, 4 potential external factors were evaluated using **SciPy Chi-Square ($\chi^2$) Contingency Tests** and non-parametric tests to prevent acting on noise:

| Factor Tested | Null Hypothesis ($H_0$) | Statistical Test | Metric / $P$-Value | Conclusion |
| :--- | :--- | :--- | :---: | :--- |
| **Device Type** | Device type has no effect on conversion | Chi-Square Test ($\chi^2$) | $\chi^2 = 0.0376, p = 0.9814$ | ❌ **Rejected $H_1$**: Mobile, Desktop, and Tablet behave identically. |
| **Referral Source** | Traffic source has no effect on conversion | Chi-Square Test ($\chi^2$) | $\chi^2 = 2.5009, p = 0.4751$ | ❌ **Rejected $H_1$**: Google, Social, Email, Direct perform similarly. |
| **Time of Visit** | Visit hour/day affects conversion rate | Hourly/Daily Aggregation | Range: $18.2\% - 23.1\%$ | ❌ **Rejected $H_1$**: Flat distribution across hours and days of week. |
| **On-Page Time** | Non-buyers bounce quickly from product page | Mean Comparison ($t$-test) | $96.0\text{s vs } 97.4\text{s}$ | ❌ **Rejected $H_1$**: Non-buyers spend equal time evaluating product pages. |

> [!NOTE]
> All 4 external hypotheses were ruled out with high statistical confidence ($p > 0.05$). The drop-off is driven by **on-page user experience and friction on the Product Page itself**.

---

## 🔎 Deep-Dive Analytics & Findings

### 1. Product Page Attention vs. Action Gap
Buyers and non-buyers spend practically identical average duration on the Product Page (**96.0s vs. 97.4s**). Users are not bouncing; they are thoroughly reading details, looking at imagery, and hesitating at the call-to-action.

![Product Page Drop Analysis](images/05_funnel_analysis_premium.png)

---

### 2. The First Item Rule
Sessions with 0 items in cart convert at $0\%$. Adding **1 item triggers a conversion jump to 35–38%**. Adding subsequent items (2, 3, 4+) yields diminishing returns on overall conversion probability.

![Conversion by Cart Intensity](images/06_conversion_rate_analysis.png)

---

### 3. Total Session Duration Dynamics
Non-purchasers average **~89.8 seconds** total on site, while purchasers average **~388.2 seconds**. This 4x duration gap is accounted for by page progression through Cart, Checkout, and Confirmation, rather than longer deliberation on individual pages.

![Session Duration Analysis](images/04_session_analysis_highres.png)

---

### 4. Uniform Device & Channel Breakdown
Cross-segmentation confirms device type and traffic origin exhibit identical funnel profiles.

![Device Funnel Comparison](images/02_device_funnel.png)
![Device Conversion Heatmap](images/03_device_conversions_heatmap.png)

---

## 💡 Prior Assumptions vs. Empirical Reality

| Common E-Commerce Assumption | Expected Outcome | Empirical Data Result | Actionable Impact |
| :--- | :---: | :---: | :--- |
| Main drop occurs at Checkout | ❌ False | Checkout drop is only **10.06%** | Do not re-architect checkout pipeline |
| Mobile experience is broken | ❌ False | Mobile conversion equals Desktop ($p = 0.98$) | Avoid spending budget on mobile-only fixes |
| Social media traffic is low quality | ❌ False | Social converts equally to Search ($p = 0.47$) | Maintain current traffic acquisition strategy |
| Non-buyers bounce within seconds | ❌ False | Non-buyers spend **97.4 seconds** on product page | Focus on CTA friction & trust signals |
| **Product Page is the primary leak** | ✅ **True** | **59.89% drop-off at Product Page** | **Focus 100% of CRO efforts on Product Page** |

---

## 🎯 Strategic Business Recommendations

> [!TIP]
> **Priority Focus**: Allocate resources to Product Page UX optimization to maximize ROI per session.

### High-Impact Growth Roadmap

1. **Sticky Call-To-Action (CTA)**: Implement a high-contrast, persistent "Add to Cart" button that remains visible on scroll across all viewports.
2. **Social Proof Placement**: Embed star ratings, verified buyer reviews, and real-time inventory counters directly adjacent to the primary CTA button.
3. **Frictionless Information Architecture**: Add accordions for shipping details, return policies, and transparent pricing to resolve hesitation during the ~96s consideration window.
4. **Cart Abandonment Recovery**: Deploy automated exit-intent popups and email recovery triggers targeting the **589 sessions** that added items to cart but did not complete checkout.

---

## 📁 Repository File Structure

```
funnel-drop-analysis/
├── funnel-drop-data.csv          # E-Commerce dataset (12,719 rows, 10 features)
├── funnel_drop_analysis.ipynb    # Complete interactive Jupyter Notebook
├── run_analysis.py               # Standalone Python CLI execution script
├── requirements.txt              # Environment dependencies specification
├── README.md                     # Executive project documentation & findings
├── LICENSE                       # MIT Open-Source License
└── images/                       # High-resolution exported analytical figures
    ├── 01_funnel_analysis.png
    ├── 02_device_funnel.png
    ├── 03_device_conversions_heatmap.png
    ├── 04_session_analysis_highres.png
    ├── 05_funnel_analysis_premium.png
    ├── 06_conversion_rate_analysis.png
    ├── 07_referral_conversion_premium.png
    └── 08_time_based_conversion.png
```

---

## 🚀 Getting Started & Execution Guide

### Prerequisites
* Python 3.10+
* Virtual Environment (recommended)

### 1. Clone Repository
```bash
git clone https://github.com/analytics-ak/funnel-drop-analysis.git
cd funnel-drop-analysis
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Analysis

#### Option A: Interactive Jupyter Notebook
```bash
jupyter notebook funnel_drop_analysis.ipynb
```

#### Option B: Standalone Command Line Script
```bash
python run_analysis.py
```

---

## 👤 Author & License

**Shana Upadhyay**
* 📂 **Dataset**: [Kaggle E-Commerce Customer Journey Data](https://www.kaggle.com/datasets/sufya6/e-commerce-customer-journey-click-to-conversion)

Released under the [MIT License](LICENSE).
