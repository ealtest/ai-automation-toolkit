from reportlab.lib.pagesizes import landscape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color

# 1. Configuración de Colores Corporativos (Estética Tech / Dark Mode)
BG_COLOR = Color(10/255, 10/255, 10/255)       # Negro/Gris muy oscuro
NEON_GREEN = Color(57/255, 255/255, 20/255)    # Verde Neón
TEXT_WHITE = Color(245/255, 245/255, 245/255)  # Blanco Humo
TEXT_MUTED = Color(160/255, 160/255, 160/255)  # Gris texto secundario

# 2. Configuración del Canvas (Formato 16:9 ideal para LinkedIn)
WIDTH, HEIGHT = 1600, 900

def draw_background(c):
    """Dibuja el fondo oscuro y el borde de neón para cada slide."""
    c.setFillColor(BG_COLOR)
    c.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)
    
    # Borde Verde Neón
    c.setStrokeColor(NEON_GREEN)
    c.setLineWidth(3)
    c.rect(40, 40, WIDTH-80, HEIGHT-80, fill=0, stroke=1)
    
    # Footer permanente
    c.setFillColor(TEXT_MUTED)
    c.setFont("Courier", 18)
    c.drawString(60, 60, ">> AI-SDET & MLOps Architecture")

def draw_title(c, text, y_pos, color=NEON_GREEN, font="Helvetica-Bold", size=65):
    """Función auxiliar para dibujar títulos principales."""
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(100, y_pos, text)

def draw_paragraph(c, text_lines, start_y, line_height=50, size=32, color=TEXT_WHITE):
    """Función auxiliar para dibujar párrafos multilínea."""
    c.setFillColor(color)
    c.setFont("Helvetica", size)
    current_y = start_y
    for line in text_lines:
        c.drawString(100, current_y, line)
        current_y -= line_height

def draw_seal(c):
    """Dibuja la tarjeta de perfil (Sello) en la última diapositiva."""
    # Fondo de la tarjeta (ligeramente más claro que el fondo base con tinte verde)
    card_bg = Color(20/255, 30/255, 20/255)
    c.setFillColor(card_bg)
    c.setStrokeColor(NEON_GREEN)
    c.setLineWidth(2)
    
    # Dibujar rectángulo redondeado
    c.roundRect(100, 150, 1400, 200, radius=15, fill=1, stroke=1)
    
    # Nombre
    c.setFillColor(TEXT_WHITE)
    c.setFont("Helvetica-Bold", 45)
    c.drawString(140, 280, "Eduardo Leiva")
    
    # Títulos / Sello Profesional (Dividido para legibilidad)
    c.setFillColor(NEON_GREEN)
    c.setFont("Courier-Bold", 24)
    c.drawString(140, 220, "Senior AI Engineering | LLM Evaluation & RAG Architect | MLOps & Red Teaming")
    
    c.setFillColor(TEXT_MUTED)
    c.setFont("Courier", 24)
    c.drawString(140, 180, "Infrastructure Governance | Mission-Critical Systems | Python & .NET")

# 3. Inicializar el Documento PDF
pdf = canvas.Canvas("Quality_Pyramid_AI.pdf", pagesize=(WIDTH, HEIGHT))

# ================= SLIDE 1: PORTADA =================
draw_background(pdf)
draw_title(pdf, "THE QUALITY PYRAMID", 550, size=90)
draw_title(pdf, "FOR AI", 450, color=TEXT_WHITE, size=90)
draw_paragraph(pdf, ["Enterprise-Grade Reliability in LLM Architectures", 
                     "A 3-Layered Validation Strategy."], 300, size=36, color=NEON_GREEN)
pdf.showPage()

# ================= SLIDE 2: THE DETERMINISTIC LAYER =================
draw_background(pdf)
draw_title(pdf, "1. DETERMINISTIC LAYER", 700)
draw_title(pdf, "[ The Engine ]", 620, color=TEXT_MUTED, font="Helvetica", size=45)

lines_s2 = [
    "Validates the hard code surrounding the AI infrastructure.",
    "",
    "• Master-level Pytest / NUnit implementation.",
    "• API contract testing (Pact) to ensure data integrity.",
    "• Strict CI/CD quality gates.",
    "",
    "Goal: Ensure the vehicle is structurally sound before testing the engine."
]
draw_paragraph(pdf, lines_s2, 500)
pdf.showPage()

# ================= SLIDE 3: THE MODEL LAYER =================
draw_background(pdf)
draw_title(pdf, "2. MODEL LAYER", 700)
draw_title(pdf, "[ The Probabilistic Core ]", 620, color=TEXT_MUTED, font="Helvetica", size=45)

lines_s3 = [
    "Evaluates the actual LLM performance and output fidelity.",
    "",
    "• Measurement of Semantic Similarity.",
    "• Relevance Rubrics applied dynamically.",
    "• Factual accuracy checks via LLM-as-a-Judge frameworks.",
    "",
    "Goal: Quantify 'factuality' and forcefully detect hallucinations."
]
draw_paragraph(pdf, lines_s3, 500)
pdf.showPage()

# ================= SLIDE 4: THE HITL LAYER =================
draw_background(pdf)
draw_title(pdf, "3. HUMAN-IN-THE-LOOP", 700)
draw_title(pdf, "[ The Refinement Layer ]", 620, color=TEXT_MUTED, font="Helvetica", size=45)

lines_s4 = [
    "Captures production edge cases to close the CI/CD loop.",
    "",
    "• Identifying semantic drift in real-world usage.",
    "• Manual review of low-confidence probabilistic outputs.",
    "• Refinement of 'Golden Datasets' for future evaluations.",
    "",
    "Goal: Create a continuous feedback loop that matures the system."
]
draw_paragraph(pdf, lines_s4, 500)
pdf.showPage()

# ================= SLIDE 5: OUTRO / CTA =================
draw_background(pdf)
draw_title(pdf, "AUTOMATION IS NOT JUST A SKILL.", 700, size=65, color=TEXT_WHITE)
draw_title(pdf, "IT'S A MINDSET.", 620, size=65)

lines_s5 = [
    "Building AI systems that enterprises can actually trust.",
    "",
    "> Generated programmatically via Python & ReportLab."
]
draw_paragraph(pdf, lines_s5, 520, size=30, color=TEXT_MUTED)

# Añadir el sello profesional al final
draw_seal(pdf)

pdf.showPage()

# 4. Guardar y Compilar PDF
pdf.save()
print("PDF 'Quality_Pyramid_AI.pdf' generado con éxito. Revisa el nuevo sello en la última página.")