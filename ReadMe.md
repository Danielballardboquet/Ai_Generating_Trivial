# Trivial generado por IA

## Setup

Para instalar los requerimientos del programa se necesitará un interpretador de python intalado en el ordenador, para las librerias será necesario instalarlas mediante el siguiente comando: 

``` 
pip install -r requirements.txt
```

## Argumentos

Al hacer un barra help sobre el programa, mediante el siguiente comando:

~~~shell
python Main.py -h
~~~

Saldrá el siguiente mensaje en pantalla:

~~~shell
positional arguments:
  name                  Name of the trivial

options:
  -h, --help            show this help message and exit
  -f, --file_path FILE_PATH
                        Path for saving
  -q, --questions [QUESTIONS ...]
                        Questions
  -n, -num N            Number of question that will be generated
  -k, -key K            Layout color, RGB or Matplotlib color
  -cc, --card_color CARD_COLOR
                        Layout color, RGB or Matplotlib color
  -bc, --back_color BACK_COLOR
                        Background color, RGB or Matplotlib color
  -c, --colors [COLORS ...]
                        Color per field, RGB or matplotlib color
  -tm, --top_margin TOP_MARGIN
                        Background color, RGB or Matplotlib color
  -bm, --bottom_margin BOTTOM_MARGIN
                        Background color, RGB or Matplotlib color
  -t, --test
~~~
Vamos a desglosar estos comandos en terminos de como se utilizan y cuales son sus efectos:

* **Name**: El nombre del trivial; se situará en la parte trasera de la carta, y además se utilizará para generar las preguntas y respuestas actuando como tematica del trivial. Por ejemplo, en un trvial convencional el nombre seria cultura general.

* **File path**: El fichero en el que se quiera guardar cada una de las cartas. El programa generará un directorio con el nombre del trivial y guardará las cartas numeradas en formato carta_n

* **Questions**: La tematica de cada uno de los campos de cada una de las preguntas, por ejemplo en el trivial clasico, podrian ser la geogrfia, historia, ciencias naturales, etc
* **Number**: Numero de cartas que se quieren generar. En cantidades muy altas puede llegar a fallar.
* **Key**: El hash que se utiliza a llamar al LLM.
* **Back color**: Color del fondo de la carta, el predefinido es blanco.
* **Card color**: Color de los detalles de la carta, el predefinido es el azul.
* **Color**: Color asociado a cada uno de las tematicas indicadas en el apartado de *Questions*. Si el numero de colores no es igual al numero de tematica, el programa no se ejecutará.
* **Top margin**: El margen superior en el que estan las preguntas. No modificar.
* **Bottom margin**: El margen inferios en el que estan las preguntas. No modificar.
* **Test**: No requiere argumento, indica si se quiere ejecutar una prueba sin llamar al LLM, generando una carta de prueba.
## API

El programa utiliza la APi de (Abacus Ai)[]. Si se quisiera utilizar otra Api, seria necesario cambiar el cliente que se encuentra en el archivo Include/LLM.py, y en concreto los siguientes comandos por las versiones de la API deseada:

~~~python
def LLM_mod(theme: str , questions : List[str], qnum : int, key: str) -> str:
    prompt = """Generate a csv (theme, question,answer) style string in {language}, with a number of {num} trivial questions and answers about {name}, the themes are: {Themes}; generate {num} number of questions and answers. Use /l when start and finish the csv file, example: 
    '/ltheme,question,answer
    theme1,question1,answer1
    .../l' """.format(language = language, name=theme, num = qnum, Themes = questions)
    
--->client = ApiClient(key)
--->csv = client.evaluate_prompt(prompt=prompt, llm_name= llm, max_tokens= None).content

    if len(csv.split("/l")[-2]) == 0:
        raise("Error with the LLM model, try again")
    return csv.split("/l")[-2]
~~~

