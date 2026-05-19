# Fuzzy Anemia Diagnosis System

A Python-based fuzzy logic expert system that classifies anemia into:
- Microcytic
- Normocytic
- Macrocytic

using Complete Blood Count (CBC) parameters:
- Hemoglobin (Hb)
- Mean Corpuscular Volume (MCV)
- Mean Corpuscular Hemoglobin (MCH)
- Red Cell Distribution Width (RDW)

---

##  Features

- Gaussian membership functions for medical parameters
- Fuzzy inference rules for anemia classification
- Confidence score calculation (0–1)
- Automatic final diagnosis selection
- Visualization:
  - Diagnosis confidence bar chart
  - Membership function plots for Hb, MCV, MCH, RDW

---

##  How It Works

1. User inputs CBC values:
   - Hb
   - MCV
   - MCH
   - RDW

2. System calculates membership degrees using fuzzy logic.

3. Applies rule-based inference:
   - **Group A → Microcytic**
   - **Group B → Normocytic**
   - **Group C → Macrocytic**

4. Outputs:
   - Confidence scores
   - Final diagnosis (highest score)

---
