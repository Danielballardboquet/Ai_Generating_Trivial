import numpy as np
import csv
from io import StringIO
import os
import argparse 
from Include.Text2Image import Text2Image
from Include.LLM import LLM_mod

from typing import List

arg = argparse.ArgumentParser()
arg.add_argument("name", help= "Name of the trivial, must me the global theme")
arg.add_argument("-f","--file_path", required=False, default="./", help= "Path for saving")
arg.add_argument("-q", "--questions", nargs='*', required=True,help="Field of themes of the questions, examples: 'history,sports,maths, etc '")
arg.add_argument("-n", "-num" ,required=True, type=int ,help="Number of question that will be generated")
arg.add_argument("-k", "-key" ,required=True, help="Ai API key")
arg.add_argument("-cc","--card_color",default="darkblue",required=False, help="Layout color, RGB or Matplotlib color")
arg.add_argument("-bc","--back_color",default="white",required=False, help="Background color, RGB or Matplotlib color")
arg.add_argument("-c", "--colors", nargs='*', default=["darkblue", "sienna", "gold", "plum", "forestgreen", "orange"], required=False,help="Color per field, list of RGB or matplotlib color, must me equal to the number of themes")
arg.add_argument("-tm", "--top_margin", default= 1.04, type=int, help="Value that represent the top margin, default 1.04")
arg.add_argument("-bm", "--bottom_margin", default= 0.1, type=int, help="Value that represent the bottom margin, default 0.1")
arg.add_argument("-t", "--test", action="store_true", help="Print a card for testing without calling the Ai API")

args = arg.parse_args()

file_path = args.file_path + args.name + "/"
questions = args.questions
card_color = args.card_color
background_color = args.back_color
colors = args.colors #["darkblue", "sienna", "gold", "plum", "forestgreen"]
num = len(args.colors)
top_margin = args.top_margin
bottom_margin = args.bottom_margin
test = args.test

if test:
    try:
        os.mkdir(args.file_path + args.name)
    except:
        None
    questions = [[(f'Question_{i+1}', f'Answer_{i+1}') for i in range(len(colors))]]
    Text2Image(questions, "test", file_path, num, colors, card_color, background_color,top_margin,bottom_margin)
    exit()

if len(args.colors) != len(args.questions):
    print("The questions (of lenght {}) must be the same len as colors (of lenght {}) )".format(len(args.questions), len(args.colors)))
    exit()


try:
    os.mkdir(args.file_path + args.name)
except:
    None


fich = LLM_mod(args.name, questions, args.n*len(args.questions), args.k)

f = StringIO(fich)
reader = csv.reader(f, delimiter=',')

name = args.name
dic = {}
for i in reader:
    try:
        dic[i[0]].append((i[1], i[2]))
    except:
        dic[i[0]] = []
        dic[i[0]].append((i[1], i[2]))

questions = []
l = len(dic[list(dic.keys())[1]])

for j in range(l):
    quest = []
    for i in list(dic.keys())[1:]:
        quest.append(dic[i][j])
    questions.append(quest)

Text2Image(questions, name, file_path, num, colors, card_color, background_color,top_margin,bottom_margin)



    



