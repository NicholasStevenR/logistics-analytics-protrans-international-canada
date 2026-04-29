# Freight Cost & Transit Time Analysis
**Employer:** ProTrans International Canada | **Application #378**

## Overview
This project models freight cost variance and transit time performance for ProTrans International
Canada's cross-border automotive logistics operations between Canada, USA, and Mexico.

## Methodology
- **Seed:** 1275 | **Chart Type:** B (Freight Cost & Transit Time)
- Contract benchmark: CAD $2,350; sinusoidal seasonal component + Gaussian noise
- Base transit time: 18.6 days (shorter than ocean freight -- road/air automotive focus)
- Annotated peak/trough cost and transit time outliers

## Key Findings
- Peak freight cost: $2,744 (M8), trough: $2,011 (M21) -- reflects seasonal automotive production cycles
- Transit time peaked at 21.9 days (M8) coinciding with peak freight cost month
- Contract rate exceeded in 10 of 24 months, consistent with automotive peak demand periods

## Relevance to ProTrans International Canada
ProTrans' automotive supply chain requires tight freight cost control and transit time reliability
to support just-in-time manufacturing. This project demonstrates ability to build cost variance
dashboards aligned with automotive production cycle analytics.

## Technical Stack
Python 3.x | NumPy (`default_rng`) | Matplotlib | Cost variance + transit time dashboard
