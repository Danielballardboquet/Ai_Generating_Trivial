from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.patches as pc
import numpy as np
import os
from typing import List

def Text2Image(questions :  List[List[tuple[str,str]]], name : str, file_path: str, num : int, colors :List[str], card_color : str, background_color : str, t_margin: float,l_margin: float) -> None:
    for p, quest in enumerate(questions):

        circles = []
        text = []

        fig, ax = plt.subplots() 

        ax.add_patch(pc.Rectangle([0,0],1,1,linewidth=10, edgecolor=card_color, facecolor=background_color))
        ax.add_patch(pc.Rectangle([0.02,0.03],0.96,0.94,linewidth=2, edgecolor=card_color, facecolor='none'))

        for k, color in enumerate(colors):
            circles.append(plt.Circle((0.1, k*(t_margin-l_margin)/num+l_margin), 0.05, facecolor=color,edgecolor="k"))
            if len(quest[k][0]) > 50:
                t = quest[k][1][:20]+"/n"+quest[k][1][20:]
                text.append(ax.text(0.2, k*(t_margin-l_margin)/num+l_margin-0.05, quest[k][0][50:]))
                text.append(ax.text(0.2, k*(t_margin-l_margin)/num+l_margin, quest[k][0][:50]+"-"))
            else:
                t = quest[k][1]
                text.append(ax.text(0.2, k*(t_margin-l_margin)/num+l_margin-0.025, quest[k][0]))

        for k,i in enumerate(circles):
            ax.add_patch(i)
    

        ax.set_axis_off()

        plt.savefig(file_path + f"card_{p+1}_quest.png")

        circles = []
        text = []

        fig, ax = plt.subplots()   

        circles = []
        text = []

        fig, ax = plt.subplots() 

        ax.add_patch(pc.Rectangle([0,0],1,1,linewidth=10, edgecolor=card_color, facecolor=background_color))
        ax.add_patch(pc.Rectangle([0.02,0.03],0.3,0.94,linewidth=3, color=card_color))
        ax.add_patch(pc.Rectangle([0.33,0.03],0.65,0.94,linewidth=2, edgecolor=card_color, facecolor='none'))

        a = (1-len(f"Trivial {name}")*25/720)/2
        ax.text(0.15, a,f"Trivial {name}", size = 20, rotation= "vertical",color=background_color)
    
        for k, color in enumerate(colors):
            circles.append(plt.Circle((0.4, k*(t_margin-l_margin)/num+l_margin), 0.05, facecolor=color,edgecolor="k"))
            if len(quest[k][1]) > 30:
                t = quest[k][1][:20]+"/n"+quest[k][1][20:]
                text.append(ax.text(0.5, k*(t_margin-l_margin)/num+l_margin-0.05, quest[k][1][30:]))
                text.append(ax.text(0.5, k*(t_margin-l_margin)/num+l_margin, quest[k][1][:30]+"-"))
            else:
                t = quest[k][1]
                text.append(ax.text(0.5, k*(t_margin-l_margin)/num+l_margin-0.025, quest[k][1]))

        for k,i in enumerate(circles):
            ax.add_patch(i)
    
    
        ax.set_axis_off()
        plt.savefig(file_path + f"card_{p+1}_ans.png")

        img = Image.open(file_path + f"card_{p+1}_ans.png")
        img = np.array(img)[60:img.size[1]-55,80:img.size[0]-65]
        img = Image.fromarray(img)
        img.save(file_path + f"card_{p+1}_ans.png")

        img = Image.open(file_path + f"card_{p+1}_quest.png")
        img = np.array(img)[60:img.size[1]-55,80:img.size[0]-65]
        img = Image.fromarray(img)
        img.save(file_path + f"card_{p+1}_quest.png")

        img = np.array(Image.open(file_path + f"card_{p+1}_quest.png"))
        img2 = np.array(Image.open(file_path + f"card_{p+1}_ans.png"))
        img_tot = np.concatenate((img,img2), axis= 0)
        img = Image.fromarray(img_tot)
        img.save(file_path + f"card_{p+1}.png")

        os.remove(file_path + f"card_{p+1}_quest.png")
        os.remove(file_path + f"card_{p+1}_ans.png")