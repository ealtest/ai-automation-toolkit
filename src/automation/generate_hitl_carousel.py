from reportlab.lib.pagesizes import landscape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color

# 1. Configuración de Colores y Canvas
WIDTH, HEIGHT = 1600, 900
BG_COLOR = Color(10/255, 10/255, 10/255)
NEON_GREEN = Color(57/255, 255/255, 20/255)
BLUE_THEME = Color(0/255, 195/255, 255/255)
ALERT_RED = Color(255/255, 51/255, 102/255)
TEXT_WHITE = Color(245/255, 245/255, 245/255)
TEXT_MUTED = Color(160/255, 160/255, 160/255)

def draw_bg(c):
    """Fondo tech oscuro con borde neón."""
    c.setFillColor(BG_COLOR)
    c.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)
    c.setStrokeColor(NEON_GREEN)
    c.setLineWidth(3)
    c.rect(40, 40, WIDTH-80, HEIGHT-80, fill=0, stroke=1)
    c.setFillColor(TEXT_MUTED)
    c.setFont("Courier", 18)
    c.drawString(60, 60, "Eduardo Leiva | AI Infrastructure & Quality Governance")

def draw_title(c, t1, t2="", color=NEON_GREEN, y=700):
    c.setFillColor(TEXT_WHITE)
    c.setFont("Helvetica-Bold", 65)
    c.drawString(100, y, t1)
    if t2:
        c.setFillColor(color)
        c.drawString(100 + c.stringWidth(t1 + " ", "Helvetica-Bold", 65), y, t2)

def draw_subtitle(c, text, color=NEON_GREEN, y=630):
    c.setFillColor(color)
    c.setFont("Courier", 30)
    c.drawString(100, y, text)

def draw_text(c, lines, y=500, size=32):
    c.setFillColor(TEXT_WHITE)
    c.setFont("Helvetica", size)
    for line in lines:
        c.drawString(100, y, line)
        y -= (size + 15)

def draw_box(c, lines, title, y=350, color=NEON_GREEN):
    """Dibuja una caja de resaltado técnico."""
    c.setFillColor(Color(color.red, color.green, color.blue, alpha=0.05))
    c.rect(100, y - (len(lines)*45) - 30, 1400, (len(lines)*45) + 80, fill=1, stroke=0)
    c.setStrokeColor(color)
    c.setLineWidth(6)
    c.line(100, y - (len(lines)*45) - 30, 100, y + 50)
    
    c.setFillColor(color)
    c.setFont("Courier-Bold", 24)
    c.drawString(130, y + 10, title)
    
    c.setFillColor(TEXT_WHITE)
    c.setFont("Helvetica", 28)
    cy = y - 40
    for line in lines:
        c.drawString(130, cy, line)
        cy -= 45

def draw_seal(c):
    """Sello profesional de Arquitecto AI/SDET."""
    card_bg = Color(20/255, 30/255, 20/255)
    c.setFillColor(card_bg)
    c.setStrokeColor(NEON_GREEN)
    c.setLineWidth(2)
    c.roundRect(100, 150, 1400, 200, radius=15, fill=1, stroke=1)
    
    c.setFillColor(TEXT_WHITE)
    c.setFont("Helvetica-Bold", 45)
    c.drawString(140, 280, "Eduardo Leiva")
    
    c.setFillColor(NEON_GREEN)
    c.setFont("Courier-Bold", 24)
    c.drawString(140, 220, "Senior AI Engineering | LLM Evaluation & RAG Architect | MLOps & Red Teaming")
    
    c.setFillColor(TEXT_MUTED)
    c.setFont("Courier", 24)
    c.drawString(140, 180, "Infrastructure Governance | Mission-Critical Systems | Python & .NET")

# ================= ORQUESTACIÓN DEL PDF =================
pdf = canvas.Canvas("The_HITL_Imperative.pdf", pagesize=(WIDTH, HEIGHT))

