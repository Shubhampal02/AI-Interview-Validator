import json
import re


def validate_response(response):
    """
    Convert the LLM response into the format expected by main.py
    """

    # If response is a string, convert it to dict
    if isinstance(response, str):
        match = re.search(r"\{.*\}", response, re.DOTALL)
        if match:
            response = json.loads(match.group())
        else:
            return {
                "verified": False,
                "overall_accuracy": 0,
                "parameters": {}
            }

    return {
        "verified": response.get("verified", False),
        "overall_accuracy": response.get(
            "overall_accuracy",
            response.get("Overall Accuracy", 0)
        ),
        "parameters": {
            "role_relevance": {
                "score": response.get("Role Relevance", 0),
                "reason": response.get(
                    "Role Relevance Reason",
                    "No reason provided by LLM."
                )
            },
            "experience_fit": {
                "score": response.get("Experience Fit", 0),
                "reason": response.get(
                    "Experience Fit Reason",
                    "No reason provided by LLM."
                )
            },
            "skill_coverage": {
                "score": response.get("Skill Coverage", 0),
                "reason": response.get(
                    "Skill Coverage Reason",
                    "No reason provided by LLM."
                )
            },
            "time_allocation": {
                "score": response.get("Time Allocation", 0),
                "reason": response.get(
                    "Time Allocation Reason",
                    "No reason provided by LLM."
                )
            },
            "specificity": {
                "score": response.get("Specificity", 0),
                "reason": response.get(
                    "Specificity Reason",
                    "No reason provided by LLM."
                )
            }
        }
    }