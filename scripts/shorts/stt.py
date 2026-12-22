from faster_whisper import WhisperModel
import soundfile as sf, numpy as np
from scipy.signal import resample_poly
m=WhisperModel('small',compute_type='int8')
for i in range(10):
    a,sr=sf.read(f'/home/claude/work/yt/tts/{i}.wav'); a=resample_poly(a,160,441).astype(np.float32)
    s,_=m.transcribe(a,language='ko'); print(i,' '.join(x.text for x in s))
