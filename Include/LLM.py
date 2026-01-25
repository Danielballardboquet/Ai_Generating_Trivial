from typing import List
from abacusai import ApiClient

llm = ""
language = "spanish"

def LLM_mod(theme: str , questions : List[str], qnum : int) -> str:
    prompt = "Generate a csv style string in {language}, with trivial questions and answers about {name}, the themes are: {Themes}; generate {num} questions and answers".format(language = language, name=theme, num = len(questions), Themes = questions)
    client = ApiClient()
    csv = client.evaluate_prompt(prompt= prompt, llm_name= llm).content
    return csv