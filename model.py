def predict_performance(study, attendance, marks, assignments):
    score = (study * 10) + attendance + marks + (assignments * 5)

    if score >= 250:
        return (
            "PASS",
            90,
            "A",
            "Excellent work! Keep aiming high 🚀",
            "Maintain consistency and revise weekly."
        )
    elif score >= 200:
        return (
            "PASS",
            75,
            "B",
            "Good job! You are improving 👍",
            "Practice previous papers and manage time."
        )
    elif score >= 150:
        return (
            "PASS",
            65,
            "C",
            "You can do better 💪",
            "Increase study hours and focus on weak topics."
        )
    else:
        return (
            "FAIL",
            60,
            "F",
            "Don't give up ❤️",
            "Study daily, revise basics, ask doubts, reduce distractions."
        )