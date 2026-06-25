import os
from weasyprint import HTML

# HTML optimizado con Flexbox para garantizar que los textos no se superpongan
html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <style>
        @page {
            size: 1280px 720px;
            margin: 0;
        }
        * { box-sizing: border-box; }
        body {
            margin: 0;
            padding: 0;
            background-color: #0a0a0a;
            color: #f0f0f0;
            font-family: 'Helvetica', 'Arial', sans-serif;
        }
        .slide {
            width: 1280px;
            height: 720px;
            padding: 70px 90px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            page-break-after: always;
            break-after: page;
            position: relative;
            overflow: hidden;
            border: 2px solid #1a1a1a;
        }
        /* Decoración Neón */
        .slide::before {
            content: "";
            position: absolute;
            top: 20px; left: 20px; right: 20px; bottom: 20px;
            border: 1px solid rgba(57, 255, 20, 0.15);
            pointer-events: none;
        }
        
        /* Títulos */
        .title-container { margin-bottom: 40px; }
        .main-title {
            font-size: 55pt;
            font-weight: bold;
            text-transform: uppercase;
            line-height: 1.1;
            margin: 0;
        }
        .main-title span { color: #39FF14; }
        .slide-subtitle {
            font-size: 20pt;
            color: #39FF14;
            font-family: monospace;
            margin-top: 15px;
        }

        /* Cuerpo de texto */
        .content-area {
            flex-grow: 1;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
        }
        .text-body {
            font-size: 24pt;
            line-height: 1.5;
            color: #d1d1d1;
        }
        
        /* Cajas de Resalte */
        .highlight-box {
            background-color: rgba(57, 255, 20, 0.05);
            border-left: 6px solid #39FF14;
            padding: 30px;
            margin-top: 30px;
        }
        .highlight-box.blue-theme {
            background-color: rgba(0, 195, 255, 0.05);
            border-left: 6px solid #00c3ff;
        }
        .highlight-label {
            font-family: monospace;
            font-size: 18pt;
            color: #39FF14;
            margin-bottom: 15px;
            font-weight: bold;
        }
        .blue-theme .highlight-label { color: #00c3ff; }

        /* Sello Final */
        .footer-seal {
            margin-top: 20px;
            background-color: #111;
            border: 1px solid #39FF14;
            padding: 40px;
            border-radius: 12px;
            text-align: center;
        }
        .seal-name {
            font-size: 36pt;
            font-weight: bold;
            margin-bottom: 15px;
            color: #fff;
        }
        .seal-line-1 { font-family: monospace; color: #39FF14; font-size: 18pt; margin-bottom: 8px; }
        .seal-line-2 { font-family: monospace; color: #888; font-size: 16pt; }

        .footer-tag {
            position: absolute;
            bottom: 35px;
            left: 90px;
            font-size: 14pt;
            color: #555;
            font-family: monospace;
        }
    </style>
</head>
<body>

    <div class="slide" style="align-items: center; text-align: center;">
        <div class="title-container" style="margin-top: 60px;">
            <h1 class="main-title">HUMAN <span style="color: #fff;">VS</span> <br><span>AUTOMATED</span> EVALUATION</h1>
            <div class="slide-subtitle">>> Balancing Throughput and Ground Truth in LLMs</div>
        </div>
        <div class="text-body" style="font-family: monospace; color: #888; margin-top: 40px;">
            [ LLM-as-a-Judge vs. Golden Datasets ]
        </div>
        <div class="footer-tag">Eduardo Leiva | AI Infrastructure & Quality</div>
    </div>

    <div class="slide">
        <div class="title-container">
            <h1 class="main-title" style="font-size: 40pt;">The Evaluation <span>Dilemma</span></h1>
        </div>
        <div class="content-area">
            <div class="text-body">
                A medida que los Modelos Fundacionales escalan en producción, el testing manual se vuelve un cuello de botella inmanejable. 
                <br><br>
                Sin embargo, delegar la evaluación 100% a otro LLM introduce sesgos algorítricos (LLM self-preference). La arquitectura óptima requiere una orquestación precisa de ambas fuerzas.
            </div>
        </div>
        <div class="footer-tag">Eduardo Leiva | AI Infrastructure & Quality</div>
    </div>

    <div class="slide">
        <div class="title-container">
            <h1 class="main-title" style="font-size: 40pt;">1. Automated <span>(Throughput)</span></h1>
            <div class="slide-subtitle">[ LLM-as-a-Judge ]</div>
        </div>
        <div class="content-area">
            <div class="text-body">
                Provee la escala y velocidad (Throughput) necesarias para validar miles de outputs en pipelines de CI/CD.
            </div>
            <div class="highlight-box">
                <div class="highlight-label">>> ARCHITECTURAL VALUE:</div>
                <div class="text-body" style="font-size: 20pt;">
                    • Ejecución de métricas determinísticas (JSON schema validation).<br>
                    • Pruebas masivas de regresión para cada nuevo PR/Commit.<br>
                    • Detección inmediata de regresión semántica a gran escala.
                </div>
            </div>
        </div>
        <div class="footer-tag">Eduardo Leiva | AI Infrastructure & Quality</div>
    </div>

    <div class="slide">
        <div class="title-container">
            <h1 class="main-title" style="font-size: 40pt; color: #00c3ff;">2. Human Evaluation</h1>
            <div class="slide-subtitle" style="color: #00c3ff;">[ The Gold Standard ]</div>
        </div>
        <div class="content-area">
            <div class="text-body">
                El humano no compite en velocidad; aporta la verdad inobjetable. Calibra la rúbrica que el modelo evaluador seguirá ciegamente.
            </div>
            <div class="highlight-box blue-theme">
                <div class="highlight-label">>> ARCHITECTURAL VALUE:</div>
                <div class="text-body" style="font-size: 20pt;">
                    • Construcción curada de "Golden Datasets".<br>
                    • Rubric Calibration: Enseñar al LLM-Juez cómo debe juzgar.<br>
                    • Resolución de Edge Cases ambiguos del mundo real (HITL).
                </div>
            </div>
        </div>
        <div class="footer-tag">Eduardo Leiva | AI Infrastructure & Quality</div>
    </div>

    <div class="slide">
        <div class="title-container">
            <h1 class="main-title" style="font-size: 40pt;">The <span>Synergy</span></h1>
        </div>
        <div class="content-area">
            <div class="text-body" style="text-align: center; margin-top: 30px;">
                <strong style="color: #fff; font-size: 28pt;">Machines Execute. Humans Calibrate.</strong>
                <br><br>
                Utilizamos <strong>HITL (Human-in-the-Loop)</strong> para definir la rúbrica perfecta y construir el Golden Dataset. <br><br>
                Luego, parametrizamos un <strong>LLM-Juez</strong> para que aplique esa misma rúbrica a la velocidad de la máquina contra miles de interacciones.
            </div>
        </div>
        <div class="footer-tag">Eduardo Leiva | AI Infrastructure & Quality</div>
    </div>

    <div class="slide" style="align-items: center;">
        <div class="title-container" style="text-align: center;">
            <h1 class="main-title" style="font-size: 40pt;">ENGINEERING <span>CERTAINTY</span></h1>
        </div>
        <div class="content-area" style="justify-content: center; width: 100%;">
            <div class="footer-seal">
                <div class="seal-name">Eduardo Leiva</div>
                <div class="seal-line-1">Senior AI Engineering | LLM Evaluation & RAG Architect | MLOps & Red Teaming</div>
                <div class="seal-line-2">Infrastructure Governance | Mission-Critical Systems | Python & .NET</div>
            </div>
            <div class="text-body" style="font-size: 14pt; margin-top: 30px; text-align: center; color: #555; font-family: monospace;">
                >> Generated programmatically via Python & WeasyPrint
            </div>
        </div>
    </div>

</body>
</html>
"""

# Generación del archivo PDF
with open('human_vs_automated_eval.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

HTML('human_vs_automated_eval.html').write_pdf('Human_vs_Automated_Eval.pdf')
print("PDF 'Human_vs_Automated_Eval.pdf' generado con éxito.")