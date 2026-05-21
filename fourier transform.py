import numpy as np
import matplotlib.pyplot as plt

#  Create a signal (e.g., 50Hz and 120Hz sine waves)
fs = 1000  # Sampling frequency (Hz)
t = np.linspace(0, 1, fs, endpoint=False)
signal = np.sin(2 * np.pi * 50 * t) + 0.5 * np.sin(2 * np.pi * 120 * t)


fft_vals = np.fft.fft(signal)
frequencies = np.fft.fftfreq(len(signal), 1/fs)


magnitude = np.abs(fft_vals)


plt.plot(frequencies[:fs//2], magnitude[:fs//2])
plt.title("Frequency Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.show()
