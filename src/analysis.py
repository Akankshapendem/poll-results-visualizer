def get_summary(df):
    summary = {}

    summary["total_responses"] = len(df)

    summary["avg_study_hours"] = round(df["Study_Hours"].mean(), 2)

    summary["most_common_learning"] = df["Preferred_Learning"].mode()[0]

    summary["high_satisfaction_ratio"] = round(
        (df["Satisfaction"] == "High").mean() * 100, 2
    )

    return summary


def cross_analysis(df):
    # Example insight: Study hours vs satisfaction
    return df.groupby("Satisfaction")["Study_Hours"].mean()