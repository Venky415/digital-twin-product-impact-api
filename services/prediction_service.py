from services.funnel_service import compute_funnel

def predict_impact(change_type: str):
    funnel_data = compute_funnel()

    if "error" in funnel_data:
        return funnel_data

    funnel = funnel_data["funnel"]
    conversion = funnel_data["conversion_rates"]
    total_users = funnel_data["total_users"]

    # ✅ ALWAYS initialize prediction FIRST
    prediction = {
        "change_type": change_type,
        "predicted_impact": {},
        "confidence": "low",
        "data_support": {
            "total_users": total_users,
            "drop_off_severity": "unknown"
        },
        "reasoning": "",
        "llm_reasoning": {},
        "suggested_experiments": []
    }

    # --------------------------------------------------
    # Rule: Reduce signup steps
    # --------------------------------------------------
    if change_type == "reduce_signup_steps":
        current_rate = conversion.get("signup_start_to_signup_complete", 0)

        prediction["data_support"]["drop_off_severity"] = (
            "high" if current_rate < 60 else "medium"
        )

        prediction["predicted_impact"] = {
            "signup_completion_rate": "+15%"
        }

        prediction["confidence"] = "medium" if total_users >= 100 else "low"

        prediction["reasoning"] = (
            "High drop-off detected between signup_start and signup_complete. "
            "Reducing steps typically improves completion."
        )

        prediction["llm_reasoning"] = {
            "explanation": (
                "The prediction is based on observed user behavior in the signup funnel. "
                "The system detected a high drop-off and used historical heuristics."
            ),
            "assumptions": [
                "User intent remains consistent after the change",
                "No external factors change during the experiment",
                "Analytics data is representative of real user behavior"
            ]
        }

        prediction["suggested_experiments"] = [
            "A/B test reduced signup steps vs current flow",
            "Test Google or Apple SSO to reduce friction",
            "Measure time-to-complete signup as a secondary metric"
        ]

    else:
        prediction["reasoning"] = "No prediction rules defined for this change type."

    return prediction
