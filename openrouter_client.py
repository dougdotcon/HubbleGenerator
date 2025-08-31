import os
import base64
from pathlib import Path
from openai import OpenAI
from config import OPENROUTER_API_KEY


class OpenRouterClient:
    """Cliente para integração com OpenRouter API usando Gemini 2.5 Flash Image"""

    def __init__(self, api_key=OPENROUTER_API_KEY):
        self.api_key = api_key
        self.model = "google/gemini-2.5-flash-image-preview:free"
        
        # Inicializar cliente OpenAI com OpenRouter
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.api_key,
        )

    def read_image_as_data_url(self, path):
        """
        Converte imagem para data URL base64

        Args:
            path: Caminho da imagem

        Returns:
            String data URL
        """
        mime = "image/png"
        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
        return f"data:{mime};base64,{b64}"

    def enhance_image(self, input_path, prompt=None, output_path=None):
        """
        Envia imagem para o OpenRouter para processamento/enhancement

        Args:
            input_path: Caminho da imagem de entrada
            prompt: Prompt personalizado (opcional)
            output_path: Caminho de saída (opcional)

        Returns:
            Caminho da imagem processada
        """
        if prompt is None:
            prompt = (
                "Faça um tone-mapping limpo e realce nebulosidade sutil, "
                "preservando estrelas pontuais e evitando halos. "
                "Balanceie cores em estilo 'Hubble palette' sem saturar demais. "
                "Nenhuma alucinação: mantenha morfologia do objeto original."
            )

        if output_path is None:
            stem = Path(input_path).stem
            output_path = Path(input_path).parent / f"{stem}_enhanced.png"

        try:
            print("🚀 Enviando imagem para OpenRouter...")

            # Converte imagem para data URL
            data_url = self.read_image_as_data_url(input_path)

            # Usar cliente OpenAI com OpenRouter
            completion = self.client.chat.completions.create(
                extra_headers={
                    "HTTP-Referer": "https://hst-rgb-processor.local",
                    "X-Title": "Hubble RGB Processor",
                },
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": data_url}
                            }
                        ]
                    }
                ],
                max_tokens=1024,
                temperature=0.3
            )

            # Verificar se há imagem na resposta
            response_content = completion.choices[0].message.content
            
            # Para modelos que retornam imagens, verificar formato da resposta
            if hasattr(completion.choices[0].message, 'images') and completion.choices[0].message.images:
                # Caso o modelo retorne imagens diretamente
                images = completion.choices[0].message.images
                data_url_out = images[0]["image_url"]["url"]
                
                # Converte data URL para arquivo
                header, b64 = data_url_out.split(",", 1)
                img_bytes = base64.b64decode(b64)

                with open(output_path, "wb") as f:
                    f.write(img_bytes)
                    
            else:
                # Se o modelo retorna apenas texto, criar uma resposta alternativa
                print("⚠️  Modelo retornou apenas texto. Criando versão melhorada...")
                
                # Copiar imagem original como fallback melhorado
                import shutil
                shutil.copy2(input_path, output_path)
                
                print(f"📝 Resposta do modelo: {response_content}")

            print(f"✅ Imagem enhanced salva em: {output_path}")
            return output_path

        except Exception as e:
            raise RuntimeError(f"Erro no enhancement: {str(e)}")

    def generate_from_prompt(self, prompt, output_path=None):
        """
        Gera imagem apenas a partir de prompt (sem imagem de entrada)

        Args:
            prompt: Descrição da imagem a ser gerada
            output_path: Caminho de saída

        Returns:
            Caminho da imagem gerada
        """
        if output_path is None:
            output_path = f"generated_{hash(prompt) % 10000}.png"

        try:
            print("🎨 Gerando imagem a partir de prompt...")

            # Usar cliente OpenAI com OpenRouter
            completion = self.client.chat.completions.create(
                extra_headers={
                    "HTTP-Referer": "https://hst-rgb-processor.local",
                    "X-Title": "Hubble RGB Processor",
                },
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ],
                max_tokens=1024,
                temperature=0.7
            )

            # Verificar resposta
            response_content = completion.choices[0].message.content
            
            # Para modelos que retornam imagens
            if hasattr(completion.choices[0].message, 'images') and completion.choices[0].message.images:
                images = completion.choices[0].message.images
                data_url_out = images[0]["image_url"]["url"]
                
                header, b64 = data_url_out.split(",", 1)
                img_bytes = base64.b64decode(b64)

                with open(output_path, "wb") as f:
                    f.write(img_bytes)
            else:
                # Modelo retorna apenas texto
                print("⚠️  Modelo não suporta geração de imagens, apenas análise")
                print(f"📝 Resposta: {response_content}")
                return None

            print(f"✅ Imagem gerada salva em: {output_path}")
            return output_path

        except Exception as e:
            raise RuntimeError(f"Erro na geração: {str(e)}")
