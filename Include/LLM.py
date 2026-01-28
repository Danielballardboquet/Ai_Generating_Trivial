from typing import List
from abacusai import ApiClient

llm = "LLAMA3_1_8B"
language = "spanish"

def LLM_mod(theme: str , questions : List[str], qnum : int, key: str) -> str:
    prompt = """Generate a csv (theme, question,answer) style string in {language}, with a number of {num} trivial questions and answers about {name}, the themes are: {Themes}; generate {num} number of questions and answers. Use /l when start and finish the csv file, example: 
'/ltheme,question,answer
theme1,question1,answer1
.../l' """.format(language = language, name=theme, num = qnum, Themes = questions)
    client = ApiClient(key)
    csv = client.evaluate_prompt(prompt=prompt, llm_name= llm, max_tokens= None).content
    if len(csv.split("/l")[-2]) == 0:
        raise("Error with the LLM model, try again")
    return csv.split("/l")[-2]