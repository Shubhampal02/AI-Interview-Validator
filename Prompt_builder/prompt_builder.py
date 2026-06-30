def build_generation_prompt(domain, experience, duration):
    """
    Builds the prompt for generating interview topics.
    """

    prompt = f"""
You are an expert AI Interview Topic Generator.

Candidate Details:
- Job Role: {domain}
- Experience: {experience} years
- Interview Duration: {duration} minutes

Generate interview topics that:
- Match the selected job role.
- Are suitable for the given experience level.
- Can be covered within the interview duration.
- Cover the important technical skills required for the role.
- Do not include explanations.
- Return only the list of interview topics.
"""

    return prompt


def build_validation_prompt(domain, experience, duration, topics):

    prompt = f"""
You are an expert AI Interview Topic Validator.

Candidate Details:
- Job Role: {domain}
- Experience: {experience} years
- Interview Duration: {duration} minutes

Generated Interview Topics:
{topics}

Evaluate the generated topics using the following parameters.

1. Role Relevance 
   - Check how closely the topics match the selected job role.


2. Experience Fit
   - Check whether the depth and complexity of the topics match the candidate's experience level.

3. Skill Coverage
   - Check whether the topics cover the core technical skills expected for this role.

4. Time Allocation
   - Check whether all topics can reasonably be covered within the given interview duration.

5. Specificity
   - Check whether the topics are specific to the job role and not generic or unrelated.

Instructions:

- Evaluate each parameter independently.
- Assign a score between 0 and 10 for each parameter.
- After each score, provide a short reason (1-2 sentences) explaining why that score was assigned.
- The reason should be specific to the generated interview topics and not generic.
- Calculate Overall Accuracy as the average of the five parameter scores.
- If Overall Accuracy is 80 or above, set "verified" to true.
- Otherwise set it to false.

Return ONLY valid JSON in the following format:

{{
    "verified": true,
    "overall_accuracy": 89,
    "Role Relevance": 90,
    "Role Relevance Reason": "The topics closely match the Python Developer role and focus on relevant technical concepts.",
    "Experience Fit": 85,
    "Experience Fit Reason": "The difficulty level is appropriate for a candidate with the specified experience.",
    "Skill Coverage": 88,
    "Skill Coverage Reason": "The topics cover the major technical skills expected for this role.",
    "Time Allocation": 80,
    "Time Allocation Reason": "The number of topics is reasonable for the allotted interview duration.",
    "Specificity": 92,
    "Specificity Reason": "The topics are focused on the selected role and avoid generic interview questions."
}}

Do not return markdown.
Do not return any explanation outside the JSON.
Return only valid JSON.
"""
    return prompt