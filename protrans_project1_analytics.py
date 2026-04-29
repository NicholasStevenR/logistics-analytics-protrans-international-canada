"""
protrans_project1_analytics.py
Trade Compliance & Documentation Analysis
Employer: ProTrans International Canada
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

def main():
    rng = np.random.default_rng(1274)
    months = np.arange(1, 25)
    xlabels = [f"M{i}" for i in range(1, 25)]
    base_c = 95.8; base_e = 6.1
    compliance = base_c + rng.normal(0, 0.43, 24)
    compliance = np.clip(compliance, 93.8, 97.8)
    error_rate = base_e + rng.normal(0, 0.45, 24)
    error_rate = np.clip(error_rate, 4.2, 8.0)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.plot(months, compliance, color=TEAL, linewidth=2, marker="o", markersize=3, label="Compliance Rate (%)")
    ax1.axhline(base_c, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_c}%")
    ax1.set_title("Trade Compliance Rate -- ProTrans International Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Compliance Rate (%)", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7); ax1.legend(fontsize=7)
    cp = np.argmax(compliance)
    ax1.annotate(f"Peak M{cp+1}: {compliance[cp]:.2f}%", xy=(months[cp], compliance[cp]),
        xytext=(months[cp]-4, compliance[cp]+0.15), fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))
    ax2.bar(months, error_rate, color=RED, alpha=0.70, label="Doc Error Rate (%)")
    ax2.axhline(base_e, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_e}%")
    ax2.set_title("Documentation Error Rate -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("Error Rate (%)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7); ax2.legend(fontsize=7)
    et = np.argmin(error_rate)
    ax2.annotate(f"Trough M{et+1}: {error_rate[et]:.2f}%", xy=(months[et], error_rate[et]),
        xytext=(months[et]+1, error_rate[et]+0.5), fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))
    fig.tight_layout(pad=1.5)
    fig.savefig("protrans_project1_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: protrans_project1_chart.png")

if __name__ == "__main__":
    main()
