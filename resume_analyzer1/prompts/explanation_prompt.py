from langchain_core.prompts import PromptTemplate

explanation_prompt = PromptTemplate(
    input_variables=["score", "match_data"],
    template="""
You are a hiring manager writing a candidate evaluation report.

Based on the score and match data, write a short explanation.

Return EXACTLY in this format:
Strengths: <one sentence>
Weaknesses: <one sentence>
Recommendation: <one of: Strong Hire / Hire / Maybe / Reject>

Score: {score}
Match Data:
{match_data}
"""
)
