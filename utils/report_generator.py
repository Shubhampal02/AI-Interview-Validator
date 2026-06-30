import os
from datetime import datetime


def save_report(user_input, generated_topics, result):
    """
    Save interview topics and validation result to a text report.
    """

    os.makedirs("Reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"Reports/Interview_Report_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write("AI INTERVIEW TOPIC VALIDATION REPORT\n")
        file.write("=" * 60 + "\n\n")

        file.write("Candidate Details\n")
        file.write("-" * 30 + "\n")
        file.write(f"Domain      : {user_input['domain']}\n")
        file.write(f"Experience  : {user_input['experience']} years\n")
        file.write(f"Duration    : {user_input['duration']} minutes\n\n")

        file.write("Generated Interview Topics\n")
        file.write("-" * 30 + "\n")
        file.write(str(generated_topics))
        file.write("\n\n")

        file.write("Validation Result\n")
        file.write("-" * 30 + "\n")

        labels = {
            "role_relevance": "Role Relevance",
            "experience_fit": "Experience Fit",
            "skill_coverage": "Skill Coverage",
            "time_allocation": "Time Allocation",
            "specificity": "Specificity"
        }

        parameters = result.get("parameters", {})

        for key, label in labels.items():
            item = parameters.get(key, {})
            score = item.get("score", 0)
            reason = item.get("reason", "No reason provided")

            file.write(f"{label}\n")
            file.write(f"Score  : {score}/100\n")
            file.write(f"Reason : {reason}\n\n")

        file.write("=" * 60 + "\n")
        file.write(
            f"Overall Accuracy : {result.get('overall_accuracy', 0)}/100\n"
        )
        file.write(
            f"Verified         : {result.get('verified', False)}\n"
        )

    return filename