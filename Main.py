import numpy as np
import csv
from io import StringIO
import os
import argparse 
from Include.Text2Image import Text2Image
from Include.LLM import LLM_mod

from typing import List

arg = argparse.ArgumentParser()
arg.add_argument("name", help= "Name of the trivial")
arg.add_argument("-f","--file_path", required=False, default="./", help= "Path for saving")
arg.add_argument("-q", "--questions", nargs='*', required=True,help="Questions")
arg.add_argument("-n", "-num" ,required=True, help="Layout color, RGB or Matplotlib color")
arg.add_argument("-cc","--card_color",default="darkblue",required=False, help="Layout color, RGB or Matplotlib color")
arg.add_argument("-bc","--back_color",default="white",required=False, help="Background color, RGB or Matplotlib color")
arg.add_argument("-c", "--colors", nargs='*', default=["darkblue", "sienna", "gold", "plum", "forestgreen", "orange"], required=False,help="Color per field, RGB or matplotlib color")

args = arg.parse_args()



try:
    os.mkdir(args.file_path + args.name)
except:
    None

file_path = args.file_path + args.name + "/"
questions = args.questions

fich = LLM_mod(args.name, questions, args.n)

f = StringIO(fich)
reader = csv.reader(f, delimiter=',')

card_color = args.card_color
background_color = args.back_color
colors = args.colors #["darkblue", "sienna", "gold", "plum", "forestgreen"]
name = args.name
num = len(args.colors)

dic = {}
for i in reader:
    try:
        dic[i[0]].append((i[1], i[2]))
    except:
        dic[i[0]] = []
        dic[i[0]].append((i[1], i[2]))

questions = []
for j in range(120):
    quest = []
    for i in list(dic.keys())[1:]:
        quest.append(dic[i][j])
    questions.append(quest)

Text2Image(questions, name, file_path, num, colors, card_color, background_color)



    



