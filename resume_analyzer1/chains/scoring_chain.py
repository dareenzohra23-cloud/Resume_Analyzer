from prompts.scoring_prompt import scoring_prompt
from chains.llm import llm

scoring_chain = scoring_prompt | llm
