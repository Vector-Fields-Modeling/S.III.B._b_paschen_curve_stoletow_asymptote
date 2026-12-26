import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# 1. PASCHEN CURVE ON LOGARITHMIC SCALE (Equation S. III. 29)
# =============================================================================
B_paschen = 255.0
ln_term_gamma = 1.529
A_paschen = np.exp(-8.826) / 1.6315e-5  # ~9.0105 (mbar*mm)^-1

# Stoletow vertical asymptote & minimum point
pd_asymptote = np.exp(ln_term_gamma) / A_paschen  # ~0.513 mbar*mm
pd_min = np.e * pd_asymptote  # ~1.394 mbar*mm
Vs_min = (B_paschen * pd_min) / (np.log(A_paschen * pd_min) - ln_term_gamma)

# Experimental UHV nominal operating point & Alarm threshold
d_gap = 1.6315  # mm
P_nom = 1e-9    # mbar (Nominal UHV)
P_crit = 1e-5   # mbar (Critical Alarm / Interlock Trigger)

pd_nom = P_nom * d_gap    # 1.6315e-9 mbar*mm
pd_crit = P_crit * d_gap  # 1.6315e-5 mbar*mm

# Valid right-hand branch of the Paschen curve
pd_valid = np.logspace(np.log10(pd_asymptote * 1.015), 2.5, 1000)
Vs_valid = (B_paschen * pd_valid) / (np.log(A_paschen * pd_valid) - ln_term_gamma)

# =============================================================================
# 2. FIGURE GENERATION (Print Quality)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=100)

# Shaded forbidden region and asymptote
ax.axvspan(1e-10, pd_asymptote, color='#e63946', alpha=0.09,
           label='Forbidden Asymptotic Region (Denominator < 0)')
ax.axvline(pd_asymptote, color='#d62828', linestyle='--', lw=1.7,
           label=f'Stoletow Vertical Asymptote ($P\\cdot d \\approx {pd_asymptote:.3f}$ mbar$\\cdot$mm)')

# Paschen curve
ax.loglog(pd_valid, Vs_valid, color='#1d3557', lw=2.3,
          label=r'Paschen Breakdown Curve $V_s(P\cdot d)$ (Eq. S. III. 29)')

# Marker 1: Circle (Stoletow Minimum)
ax.scatter([pd_min], [Vs_min], color='#2a9d8f', marker='o', s=65, zorder=6,
           edgecolors='black', linewidths=0.6,
           label=f'Stoletow Minimum ($P\\cdot d \\approx {pd_min:.2f}$ mbar$\\cdot$mm, $V_{{min}} \\approx {Vs_min:.0f}$ V)')

# Marker 2: Triangle (Critical Alarm / Interlock Threshold at 10^-5 mbar)
ax.scatter([pd_crit], [50000], color='#e76f51', marker='^', s=85, zorder=7,
           edgecolors='black', linewidths=0.6,
           label=r'Critical Alarm Threshold ($1.63\times 10^{-5}$ mbar$\cdot$mm, $50$ kV)')

# Marker 3: Square (Nominal UHV Operating Point at 10^-9 mbar)
ax.scatter([pd_nom], [50000], color='#0077b6', marker='s', s=75, zorder=7,
           edgecolors='black', linewidths=0.6,
           label=r'Nominal UHV Operating Point ($1.63\times 10^{-9}$ mbar$\cdot$mm, $50$ kV)')

# Dashed horizontal safety margin line connecting Nominal UHV to Alarm Threshold
ax.plot([pd_nom, pd_crit], [50000, 50000], color='#457b9d', linestyle=':', lw=1.3, zorder=5)
ax.text(1.63e-7, 6.2e4, r'4-Decade Safety Margin ($\Delta P$)', fontsize=8.5,
        color='#1d3557', ha='center', style='italic')

# Text Box 1: Nominal UHV Operating Regime
ax.annotate('Nominal UHV Operating Regime\n($P = 10^{-9}$ mbar, $V_0 = 50$ kV)\nCollisionless / Field Emission Trigger',
            xy=(pd_nom, 50000), xytext=(4e-9, 2.2e5),
            arrowprops=dict(arrowstyle='->', color='#0077b6', lw=1.3),
            fontsize=8.5, weight='bold', color='#023e8a',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#f0f8ff',
                      edgecolor='#0077b6', alpha=0.95))

# Text Box 2: Stoletow Minimum Definition
ax.annotate('Stoletow Minimum ($V_{min} \\approx 355$ V)\nMax Ionization Efficiency /\nTownsend Avalanche Peak',
            xy=(pd_min, Vs_min), xytext=(0.2e-3, 1.4e3),
            arrowprops=dict(arrowstyle='->', color='#2a9d8f', lw=1.3,
                            connectionstyle='arc3,rad=0.15'),
            fontsize=8.5, weight='bold', color='#1b4332',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#f1faee',
                      edgecolor='#2a9d8f', alpha=0.95))

ax.set_title('Paschen Breakdown Curve and Stoletow Asymptotic Limit in UHV (Eq. S. III. 29)',
             fontsize=11.5, fontweight='bold', pad=12)
ax.set_xlabel(r'$P\cdot d$ ($\mathrm{mbar \cdot mm}$)', fontsize=10.5)
ax.set_ylabel('Breakdown Voltage $V_s$ (V)', fontsize=10.5)
ax.set_xlim(1e-10, 3e2)
ax.set_ylim(1e2, 2e6)
ax.grid(True, which='both', linestyle=':', alpha=0.5)
ax.legend(loc='lower left', fontsize=8.5, framealpha=0.95)

plt.tight_layout()
plt.show()