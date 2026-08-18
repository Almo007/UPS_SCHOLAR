import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

spanish_stopwords = stopwords.words('spanish')
stemmer = PorterStemmer()

def normalizar_y_filtrar(texto: str) -> list:
    if not isinstance(texto, str):
        return []
    texto = texto.lower()
    texto = re.sub(r'[^a-z0-9\s]', '', texto)
    tokens = texto.split()
    return [token for token in tokens if token not in spanish_stopwords]

def aplicar_stemming(lista_de_listas_tokens: list) -> list:
    return [[stemmer.stem(token) for token in doc] for doc in lista_de_listas_tokens]

def generar_snippet_resaltado(texto: str, query: str, max_longitud: int = 300) -> str:
    """
    Genera un snippet con palabras de la query resaltadas.
    """
    if not texto:
        return "Sin contenido disponible"
    
    tokens = normalizar_y_filtrar(query)
    texto_lower = texto.lower()
    snippets = []
    
    # Buscar ocurrencias de cada token
    for token in tokens:
        if len(token) > 2:
            pattern = re.compile(re.escape(token), re.IGNORECASE)
            matches = list(pattern.finditer(texto))
            
            for match in matches[:2]:  # Máximo 2 por token
                start = max(0, match.start() - 50)
                end = min(len(texto), match.end() + 50)
                
                snippet = texto[start:end]
                # Resaltar
                snippet = pattern.sub(lambda m: f"<b>{m.group(0)}</b>", snippet)
                
                if start > 0:
                    snippet = "..." + snippet
                if end < len(texto):
                    snippet = snippet + "..."
                
                snippets.append(snippet)
    
    # Si no hay coincidencias, tomar inicio
    if not snippets:
        snippet = texto[:max_longitud]
        if len(texto) > max_longitud:
            snippet = snippet + "..."
        return snippet
    
    # Unir snippets únicos
    snippets_unicos = []
    for s in snippets:
        if s not in snippets_unicos and len(s) > 10:
            snippets_unicos.append(s)
    
    resultado = " ... ".join(snippets_unicos[:2])
    
    if len(resultado) > max_longitud:
        resultado = resultado[:max_longitud] + "..."
    
    return resultado