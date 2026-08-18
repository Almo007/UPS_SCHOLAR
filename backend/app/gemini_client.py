"""
Cliente para Google Gemini API
"""
import google.generativeai as genai
import time
import os
from typing import List, Optional
import numpy as np

class GeminiClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY no encontrada. Configúrala en .env o pasa como parámetro")
        
        # Configurar la API de Gemini
        genai.configure(api_key=self.api_key)
        
        # Modelos
        self.model_embedding = "models/text-embedding-005" # Usamos el modelo más reciente
        self.model_chat = "models/gemini-pro"
        
    def generar_embedding(self, texto: str, task_type: str = "RETRIEVAL_DOCUMENT") -> Optional[np.ndarray]:
        """
        Genera embedding para un texto
        task_type: "RETRIEVAL_DOCUMENT" para documentos, "RETRIEVAL_QUERY" para consultas
        """
        try:
            if not texto or len(str(texto).strip()) == 0:
                texto = "documento vacio"
            
            print(f"DEBUG: Usando google-generativeai v{genai.__version__} con modelo {self.model_embedding} para task_type {task_type}")
            # Usar la API actual de Gemini
            result = genai.embed_content(
                model=self.model_embedding,
                content=texto,
                task_type=task_type
            )
            
            time.sleep(0.2)  # Rate limiting
            return np.array(result['embedding'])
            
        except Exception as e:
            error_msg = str(e).upper()
            print(f"Error generando embedding para el texto: {e}")
            if "API_KEY" in error_msg or "PERMISSION_DENIED" in error_msg:
                raise ValueError(f"Error de autenticación con la API de Gemini. Verifica tu GOOGLE_API_KEY. Detalle: {e}")
            return None
    
    def generar_embeddings_lote(self, textos: List[str], task_type: str = "RETRIEVAL_DOCUMENT", batch_size: int = 100) -> Optional[np.ndarray]:
        """
        Genera embeddings para múltiples textos (en lotes eficientes)
        """
        all_embeddings = []
        
        # Medir tiempo total de generación
        import time
        start_time_total = time.time()

        # Limpiar textos vacíos para evitar errores en la API
        textos_limpios = [t if t and str(t).strip() else "documento vacio" for t in textos]

        for i in range(0, len(textos_limpios), batch_size):
            lote = textos_limpios[i:i + batch_size]
            try:
                print(f"  Procesando lote de embeddings: {i+1}-{min(i+batch_size, len(textos_limpios))}/{len(textos_limpios)}")
                
                print(f"DEBUG: Usando google-generativeai v{genai.__version__} con modelo {self.model_embedding} para task_type {task_type} (lote)")
                # Llamada a la API en lote
                result = genai.embed_content(
                    model=self.model_embedding,
                    content=lote,
                    task_type=task_type
                )
                
                all_embeddings.extend(result['embedding'])
                
                # Rate limiting por lote, no por documento. 1 segundo es conservador.
                time.sleep(1) 
                
            except Exception as e:
                print(f"Error en el lote que empieza en el documento {i}: {e}")
                # Si un lote falla, llenamos con vectores de ceros para mantener la correspondencia de índices
                num_fallidos = len(lote)
                # NOTA: La dimensión 768 es para text-embedding-004. Ajustar si el nuevo modelo tiene otra.
                all_embeddings.extend([np.zeros(768).tolist()] * num_fallidos)
                
                error_msg = str(e).upper()
                if "API_KEY" in error_msg or "PERMISSION_DENIED" in error_msg:
                    print("\nError fatal: Problema con la API Key de Gemini. Abortando la generación de embeddings.")
                    return None
        
        elapsed_total_time = time.time() - start_time_total
        print(f"✓ Tiempo total generación de embeddings con LLM: {elapsed_total_time:.2f} segundos")
        if textos:
            print(f"  Promedio por documento: {elapsed_total_time/len(textos):.3f} segundos")
        
        return np.array(all_embeddings) if all_embeddings else None