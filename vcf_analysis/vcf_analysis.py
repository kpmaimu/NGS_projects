import pandas as pd
import matplotlib.pyplot as plt

# Load VCF (skip header lines)
vcf_file = "pepper_snps.vcf"

data = []
with open(vcf_file) as f:
    for line in f:
        if not line.startswith("#"):
            parts = line.strip().split("\t")
            chrom, pos, ref, alt = parts[0], int(parts[1]), parts[3], parts[4]
            data.append([chrom, pos, ref, alt])

df = pd.DataFrame(data, columns=["CHROM", "POS", "REF", "ALT"])

# -----------------------------
# 1. SNP Count
total_snps = len(df)

# -----------------------------
# 2. Transition vs Transversion
def classify(ref, alt):
    if (ref == "A" and alt == "G") or (ref == "G" and alt == "A") or \
       (ref == "C" and alt == "T") or (ref == "T" and alt == "C"):
        return "Transition"
    else:
        return "Transversion"

df["TYPE"] = df.apply(lambda x: classify(x["REF"], x["ALT"]), axis=1)

type_counts = df["TYPE"].value_counts()

# -----------------------------
# 3. Plot 1: SNP Type
plt.figure()
type_counts.plot(kind="bar")
plt.title("SNP Classification")
plt.ylabel("Count")
plt.savefig("results/snp_type_plot.png")

# -----------------------------
# 4. Plot 2: SNP distribution (positions)
plt.figure()
df["POS"].hist(bins=50)
plt.title("SNP Position Distribution")
plt.xlabel("Position")
plt.ylabel("Frequency")
plt.savefig("results/snp_distribution.png")

# -----------------------------
# 5. Save summary report
with open("results/summary.txt", "w") as f:
    f.write(f"Total SNPs: {total_snps}\n")
    f.write("\nSNP Types:\n")
    f.write(type_counts.to_string())

print("Analysis complete. Files saved in results/")
