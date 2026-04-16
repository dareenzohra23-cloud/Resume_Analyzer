from prompts.explanation_prompt import explanation_prompt
from chains.llm import llm

explanation_chain = explanation_prompt | llm
