"""Genera la locución con VoxCPM2 (modelo abierto, licencia Apache 2.0; corre en CPU, unos 6 s por segundo de audio).
  python voz/generar.py muestra "descripción de la voz" semilla     crea una voz nueva a partir de su descripción
  python voz/generar.py toma "texto entero" semilla                 lee el texto con la voz de voz/muestra.wav
Hace falta:  uv pip install torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu ; uv pip install voxcpm
La voz de voz/muestra.wav es inventada: no copia a nadie. Su descripción: «A 30-year-old woman from Madrid,
Castilian Spanish accent from Spain, warm, friendly and playful voice», semilla 1."""
import os, sys, torch, soundfile as sf
from voxcpm import VoxCPM
AQUI = os.path.dirname(os.path.abspath(__file__)); torch.set_num_threads(os.cpu_count())
# muchas ces y zetas a propósito: es lo que distingue el acento de España
FRASE = 'Vale, a ver si os suena: cinco amigos, una ciudad y cero organización. Esta vez empezáis a las diez en la plaza.'
que, texto, semilla = sys.argv[1], sys.argv[2], int(sys.argv[3]); m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False); torch.manual_seed(semilla)
if que == 'muestra': w = m.generate(text=f'({texto}){FRASE}', cfg_value=2.0, inference_timesteps=10)
else: w = m.generate(text=texto, prompt_wav_path=f'{AQUI}/muestra.wav', prompt_text=FRASE, reference_wav_path=f'{AQUI}/muestra.wav', cfg_value=2.0, inference_timesteps=10)
sal = f'{AQUI}/{que}-{semilla}.wav'; sf.write(sal, w, m.tts_model.sample_rate); print(sal)
