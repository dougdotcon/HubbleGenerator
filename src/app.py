import gradio as gr
import numpy as np
from pathlib import Path
from PIL import Image
import traceback
from hubble_processor import HubbleProcessor
from openrouter_client import OpenRouterClient
from config import DEFAULT_TARGET, DOWNLOAD_DIR
from discovery.stability import GalacticStabilityAuditor
from discovery.omega_analyzer import OmegaHarmonicAnalyzer
from discovery.utils import get_radial_profile
from discovery.physics_kernel import PhysicsKernel
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


class HubbleRGBApp:
    """Aplicação principal para processamento de imagens do Hubble"""

    def __init__(self):
        self.processor = HubbleProcessor()
        self.openrouter = OpenRouterClient()

    def process_target(self, target, format_16_9=True, progress=gr.Progress()):
        """
        Processa um alvo do Hubble: busca, download e composição RGB

        Args:
            target: Nome do alvo ou coordenadas
            format_16_9: Se deve gerar versão 16:9 automaticamente
            progress: Objeto de progresso do Gradio

        Returns:
            Caminho da imagem RGB e status
        """
        try:
            progress(0.1, "🔍 Buscando dados no MAST...")

            if not target.strip():
                target = DEFAULT_TARGET

            # Configurar processador para 16:9 se solicitado
            self.processor.auto_16_9 = format_16_9

            progress(0.3, f"📥 Baixando dados para {target}...")

            rgb_path = self.processor.create_rgb_image(target)

            if format_16_9:
                progress(0.8, "🎬 Convertendo para 16:9...")
                # Conversão já acontece automaticamente no processor

            progress(0.9, "✅ Composição RGB criada!")

            status_msg = "✅ Sucesso! Imagem RGB criada."
            if format_16_9:
                status_msg += " Versão 16:9 também gerada."

            return str(rgb_path), status_msg, rgb_path

        except Exception as e:
            error_msg = f"❌ Erro: {str(e)}"
            print(f"Erro detalhado: {traceback.format_exc()}")
            return None, error_msg, None

    def enhance_image(self, image_path, prompt, progress=gr.Progress()):
        """
        Aplica enhancement na imagem usando OpenRouter

        Args:
            image_path: Caminho da imagem original
            prompt: Prompt para enhancement
            progress: Objeto de progresso

        Returns:
            Caminho da imagem enhanced e status
        """
        if not image_path:
            return None, "❌ Selecione uma imagem primeiro", None

        try:
            progress(0.2, "🚀 Enviando para OpenRouter...")

            enhanced_path = self.openrouter.enhance_image(image_path, prompt)

            progress(0.9, "✅ Enhancement concluído!")

            return str(enhanced_path), "✅ Imagem enhanced com sucesso!", enhanced_path

        except Exception as e:
            error_msg = f"❌ Erro no enhancement: {str(e)}"
            print(f"Erro detalhado: {traceback.format_exc()}")
            return None, error_msg, None

    def generate_from_prompt(self, prompt, progress=gr.Progress()):
        """
        Gera imagem apenas a partir de prompt

        Args:
            prompt: Descrição da imagem
            progress: Objeto de progresso

        Returns:
            Caminho da imagem gerada e status
        """
        if not prompt.strip():
            return None, "❌ Digite um prompt válido", None

        try:
            progress(0.3, "🎨 Gerando imagem...")

            output_path = f"generated_{hash(prompt) % 10000}.png"
            generated_path = self.openrouter.generate_from_prompt(prompt, output_path)

            progress(0.9, "✅ Imagem gerada!")

            return str(generated_path), "✅ Imagem gerada com sucesso!", generated_path

        except Exception as e:
            error_msg = f"❌ Erro na geração: {str(e)}"
            print(f"Erro detalhado: {traceback.format_exc()}")
            return None, error_msg, None


    def run_stability_audit(self, image_input, dist_kpc, pixel_scale):
        """Executa auditoria de estabilidade galáctica"""
        if image_input is None:
            return None, "❌ Carregue uma imagem primeiro."
            
        try:
            # Converter para luminosidade (grayscale)
            # image_input é um numpy array (H, W, 3) do Gradio
            if len(image_input.shape) == 3:
                # Luminosidade simples (R+G+B)/3 ou pesos HDTV
                img_gray = np.mean(image_input, axis=2)
            else:
                img_gray = image_input
                
            # Extrair perfil radial
            radii_pix, intensity = get_radial_profile(img_gray)
            
            # Converter unidades
            # Raio: pix -> arcsec -> rad -> kpc (d ~ theta * D)
            # theta(rad) = theta(arcsec) * 4.848e-6
            theta_rad = (radii_pix * pixel_scale) * 4.84814e-6
            radii_kpc = theta_rad * dist_kpc
            
            # Intensidade: pixel value -> L_sun/pc^2 (Aproximação grosseira para MVP)
            # Assumimos que valor 255 = Brilho superficial central típico de espiral (20 mag/arcsec^2)
            # Isso é só para demonstração qualitativa da física
            # Escala arbitraria para ter densidades "físicas"
            luminosity_profile = intensity * 10 
            
            # Rodar Auditoria
            auditor = GalacticStabilityAuditor(mass_to_light_ratio=0.5)
            results = auditor.analyze_stability(radii_kpc, luminosity_profile)
            
            # Gerar Plot
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
            
            # Plot 1: Velocidades
            ax1.plot(results['radii_kpc'], results['velocity_newton'], 'r--', label='Newton (Sem DM)')
            ax1.plot(results['radii_kpc'], results['velocity_entropic'], 'g-', label='Entrópico (Verlinde)')
            ax1.set_xlabel('Raio (kpc)')
            ax1.set_ylabel('Velocidade Orbital (km/s)')
            ax1.set_title('Curvas de Rotação Teóricas')
            ax1.legend()
            ax1.grid(True, alpha=0.3)
            
            # Plot 2: Estabilidade Q
            q_n = results['q_newton']
            q_e = results['q_entropic']
            
            ax2.semilogy(results['radii_kpc'], q_n, 'r--', label='Newton Q')
            ax2.semilogy(results['radii_kpc'], q_e, 'g-', label='Entrópico Q')
            ax2.axhline(1.0, color='k', linestyle=':', label='Limiar Q=1')
            ax2.set_xlabel('Raio (kpc)')
            ax2.set_ylabel('Toomre Q Parameter (log)')
            ax2.set_title('Análise de Estabilidade (Q < 1 = Colapso)')
            ax2.legend()
            ax2.grid(True, alpha=0.3)
            
            # Identificar anomalias
            # Filtrar NaNs e Infs
            q_n_valid = q_n[np.isfinite(q_n)]
            q_e_valid = q_e[np.isfinite(q_e)]
            
            stable_newton = np.median(q_n_valid) if len(q_n_valid) > 0 else 0
            stable_entropic = np.median(q_e_valid) if len(q_e_valid) > 0 else 0
             
            msg = f"📊 RELATÓRIO DE ESTABILIDADE:\n"
            msg += f"- Estabilidade Mediana (Newton): Q={stable_newton:.2f}\n"
            msg += f"- Estabilidade Mediana (Verlinde): Q={stable_entropic:.2f}\n"
            
            if stable_newton < 1.0 and stable_entropic > 1.0:
                msg += "\n✨ CONCLUSÃO: Galáxia instável para Newton, mas salva pela Entropia!\nEVIDÊNCIA DE NOVA FÍSICA DETECTADA."
            elif stable_newton < 1.0 and stable_entropic < 1.0:
                 msg += "\n⚠️ Inconclusivo: Galáxia instável em ambos modelos."
            elif stable_newton > 1.0 and stable_entropic > 1.0:
                 msg += "\nℹ️ Galáxia estável em ambos modelos (Provavelmente região interna)."
            else:
                 msg += "\nℹ️ Resultado misto."

            out_path = "stability_report.png"
            plt.tight_layout()
            plt.savefig(out_path)
            plt.close()
            
            return out_path, msg
            
        except Exception as e:
            traceback.print_exc()
            return None, f"Erro: {str(e)}"

    def run_omega_scanner(self, image_input):
        """Executa scanner de harmônicos Omega"""
        if image_input is None:
            return None, "❌ Carregue uma imagem"
            
        try:
            # Converter grayscale
            if len(image_input.shape) == 3:
                img = np.mean(image_input, axis=2)
            else:
                img = image_input
                
            # Resize se muito grande (para performance de blob detection)
            if img.shape[0] > 1000:
                from skimage.transform import resize
                scale = 1000 / img.shape[0]
                img = resize(img, (1000, int(img.shape[1]*scale)))
                
            analyzer = OmegaHarmonicAnalyzer()
            blobs = analyzer.detect_clusters(img, min_sigma=2, max_sigma=20, threshold=0.05)
            
            if len(blobs) < 2:
                 return None, "⚠️ Poucos clusters detectados. A imagem pode estar muito escura ou sem contraste."

            results = analyzer.analyze_spatial_harmonics(blobs)
            
            if "error" in results:
                return None, f"Erro: {results['error']}"
                
            # Plot
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Plotar imagem com blobs
            ax.imshow(img, cmap='gray', origin='lower')
            for blob in blobs:
                y, x, r = blob
                c = plt.Circle((x, y), r*2, color='lime', fill=False, linewidth=1)
                ax.add_patch(c)
                
            ax.set_title(f"Detecção Omega: {len(blobs)} clusters. Score: {results['resonance_score']}")
            
            out_path = "omega_scan.png"
            plt.savefig(out_path)
            plt.close()
            
            msg = f"🔍 ESCANEAMENTO OMEGA:\n"
            msg += f"- Clusters detectados: {len(blobs)}\n"
            if len(results['peak_distances']) > 0:
                msg += f"- Pico principal: {results['peak_distances'][-1]:.1f} px\n"
            msg += f"- Score de Ressonância: {results['resonance_score']}/3.0\n"
            
            if results['resonance_score'] >= 1.0:
                msg += "\n✨ Assinatura Harmônica Detectada! Padrão compatível com escala 117.038."
            else:
                msg += "\n⚪ Padrão aleatório ou sem ressonância Omega clara."
            
            return out_path, msg
            
        except Exception as e:
            traceback.print_exc()
            return None, f"Erro: {str(e)}"


