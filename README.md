# NEXUS-M: Reliability-Aware Adaptive Multimodal Fusion System
**Final Year AI / ML Capstone Project** • *Version 2.0.0*

---

## 📌 Abstract & Overview
Traditional multimodal fusion architectures (early fusion, late fusion, naive concatenation) suffer severe degradation when any single sensory channel is corrupted by sensor noise, blur, acoustic clipping, or linguistic brevity. 

**NEXUS-M** introduces an **Adaptive Reliability-Weighted Decision Fusion Engine** that continuously estimates the signal quality of **four sensory modalities (Audio, Image, Text, and Video)** in real time. Streams with superior signal-to-noise ratios, visual sharpness, and contextual richness are dynamically prioritized via power-law temperature normalization, producing robust, noise-resilient multimodal consensus and explainable AI (XAI) justifications.

---

## 🏛️ System Architecture

```
                             NEXUS-M
                                │
        ┌──────────────┬────────┼──────────────┐
        ↓              ↓        ↓              ↓
     [AUDIO]        [IMAGE]  [TEXT]         [VIDEO]
        │              │        │              │
    Conformer       ViT-B/16  BERT-Large  TimeSformer
        │              │        │              │
        └──────────────┴────────┼──────────────┘
                                ↓
                 Modality Quality Estimator
                  (SNR, Sharpness, TTR, Jitter)
                                ↓
                     Signal Reliability (R_m)
                                ↓
               Adaptive Modality Weighting (W_m)
                     W_m = R_m^γ / Σ R_j^γ
                                ↓
                  Cross-Modal Consistency (C_cross)
                  (OCR vs Text, Temporal Match)
                                ↓
                    Fused Multimodal Decision
               Confidence = α · Σ(W_m · R_m) + β · C_cross
                                ↓
                 Explainable AI (XAI) Synthesis
                                ↓
                 Web Dashboard & Viva Testbench
```

---

## 📐 Mathematical Formulation

### 1. Signal Reliability Estimation ($R_m$)
Each modality stream $m \in \{\text{audio}, \text{image}, \text{text}, \text{video}\}$ is scored in range $[0.05, 0.98]$:

- **Audio Reliability ($R_{\text{aud}}$)**:
  $$R_{\text{aud}} = 0.35 \cdot \text{RMS}_{\text{norm}} + 0.35 \cdot (1 - \text{SilenceRatio}) + 0.30 \cdot \text{Var} - \text{Penalty}_{\text{clip}}$$

- **Visual Reliability ($R_{\text{img}}$)**:
  $$R_{\text{img}} = 0.40 \cdot \frac{\ln(1 + \text{Var}(\nabla^2 I))}{\ln(1 + 800)} + 0.25 \cdot \text{BrightnessBalance} + 0.20 \cdot \text{Contrast} + 0.15 \cdot \text{ResScore}$$

- **Textual Reliability ($R_{\text{txt}}$)**:
  $$R_{\text{txt}} = 0.35 \cdot \text{ValidTokenRatio} + 0.25 \cdot \text{TTR} + 0.30 \cdot \text{LengthScore} + \text{SyntaxBonus}$$

- **Video Temporal Reliability ($R_{\text{vid}}$)**:
  $$R_{\text{vid}} = 0.45 \cdot \text{SharpnessKeyframe} + 0.35 \cdot \text{TemporalStability} + 0.20 \cdot \text{DurationScore}$$

### 2. Dynamic Adaptive Modality Weighting ($W_m$)
Rather than static averaging, weights are calculated via power-law normalization with temperature parameter $\gamma = 1.8$:
$$W_m = \frac{R_m^\gamma}{\sum_{j \in \mathcal{M}} R_j^\gamma}, \quad \text{where } \sum_{m \in \mathcal{M}} W_m = 1.0$$

### 3. Cross-Modal Consistency ($C_{\text{cross}}$)
Evaluates inter-stream concordance through Jaccard lexical overlap and temporal alignment:
$$C_{\text{cross}} = \text{clamp}\left(0.40 + 1.5 \cdot \frac{|\mathcal{T}_{\text{query}} \cap \mathcal{T}_{\text{OCR}}|}{|\mathcal{T}_{\text{query}} \cup \mathcal{T}_{\text{OCR}}|}, 0.35, 0.98\right)$$

### 4. Holistic Multimodal Confidence
$$\text{Confidence} = \alpha \cdot \sum_{m \in \mathcal{M}} (W_m \cdot R_m) + \beta \cdot C_{\text{cross}} \quad [\alpha = 0.70, \beta = 0.30]$$

---

## 🚀 Quick Start Guide

### 1. Installation & Environment Setup
Open PowerShell in the project directory:
```powershell
# Activate the pre-configured virtual environment
.\.venv\Scripts\Activate.ps1

# Or install dependencies
pip install -r requirements.txt
```

### 2. Run the Web Server & Dashboard
```powershell
# One-click launcher (automatically opens browser at http://localhost:8000)
.\.venv\Scripts\python.exe run.py

# Or directly with Uvicorn
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

### 3. Access URLs
- **Web Dashboard**: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Interactive Swagger API Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc Technical Schema**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🧪 Built-In Capstone Benchmark Presets

| Benchmark Preset | Scenario | Primary Modality Dynamics |
| :--- | :--- | :--- |
| **🚗 Autonomous Sensor Suite** | Foggy Camera + Clear Siren Acoustic | Visual degraded (42.5%), Audio prioritized (88.0%) |
| **🚨 Emergency Crisis Response** | Drone Stream + Radio Dispatch + Incident Notes | All 4 modalities fused simultaneously with 90%+ confidence |
| **📜 Document Fraud / OCR** | High-Res Certificate + Prompt Claim | Visual OCR verified against claimed degree credentials |
| **✈️ Noisy Cockpit Stream** | Wind Turbulence Audio + Sharp Avionics Display | Audio noise penalized (35%), Image ViT takes dominant weight |

---

## 💡 Key Viva & Presentation Talking Points
1. **Why not just average the embeddings (Late Fusion)?**
   *Simple averaging allows a severely corrupted modality (e.g. static noise audio) to drag down clean modalities (e.g. sharp high-res visual), causing catastrophic failure. NEXUS-M dynamically downweights degraded streams.*
2. **How does NEXUS-M achieve Explainability (XAI)?**
   *Every prediction outputs a human-readable natural language justification explaining exact percentage weight contributions, quality penalties, and cross-stream semantic agreements.*
3. **What happens if only 1 or 2 modalities are provided?**
   *The system is zero-shot missing-modality resilient. The power-law normalizer automatically re-distributes 100% of the attention weight across available active streams.*
