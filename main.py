#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Double Helix Gravitational Wave Simulation · Minimal Verification V1.2
Author: Zeli Zhao
Affiliation: Potential-Source Space Technical Consulting Studio, Chengdu
Contact: 241118440@qq.com
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt

# ============ Configuration ============
DURATION = 2.0           # seconds
SAMPLING_RATE = 4096     # Hz
F_MIN = 30               # Hz
F_MAX = 500              # Hz
DELTA = 300              # Double Helix modulation depth

# ============ Signal Generation ============
def generate_gw_signal(t, f0=100, decay=5.0):
    """Generate a simplified decaying chirp signal."""
    envelope = np.exp(-decay * (t - DURATION/2)**2 / (DURATION/2)**2)
    phase = 2 * np.pi * f0 * t + np.pi * 0.5 * (t - DURATION/2)**2
    return envelope * np.sin(phase)

# ============ Core Physics: δ/f² ============
def double_helix_modulation(strain, delta, dt):
    """
    Apply the Double Helix phase correction in frequency domain.
    Formula: h̃_DH(f) = h̃_GR(f) * exp(i * δ / f²)
    """
    n = len(strain)
    freqs = np.fft.rfftfreq(n, dt)
    fd = np.fft.rfft(strain)
    
    # Avoid division by zero at f=0
    pos = freqs > 0
    fd[pos] *= np.exp(1j * delta / freqs[pos]**2)
    
    return np.fft.irfft(fd, n=n)

# ============ Main Execution ============
def main():
    print("=" * 60)
    print("  Double Helix GW Simulation · Minimal Verification V1.2")
    print("=" * 60)

    dt = 1.0 / SAMPLING_RATE
    t = np.arange(0, DURATION, dt)

    # 1. Generate GR baseline
    gr_signal = generate_gw_signal(t)
    print(f"[✓] GR waveform generated ({len(t)} samples)")

    # 2. Inject Double Helix effect
    dh_signal = double_helix_modulation(gr_signal, DELTA, dt)
    print(f"[✓] Double Helix phase injection applied (δ={DELTA})")

    # 3. Calculate deviation
    deviation = np.sqrt(np.mean((dh_signal - gr_signal)**2))
    relative_dev = deviation / np.sqrt(np.mean(gr_signal**2)) * 100
    
    print(f"\n[RESULT] Waveform Deviation Analysis:")
    print(f"  Absolute L2 Norm: {deviation:.6f}")
    print(f"  Relative Error:   {relative_dev:.2f}%")

    # 4. Save Time Domain Plot
    plt.figure(figsize=(12, 6))
    plt.plot(t, gr_signal, label='GR Waveform', alpha=0.7, linewidth=1.2)
    plt.plot(t, dh_signal, label=f'Double Helix (δ={DELTA})', alpha=0.8, linewidth=1.0)
    plt.xlabel('Time (s)', fontsize=12)
    plt.ylabel('Strain Amplitude', fontsize=12)
    plt.title('Time Domain Comparison: GR vs Double Helix Spacetime', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig('figs/waveform_comparison.png', dpi=150)
    print(f"[✓] Time domain plot saved → figs/waveform_comparison.png")

    # 5. Save Frequency Domain Plot
    freqs = np.fft.rfftfreq(len(gr_signal), dt)
    gr_fft = np.abs(np.fft.rfft(gr_signal))
    dh_fft = np.abs(np.fft.rfft(dh_signal))

    plt.figure(figsize=(12, 6))
    plt.semilogy(freqs, gr_fft, label='GR Spectrum', alpha=0.7, linewidth=1.2)
    plt.semilogy(freqs, dh_fft, label=f'Double Helix (δ={DELTA})', alpha=0.8, linewidth=1.0)
    plt.xlabel('Frequency (Hz)', fontsize=12)
    plt.ylabel('Amplitude (Log Scale)', fontsize=12)
    plt.title('Frequency Domain Comparison: GR vs Double Helix Spacetime', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, which="both", linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig('figs/spectrum_comparison.png', dpi=150)
    print(f"[✓] Frequency domain plot saved → figs/spectrum_comparison.png")

    # 6. Save Data
    np.savetxt('data/deviation_data.csv',
               np.column_stack([t, gr_signal, dh_signal]),
               delimiter=',',
               header='time,gr_signal,dh_signal',
               comments='')
    print(f"[✓] Raw data saved → data/deviation_data.csv")

    print("\n" + "=" * 60)
    print("  SIMULATION COMPLETE")
    print("=" * 60)

if __name__ == "__main__":
    main()
