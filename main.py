import numpy as np
import matplotlib.pyplot as plt


class Am():
    def __init__(self, message: list, carrier: list, scale: int, name: str):
        self.name = name
        self.carrier_freq = carrier[1]
        self.modulating_freq = message[1]
        self.modulation_index = message[0] / carrier[0]
        self.tk = np.linspace(0, 1, scale)
        self.scale = scale
        # self.tk2 = np.linspace(0,1,scale * 2.5)
        self.m = message[0] * np.cos(2 * np.pi * message[1] * self.tk)
        self.c = carrier[0] * np.cos(2 * np.pi * carrier[1] * self.tk)
        self.am = carrier[0] * (1 + self.modulation_index * np.cos(2 * np.pi * message[1] * self.tk)) * np.cos(
            2 * np.pi * carrier[1] * self.tk)


    def polt_T(self):
        print(self.modulation_index)
        plt.subplot(3, 1, 1)
        plt.title('Amplitude Modulation')
        plt.plot(self.m, 'g')
        plt.ylabel('Amplitude')
        plt.xlabel('Message signal')

        plt.subplot(3, 1, 2)
        plt.plot(self.c, 'r')
        plt.ylabel('Amplitude')
        plt.xlabel('Carrier signal')

        plt.subplot(3, 1, 3)
        plt.plot(self.am, color="purple")
        plt.ylabel('Amplitude')
        plt.xlabel('AM signal')

        plt.subplots_adjust(hspace=1)
        plt.rc('font', size=15)
        fig = plt.gcf()
        fig.set_size_inches(16, 9)

        self.save_fig(fig)
        plt.close()
    def save_fig(self, fig):
        fig.savefig(self.name, dpi=100)

    def Freq(self):

        modulation_index = self.modulation_index  # Modulation index
        print(modulation_index)
        print(self.carrier_freq)
        print(self.modulating_freq)

        # Time parameters

        t = np.arange(0, 1, 0.001)

        # Generate carrier signal
        carrier_signal = np.sin(2 * np.pi * self.carrier_freq * t)

        # Generate modulating signal
        modulating_signal = np.sin(2 * np.pi * self.modulating_freq * t)

        # Generate modulated signal
        modulated_signal = (1 + modulation_index * modulating_signal) * carrier_signal

        # Calculate frequency spectrum using FFT
        n = len(t)
        freq = np.fft.fftfreq(n, 0.001)
        freq_spectrum = np.fft.fft(modulated_signal)

        # Plot frequency spectrum of modulated signal
        plt.plot(freq, np.abs(freq_spectrum), label='Modulated signal')
        plt.title('Amplitude Modulation Frequency Domain')
        plt.xlabel('Frequency (Hz)')
        plt.ylabel('Amplitude')
        plt.legend(loc='upper right')

        plt.rc('font', size=15)
        fig = plt.gcf()
        fig.set_size_inches(16, 9)
        fig.savefig(self.name+'F', dpi=100)
        plt.close()
class Fm():
    def __init__(self,MF,MA,CF,CA,SF,name):
        self.modulator_frequency = MF
        self.carrier_frequency = CF
        self.modulation_index = MA/CA
        self.SamplingF = SF
        self.name = name
        self.time = np.arange(SF) / 44100.0
        self.modulator = np.sin(2.0 * np.pi * self.modulator_frequency * self.time) * self.modulation_index
        self.carrier = np.sin(2.0 * np.pi * self.carrier_frequency * self.time)
        self.product = np.zeros_like(self.modulator)

        for i, t in enumerate(self.time):
            self.product[i] = np.sin(2.0 * np.pi * self.carrier_frequency * t - 2.0 * np.pi * self.modulation_index * np.cos(
                2.0 * np.pi * self.modulator_frequency * t))

    def plot(self):
        plt.subplot(3, 1, 1)
        plt.title('Frequency Modulation')
        plt.plot(self.modulator)
        plt.ylabel('Amplitude')
        plt.xlabel('Modulator signal')
        plt.subplot(3, 1, 2)
        plt.plot(self.carrier, 'g')
        plt.ylabel('Amplitude')
        plt.xlabel('Carrier signal')
        plt.subplot(3, 1, 3)
        plt.plot(self.product, color="purple")
        plt.ylabel('Amplitude')
        plt.xlabel('Output signal')

        plt.rc('font', size=15)
        fig = plt.gcf()
        fig.set_size_inches(16, 9)
        fig.savefig(self.name, dpi=100)
        plt.close()