from langchain_core.prompts import PromptTemplate

scoring_prompt = PromptTemplate(
    input_variables=["match_data"],
    template="""
Give a score from 0 to 100 based on:

- Skill match
- Experience
- Tools

Match Data:
{match_data}

Return only number:
"""
)