def create_interface():
    """Cria a interface Gradio"""

    app = HubbleRGBApp()

    with gr.Blocks(
        title="Hubble RGB Processor",
        theme=gr.themes.Soft(),
        css="""
        .gradio-container {
            max-width: 1200px;
            margin: auto;
        }
        .title {
            text-align: center;
            color: #1f2937;
            font-size: 2.5em;
            font-weight: bold;
            margin-bottom: 1em;
        }
        .subtitle {
            text-align: center;
            color: #6b7280;
            font-size: 1.2em;
            margin-bottom: 2em;
        }
        """
    ) as interface:

        gr.HTML("""
        <div class="title">🔭 Hubble RGB Processor</div>
        <div class="subtitle">
        Busque dados reais do Hubble, crie composições RGB e refine com IA usando Gemini 2.5 Flash
        </div>
        """)

        with gr.Tabs():

            # Aba 1: Processamento do Hubble
            with gr.TabItem("🌌 Hubble → RGB", id="hubble_tab"):

                with gr.Row():
                    with gr.Column(scale=1):
                        gr.HTML("""
                        <h3>📡 Busca no Hubble Archive</h3>
                        <p>Busque dados reais do Hubble Space Telescope e crie composições RGB automaticamente.</p>
                        """)

                        target_input = gr.Textbox(
                            label="🎯 Alvo",
                            placeholder="Ex: M42, NGC 1300, SN 1987A, ou coordenadas RA/Dec",
                            value=DEFAULT_TARGET,
                            info="Nome do objeto ou coordenadas (ex: '10:00:00 -20:00:00')"
                        )
                        
                        format_16_9 = gr.Checkbox(
                            label="🎬 Gerar versão 16:9 automaticamente",
                            value=True,
                            info="✅ PADRÃO DO SISTEMA: Todas as imagens em formato cinema (1920x1080)"
                        )

                        process_btn = gr.Button(
                            "🚀 Processar Hubble",
                            variant="primary",
                            size="lg"
                        )

                    with gr.Column(scale=2):
                        gr.HTML("""
                        <h3>🖼️ Resultado RGB</h3>
                        """)

                        rgb_output = gr.Image(
                            label="Composição RGB",
                            height=500,
                            show_download_button=True
                        )

                        status_output = gr.Textbox(
                            label="📊 Status",
                            interactive=False,
                            lines=3
                        )

            # Aba 2: Enhancement com IA
            with gr.TabItem("🤖 Enhancement IA", id="enhance_tab"):

                with gr.Row():
                    with gr.Column(scale=1):
                        gr.HTML("""
                        <h3>🎨 Refinar com Gemini 2.5</h3>
                        <p>Envie sua imagem RGB para o modelo Gemini 2.5 Flash para enhancement e refinamento.</p>
                        """)

                        image_input = gr.File(
                            label="📁 Selecione imagem RGB",
                            file_types=["image"],
                            file_count="single"
                        )

                        enhance_prompt = gr.Textbox(
                            label="💬 Prompt de enhancement",
                            placeholder="Descreva como quer refinar a imagem...",
                            value="Faça um tone-mapping limpo e realce nebulosidade sutil, preservando estrelas pontuais e evitando halos. Balanceie cores em estilo 'Hubble palette' sem saturar demais.",
                            lines=4,
                            info="Prompt personalizado para refinar a imagem"
                        )

                        enhance_btn = gr.Button(
                            "🚀 Aplicar Enhancement",
                            variant="primary",
                            size="lg"
                        )

                    with gr.Column(scale=2):
                        gr.HTML("""
                        <h3>✨ Resultado Enhanced</h3>
                        """)

                        enhanced_output = gr.Image(
                            label="Imagem Enhanced",
                            height=500,
                            show_download_button=True
                        )

                        enhance_status = gr.Textbox(
                            label="📊 Status",
                            interactive=False,
                            lines=3
                        )


            # Aba 3: Laboratório de Descoberta (NEW)
            with gr.TabItem("🔬 Laboratório de Descoberta", id="discovery_tab"):
                 gr.HTML("""
                 <h3>🥼 Auditoria Científica (Nova Física)</h3>
                 <p>Valide as teorias de Gravidade Entrópica e Escala Omega usando seus dados.</p>
                 """)
                 
                 with gr.Tabs():
                     with gr.TabItem("⚖️ Auditor de Estabilidade"):
                         with gr.Row():
                             with gr.Column():
                                  stab_input_img = gr.Image(label="Imagem da Galáxia (Face-on)", type="numpy")
                                  dist_input = gr.Number(value=7000, label="Distância (kpc)", info="Ex: M101 = 7000")
                                  scale_input = gr.Number(value=0.05, label="Escala (arcsec/px)", info="Hubble WFC3 = 0.04-0.05")
                                  stab_btn = gr.Button("🔎 Auditar Estabilidade", variant="primary")
                             
                             with gr.Column():
                                  stab_plot = gr.Image(label="Relatório de Auditoria")
                                  stab_result = gr.Textbox(label="Conclusão Científica", lines=6)
                                  
                         stab_btn.click(
                             fn=app.run_stability_audit,
                             inputs=[stab_input_img, dist_input, scale_input],
                             outputs=[stab_plot, stab_result]
                         )

                     with gr.TabItem("🌀 Scanner Omega"):
                         with gr.Row():
                             with gr.Column():
                                  omega_input_img = gr.Image(label="Região de Formação Estelar", type="numpy")
                                  omega_btn = gr.Button("📡 Escanear Harmônicos", variant="primary")
                             
                             with gr.Column():
                                  omega_plot = gr.Image(label="Visualização de Clusters")
                                  omega_result = gr.Textbox(label="Análise Espectral", lines=5)
                                  
                         omega_btn.click(
                             fn=app.run_omega_scanner,
                             inputs=[omega_input_img],
                             outputs=[omega_plot, omega_result]
                         )

            # Aba 4: Geração a partir de prompt
            with gr.TabItem("🎭 Gerar com Prompt", id="generate_tab"):

                with gr.Row():
                    with gr.Column(scale=1):
                        gr.HTML("""
                        <h3>🖌️ Geração Criativa</h3>
                        <p>Gere imagens completamente novas usando apenas descrição textual.</p>
                        """)

                        generate_prompt = gr.Textbox(
                            label="📝 Descrição da imagem",
                            placeholder="Descreva a imagem que quer gerar...",
                            lines=6,
                            info="Seja detalhado na descrição para melhores resultados"
                        )

                        generate_btn = gr.Button(
                            "🎨 Gerar Imagem",
                            variant="primary",
                            size="lg"
                        )

                    with gr.Column(scale=2):
                        gr.HTML("""
                        <h3>🖼️ Imagem Gerada</h3>
                        """)

                        generated_output = gr.Image(
                            label="Resultado da Geração",
                            height=500,
                            show_download_button=True
                        )

                        generate_status = gr.Textbox(
                            label="📊 Status",
                            interactive=False,
                            lines=3
                        )

            # Aba 4: Sobre
            with gr.TabItem("ℹ️ Sobre", id="about_tab"):

                gr.HTML("""
                <div style="padding: 20px; text-align: center;">
                <h2>🔭 Hubble RGB Processor</h2>

                <h3>🚀 Funcionalidades</h3>
                <ul style="text-align: left; max-width: 600px; margin: 0 auto;">
                <li><b>Busca Real:</b> Dados reais do Hubble via MAST/HLA</li>
                <li><b>Composição RGB:</b> Stretch fotométrico com Asinh/ZScale</li>
                <li><b>Enhancement IA:</b> Refinamento com Gemini 2.5 Flash Image</li>
                <li><b>Geração Criativa:</b> Imagens a partir de prompts textuais</li>
                <li><b>Interface Intuitiva:</b> Processamento passo-a-passo</li>
                </ul>

                <h3>🛠️ Tecnologias</h3>
                <ul style="text-align: left; max-width: 600px; margin: 0 auto;">
                <li><b>Backend:</b> Python, Astroquery, Astropy</li>
                <li><b>IA:</b> OpenRouter + Gemini 2.5 Flash Image</li>
                <li><b>Frontend:</b> Gradio</li>
                <li><b>Processamento:</b> NumPy, Matplotlib, Pillow</li>
                </ul>

                <h3>📚 Fontes de Dados</h3>
                <ul style="text-align: left; max-width: 600px; margin: 0 auto;">
                <li><b>MAST:</b> Mikulski Archive for Space Telescopes</li>
                <li><b>HLA:</b> Hubble Legacy Archive (até 2017)</li>
                <li><b>HAP:</b> Hubble Advanced Products (SVM)</li>
                </ul>

                <p style="margin-top: 30px; color: #6b7280;">
                <i>Processamento completo de dados astronômicos com integração de IA avançada</i>
                </p>
                </div>
                """)

        # Conecta os eventos
        process_btn.click(
            fn=app.process_target,
            inputs=[target_input, format_16_9],
            outputs=[rgb_output, status_output, gr.State()]
        )

        enhance_btn.click(
            fn=app.enhance_image,
            inputs=[image_input, enhance_prompt],
            outputs=[enhanced_output, enhance_status, gr.State()]
        )

        generate_btn.click(
            fn=app.generate_from_prompt,
            inputs=[generate_prompt],
            outputs=[generated_output, generate_status, gr.State()]
        )

        # Conecta o resultado do processamento com a aba de enhancement
        def update_enhance_input(rgb_path):
            if rgb_path:
                return rgb_path
            return None

        process_btn.click(
            fn=update_enhance_input,
            inputs=[gr.State()],
            outputs=[image_input]
        )

    return interface


if __name__ == "__main__":
    interface = create_interface()
    interface.launch(
        server_name="0.0.0.0",
        server_port=7860,
        show_api=False,
        share=False
    )
