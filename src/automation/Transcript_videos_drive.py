# Definir la ruta correcta de tu carpeta
folder_path = "/content/drive/MyDrive/Videos_Logistica/"

# Buscar todos los archivos de video
archivos_video = glob.glob(folder_path + "*.mp4") + glob.glob(folder_path + "*.mkv")

print(f"Total de archivos de video encontrados en Drive: {len(archivos_video)}")

# Proceso de transcripción (solo los faltantes)
model = whisper.load_model("medium")

for file_path in archivos_video:
    txt_path = os.path.splitext(file_path)[0] + ".txt"
    
    if os.path.exists(txt_path):
        continue
        
    print(f"Transcribiendo: {os.path.basename(file_path)}")
    result = model.transcribe(file_path, language="es")
    
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(result["text"])
    
    clear_output(wait=True)

print("¡Proceso finalizado!")