# 1. Instalación (asegúrate de que tenga el signo ! al principio)
!pip install -q git+https://github.com/openai/whisper.git

# 2. Importación (solo después de que la instalación termine)
import os
import glob
import whisper
from IPython.display import clear_output

print("Instalación e importación exitosa.")