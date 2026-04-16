from prompts.extraction_prompt import extraction_prompt
from chains.llm import llm

extraction_chain = extraction_prompt | llm
