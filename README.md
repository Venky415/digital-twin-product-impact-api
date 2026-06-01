# Digital Twin Product Impact API

A FastAPI-based product analytics project that estimates the potential impact of product changes before they are launched.

## Why I Built This

Product teams often need to prioritize experiments without having enough data to predict outcomes confidently.

I wanted to build a lightweight "Digital Twin" system that could:

- Analyze user funnel behavior
- Detect major drop-off points
- Simulate product changes
- Estimate their impact on conversion metrics

The project mimics how product managers evaluate experiment opportunities before investing engineering effort.

## Problem Statement

Suppose a team proposes:

- Reducing signup steps
- Introducing social login
- Simplifying onboarding

Before building these features, can we estimate whether they are likely to improve conversion?

This API attempts to answer that question using historical funnel data and predefined product heuristics.

## What It Does

### 1. Funnel Analytics

The system processes event-level user data and calculates:

- Total users entering the funnel
- Users completing each funnel stage
- Conversion rates between stages
- Drop-off severity

Example funnel:

```
App Open
   ↓
Signup Start
   ↓
Signup Complete
```

### 2. Impact Prediction

Based on the detected bottleneck and selected product change, the API predicts:

- Expected conversion uplift
- Confidence level
- Supporting rationale
- Suggested follow-up experiments

Example:

```
change_type = reduce_signup_steps
```

Output:

```
Predicted Signup Completion Improvement: +15%
Confidence: Medium
```

## Tech Stack

- Python
- FastAPI
- Pandas
- Uvicorn
- REST APIs

## API Endpoints

### Upload Analytics Data

```http
POST /upload/analytics
```

### Analyze Funnel

```http
GET /analytics/funnel
```

### Predict Product Impact

```http
POST /predict/impact?change_type=reduce_signup_steps
```

## Example Output

```json
{
  "change_type": "reduce_signup_steps",
  "predicted_impact": {
    "signup_completion_rate": "+15%"
  },
  "confidence": "medium"
}
```

## Key Learnings

While building this project, I gained hands-on experience with:

- Designing REST APIs using FastAPI
- Funnel analytics and conversion metrics
- Product experimentation frameworks
- Translating product hypotheses into measurable outcomes
- Building explainable prediction workflows

## Author

Venkatesh Saini
