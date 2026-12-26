# Paschen Breakdown Curve and Stoletow Asymptotic Limit in UHV

This component implements the logarithmic analytical modeling of the **Paschen breakdown curve** $V_s(P \cdot d)$ and its **Stoletow vertical asymptote** under ultra-high vacuum (UHV) conditions. It demonstrates the breakdown of classical Townsend gas-avalanche theory at low $P \cdot d$ products, proving that discharge initiation across both the nominal UHV regime ($P = 10^{-9}\ \text{mbar}$) and the critical interlock alarm threshold ($P_{\text{critical}} = 10^{-5}\ \text{mbar}$) at $d = 1.6315\ \text{mm}$ operates exclusively within the **quantum field emission regime**.

## 📊 Visual Output

The script renders a full log-log breakdown curve spanning $P \cdot d \in [10^{-10}, 3 \times 10^{2}]\ \text{mbar}\cdot\text{mm}$ (Eq. S. III. 29):

* **Valid Paschen Branch & Stoletow Minimum (Circle Marker + Callout Box):** Plots the physical right-hand breakdown curve and highlights the Stoletow minimum at $P \cdot d \approx 1.39\ \text{mbar}\cdot\text{mm}$ ($V_{\min} \approx 355\ \text{V}$) with an explanatory annotation box indicating maximum ionization efficiency and the Townsend avalanche peak.
* **Stoletow Vertical Asymptote & Forbidden Region:** Marks the critical singularity at $P \cdot d \approx 0.513\ \text{mbar}\cdot\text{mm}$, shading the left-hand forbidden asymptotic region where the logarithmic denominator becomes negative.
* **Critical Alarm / Interlock Threshold (Triangle Marker):** Identifies the safety trigger limit at $P \cdot d = 1.6315 \times 10^{-5}\ \text{mbar}\cdot\text{mm}$ ($P_{\text{critical}} = 10^{-5}\ \text{mbar}$, $V_0 = 50\ \text{kV}$), located more than four orders of magnitude to the left of the Stoletow asymptote.
* **Nominal UHV Operating Point (Square Marker + Callout Box):** Pinpoints the nominal experimental operating regime at $P \cdot d = 1.6315 \times 10^{-9}\ \text{mbar}\cdot\text{mm}$ ($P = 10^{-9}\ \text{mbar}$, $V_0 = 50\ \text{kV}$) with a dedicated annotation box highlighting the collisionless field-emission regime and the four-decade pressure safety margin ($\Delta P$).

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates the generalized Paschen relation $V_s(P \cdot d) = \frac{B (P \cdot d)}{\ln(A \cdot P \cdot d) - \ln(\ln(1 + 1/\gamma_{se}))}$ using $B = 255.0$, $A \approx 9.0105\ (\text{mbar}\cdot\text{mm})^{-1}$, and secondary emission term $1.529$, explicitly computing the asymptote $(P \cdot d)\_{\text{asymp}} = e^{1.529}/A$ and Stoletow minimum $(P \cdot d)\_{\min} = e \cdot (P \cdot d)\_{\text{asymp}}$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Computes 1,000 logarithmic grid points along the valid branch and generates an annotated color log-log figure (with a monochrome print-ready variant provided in the accompanying manuscript).

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational script:
```bash
python paschen_curve_stoletow_asymptote.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
