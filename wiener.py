import numpy as np
import scipy.io.wavfile as wavfile
from scipy.signal import wiener

fs, noisysignal = wavfile.read('noisy_audio.wav')
noisysignal = noisysignal / np.max(np.abs(noisysignal))
filteredSignal = wiener(noisysignal, noise= 1e-1)
filteredSignal = (filteredSignal * 32767).astype(np.int16)
wavfile.write('nnd.wav', fs, filteredSignal)