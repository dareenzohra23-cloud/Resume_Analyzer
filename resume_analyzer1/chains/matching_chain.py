from prompts.matching_prompt import matching_prompt
from chains.llm import llm

matching_chain = matching_prompt | llm
