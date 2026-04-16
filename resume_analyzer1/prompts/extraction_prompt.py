from langchain_core.prompts import PromptTemplate

extraction_prompt = PromptTemplate(
    input_variables=["resume"],
    template="""
You are a resume parser. Extract the following from the resume below.

Return EXACTLY in this format:
Skills: <comma separated list>
Tools: <comma separated list>
Experience: <number> years

Resume:
{resume}
"""
)
