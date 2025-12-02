import pandas as pd

dicionario = {
  "feliz": "positivo", "triste": "negativo", "bom": "positivo", "ruim": "negativo",
  "excelente": "positivo", "péssimo": "negativo", "alegre": "positivo", "deprimido": "negativo",
}

def analise_sentimento(texto):
    palavras = texto.lower().split()
    sentimentos = [dicionario.get(palavra) for palavra in palavras]
    if "negativo" in sentimentos:
        return "negativo"
    else:
        return "positivo"

corpus = ["Estou muito feliz com o excelente serviço prestado.", "O dia está ruim e me sinto triste."]
resultados = [analise_sentimento(texto) for texto in corpus]

df = pd.DataFrame({'Texto': corpus, 'Sentimento': resultados})
print(df)