# SLIDE 1: Cover
draw_bg(pdf)
pdf.setFillColor(TEXT_WHITE)
pdf.setFont("Helvetica-Bold", 85)
pdf.drawString(100, 550, "THE HITL")
pdf.setFillColor(NEON_GREEN)
pdf.drawString(100, 440, "IMPERATIVE")
draw_subtitle(pdf, ">> Why Human-in-the-Loop is Non-Negotiable in AI Governance", y=370)
pdf.setFillColor(TEXT_MUTED)
pdf.drawString(100, 280, "[ Mitigating Entropy in Foundation Models ]")
pdf.showPage()

# SLIDE 2: The Myth of Autonomy
draw_bg(pdf)
draw_title(pdf, "The Myth of", "Total Autonomy", color=ALERT_RED)
lines2 = [
    "Desplegar un LLM sin supervisión humana continua es operar a ciegas.",
    "",
    "Los sistemas automatizados de evaluación (LLM-as-a-Judge) son",
    "excelentes para escalar el Testing, pero sufren de un problema grave:",
    "carecen de contexto del mundo real y son propensos al sesgo algorítmico."
]
draw_text(pdf, lines2, 500)
pdf.showPage()

# SLIDE 3: Calibrating Ground Truth
draw_bg(pdf)
draw_title(pdf, "1. Ground Truth", "Calibration")
draw_subtitle(pdf, "[ The Golden Datasets ]")
draw_text(pdf, ["Las máquinas no saben qué es 'correcto', solo qué es 'probable'.", "El humano define matemáticamente la base de la verdad."], 500)
box_lines3 = [
    "• Creación y curación experta de Golden Datasets.",
    "• Calibración de la Rúbrica: Enseñar al LLM-Juez los criterios exactos.",
    "• Prevención del 'Model Collapse' entrenando con datos sintéticos."
]
draw_box(pdf, box_lines3, ">> ARCHITECTURAL VALUE:")
pdf.showPage()

# SLIDE 4: Capturing Edge Cases
draw_bg(pdf)
draw_title(pdf, "2. Edge Cases", "& Drift", color=BLUE_THEME)
draw_subtitle(pdf, "[ Routing Low-Confidence Outputs ]", color=BLUE_THEME)
draw_text(pdf, ["En producción, las excepciones son la regla. El HITL actúa como el", "enrutador final para predicciones estocásticas ambiguas."], 500)
box_lines4 = [
    "• Intervención manual en inferencias de baja confianza (Low Confidence).",
    "• Detección y corrección de la Deriva Semántica (Semantic Drift).",
    "• Retroalimentación continua al pipeline de CI/CD."
]
draw_box(pdf, box_lines4, ">> ARCHITECTURAL VALUE:", color=BLUE_THEME)
pdf.showPage()

# SLIDE 5: Adversarial Red Teaming
draw_bg(pdf)
draw_title(pdf, "3. Red Teaming", "(Security)", color=ALERT_RED)
draw_subtitle(pdf, "[ Breaking the Model ]", color=ALERT_RED)
draw_text(pdf, ["La seguridad no se puede automatizar al 100%. Las inyecciones maliciosas", "evolucionan más rápido que las reglas de validación estáticas."], 500)
box_lines5 = [
    "• Simulaciones de ataques Jailbreak y Prompt Injection.",
    "• Búsqueda creativa de vulnerabilidades lógicas y exfiltración de datos.",
    "• Ajuste dinámico de los Guardrails empresariales."
]
draw_box(pdf, box_lines5, ">> ARCHITECTURAL VALUE:", color=ALERT_RED)
pdf.showPage()

# SLIDE 6: Outro
draw_bg(pdf)
draw_title(pdf, "ENGINEERING", "CERTAINTY")
pdf.setFillColor(TEXT_MUTED)
pdf.setFont("Courier", 24)
pdf.drawString(100, 600, ">> Generated programmatically via Python & ReportLab")
draw_seal(pdf)
pdf.showPage()

# Guardar
pdf.save()
print("PDF 'The_HITL_Imperative.pdf' generado correctamente.")