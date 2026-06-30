import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Input_handler.input_handler import collect_input
from Prompt_builder.prompt_builder import (
    build_generation_prompt,
    build_validation_prompt
)
from LLM_client.llm_client import (
    generate_topics,
    validate_topics
)
from Validator.validator import validate_response
from utils.report_generator import save_report

def main():

    # Collect input
    user_input = collect_input()

    domain = user_input["domain"]
    experience = user_input["experience"]
    duration = user_input["duration"]
    show_topics = input("\nDo you want to see the generated interview topics? (y/n): ").strip().lower()
    print("\nGenerating interview topics...")

    generation_prompt = build_generation_prompt(
        domain,
        experience,
        duration,
    )

    generated_topics = generate_topics(generation_prompt)
    if show_topics == "y":
       print("=" * 60)
       print(generated_topics)
       print("\nGenerated Interview Topics")
       print("=" * 60)
    print("Topics generated successfully.")
    print("Validating topics...\n")

    validation_prompt = build_validation_prompt(
        domain,
        experience,
        duration,
        generated_topics
    )
    
    validation_result = validate_topics(validation_prompt)
    
    
   
    result = validate_response(validation_result)
    if result is None:
        print("Error: validate_response() returned None.")
        return
    parameters = result.get("parameters", {})

    labels = {
        "role_relevance": "Role Relevance",
        "experience_fit": "Experience Fit",
        "skill_coverage": "Skill Coverage",
        "time_allocation": "Time Allocation",
        "specificity": "Specificity"
    }

    print("\nParameter Scores")
    print("=" * 60)

    for key, label in labels.items():
        item = parameters.get(key, {"score": 0, "reason": "Not provided"})

        score = item.get("score", 0) / 10
        reason = item.get("reason", "No reason provided")

        print(f"{label:20}: {score:.1f} / 10")
        print(f"{'Reason':20}: {reason}\n")

    print("\n" + "=" * 60)
    print("INTERVIEW TOPIC VALIDATION")
    print("=" * 60)

    status = "VERIFIED" if result["verified"] else "NOT VERIFIED"
    
    print(f"Status             : {status}")
    overall_accuracy = result.get("overall_accuracy", result.get("Overall Accuracy", 0))
    print(f"Overall Accuracy   : {overall_accuracy / 10:.1f} / 10")
    print("=" * 60)

    report_path = save_report(
        user_input,
        generated_topics,
        result
)

    print(f"\nReport saved successfully!")
    print(f"Location: {report_path}")

if __name__ == "__main__":
    main()