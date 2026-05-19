import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt

hb = np.arange(0, 18, 0.1)
mcv = np.arange(60, 130, 0.1)
mch = np.arange(15, 40, 0.1)
rdw = np.arange(10, 22, 0.1)

# Hb
hb_vlow = fuzz.gaussmf(hb, 6, 1.2)
hb_low = fuzz.gaussmf(hb, 9, 1.2)
hb_normal = fuzz.gaussmf(hb, 13, 1.5)
hb_high = fuzz.gaussmf(hb, 17, 1.0)

# MCV
mcv_vlow = fuzz.gaussmf(mcv, 70, 5)
mcv_low = fuzz.gaussmf(mcv, 78, 5)
mcv_normal = fuzz.gaussmf(mcv, 90, 6)
mcv_high = fuzz.gaussmf(mcv, 110, 6)

# MCH
mch_vlow = fuzz.gaussmf(mch, 20, 2)
mch_low = fuzz.gaussmf(mch, 24, 2)
mch_normal = fuzz.gaussmf(mch, 30, 2)
mch_high = fuzz.gaussmf(mch, 35, 2)

# RDW
rdw_normal = fuzz.gaussmf(rdw, 13, 1)
rdw_high = fuzz.gaussmf(rdw, 16, 1.2)
rdw_vhigh = fuzz.gaussmf(rdw, 19, 1.0)

hb_val = float(input("Enter Hb: "))
mcv_val = float(input("Enter MCV: "))
mch_val = float(input("Enter MCH: "))
rdw_val = float(input("Enter RDW: "))

hb_l = fuzz.interp_membership(hb, hb_low, hb_val)
hb_vl = fuzz.interp_membership(hb, hb_vlow, hb_val)

mcv_l = fuzz.interp_membership(mcv, mcv_low, mcv_val)
mcv_vl = fuzz.interp_membership(mcv, mcv_vlow, mcv_val)
mcv_n = fuzz.interp_membership(mcv, mcv_normal, mcv_val)
mcv_h = fuzz.interp_membership(mcv, mcv_high, mcv_val)

mch_l = fuzz.interp_membership(mch, mch_low, mch_val)
mch_n = fuzz.interp_membership(mch, mch_normal, mch_val)
mch_h = fuzz.interp_membership(mch, mch_high, mch_val)

rdw_n = fuzz.interp_membership(rdw, rdw_normal, rdw_val)
rdw_h = fuzz.interp_membership(rdw, rdw_high, rdw_val)
rdw_vh = fuzz.interp_membership(rdw, rdw_vhigh, rdw_val)

# Group A (Microcytic)
r1 = np.fmin(mcv_vl, hb_vl)
r2 = np.fmin(mcv_vl, rdw_vh)
r3 = np.fmin(hb_vl, mch_l)
r4 = np.fmin(mcv_l, rdw_h)

group_A = max(r1, r2, r3, r4)

# Group B (Normocytic)
r5 = np.fmin(mcv_n, hb_l)
r6 = np.fmin(mcv_n, rdw_n)
r7 = np.fmin(mcv_n, mch_n)

group_B = max(r5, r6, r7)

# Group C (Macrocytic)
r8 = mcv_h
r9 = np.fmin(mcv_h, mch_h)
r10 = np.fmin(mcv_h, hb_l)

group_C = max(r8, r9, r10)

print("\n--- Diagnosis Confidence ---")
print("Group A (Microcytic):", round(group_A, 2))
print("Group B (Normocytic):", round(group_B, 2))
print("Group C (Macrocytic):", round(group_C, 2))


groups = {
    "Microcytic (Group A)": group_A,
    "Normocytic (Group B)": group_B,
    "Macrocytic (Group C)": group_C
}

final = max(groups, key=groups.get)

print("\nFinal Diagnosis:", final)


# Labels
groups = ['Microcytic', 'Normocytic', 'Macrocytic']

# Scores
scores = [group_A, group_B, group_C]

# Plot
plt.figure(figsize=(6,4))
plt.bar(groups, scores)

plt.ylim(0, 1)
plt.title("Anemia Diagnosis Confidence Scores")
plt.ylabel("Confidence (0 - 1)")
plt.grid(axis='y')

plt.show()

# MEMBERSHIP FUNCTION PLOT (Hb)

plt.figure(figsize=(8,5))

plt.plot(hb, hb_vlow, label="Very Low")
plt.plot(hb, hb_low, label="Low")
plt.plot(hb, hb_normal, label="Normal")
plt.plot(hb, hb_high, label="High")

plt.title("Hb Membership Functions (Gaussian)")
plt.xlabel("Hb (g/dL)")
plt.ylabel("Membership")
plt.legend()
plt.grid()

plt.show()

# MEMBERSHIP FUNCTION PLOT (MCV)

plt.figure(figsize=(8,5))

plt.plot(mcv, mcv_vlow, label="Very Low")
plt.plot(mcv, mcv_low, label="Low")
plt.plot(mcv, mcv_normal, label="Normal")
plt.plot(mcv, mcv_high, label="High")

plt.title("MCV Membership Functions (Gaussian)")
plt.xlabel("MCV")
plt.ylabel("Membership")
plt.legend()
plt.grid()

plt.show()

# MEMBERSHIP FUNCTION PLOT (MCH)

plt.figure(figsize=(8,5))

plt.plot(mch, mch_vlow, label="Very Low")
plt.plot(mch, mch_low, label="Low")
plt.plot(mch, mch_normal, label="Normal")
plt.plot(mch, mch_high, label="High")

plt.title("MCH Membership Functions (Gaussian)")
plt.xlabel("MCH")
plt.ylabel("Membership")
plt.legend()
plt.grid()

plt.show()

# MEMBERSHIP FUNCTION PLOT (RDW)

plt.figure(figsize=(8,5))

plt.plot(rdw, rdw_normal, label="Normal")
plt.plot(rdw, rdw_high, label="High")
plt.plot(rdw, rdw_vhigh, label="Very High")

plt.title("RDW Membership Functions (Gaussian)")
plt.xlabel("RDW")
plt.ylabel("Membership")
plt.legend()
plt.grid()

plt.show()