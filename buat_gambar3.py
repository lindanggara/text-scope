import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix

df_f1 = pd.DataFrame({
    "Model": [
        "IndoBERTweet",
        "IndoBERT",
        "LogReg Tuned",
        "SVM Tuned",
        "LogReg Baseline",
        "Complement NB"
    ],
    "Valid": [0.8024, 0.7728, 0.7312, 0.7265, 0.7176, None],
    "Test": [0.7979, 0.7707, 0.7286, 0.7251, 0.7108, 0.6719],
    "EmoT": [0.5094, 0.4166, 0.4142, None, None, None],
})

df_pred = pd.read_csv(r"models\indobertweet\prediksi_test.csv")

label_map = {
    "anger": "Marah",
    "fear": "Takut",
    "joy": "Senang",
    "love": "Cinta",
    "neutral": "Netral",
    "sad": "Sedih",
}
order_en = ["anger", "fear", "joy", "love", "neutral", "sad"]
order_id = [label_map[k] for k in order_en]

cm = confusion_matrix(
    df_pred["label_asli"].str.strip().str.lower(),
    df_pred["label_prediksi"].str.strip().str.lower(),
    labels=order_en,
)

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
fig, axes = plt.subplots(1, 2, figsize=(15.5, 6), dpi=300)
fig.patch.set_facecolor("white")

x = range(len(df_f1))
w = 0.26
bars_val = axes[0].bar([i - w for i in x], df_f1["Valid"].fillna(0), width=w, label="Macro F1 Validasi", color="#6B4EFF")
bars_test = axes[0].bar(x, df_f1["Test"].fillna(0), width=w, label="Macro F1 Test", color="#9D8DF1")
bars_emot = axes[0].bar([i + w for i in x], df_f1["EmoT"].fillna(0), width=w, label="Macro F1 EmoT (Cross-Domain)", color="#D0C7FF")

for bars in [bars_val, bars_test, bars_emot]:
    for bar in bars:
        h = bar.get_height()
        if h > 0:
            axes[0].text(
                bar.get_x() + bar.get_width() / 2,
                h + 0.012,
                f"{h:.4f}",
                ha="center",
                va="bottom",
                fontsize=7.2,
                rotation=90,
                color="#1E1B2E",
            )

axes[0].set_xticks(list(x))
axes[0].set_xticklabels(df_f1["Model"], rotation=20, ha="right", fontsize=9.5)
axes[0].set_ylim(0, 0.98)
axes[0].set_ylabel("Macro F1-Score", fontsize=10)
axes[0].set_title("Perbandingan Macro F1-Score Antar Model", fontsize=11.5, fontweight="bold", pad=12)
axes[0].legend(frameon=True, facecolor="white", edgecolor="#E0D9FF", fontsize=8.5)
axes[0].grid(axis="y", linestyle="--", alpha=0.4)
axes[0].spines["top"].set_visible(False)
axes[0].spines["right"].set_visible(False)

im = axes[1].imshow(cm, cmap="Purples")
axes[1].set_xticks(range(len(order_id)))
axes[1].set_yticks(range(len(order_id)))
axes[1].set_xticklabels(order_id, rotation=20, ha="right", fontsize=9.5)
axes[1].set_yticklabels(order_id, fontsize=9.5)

thresh = cm.max() * 0.55 if cm.max() > 0 else 0
for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        val = cm[i, j]
        axes[1].text(
            j,
            i,
            f"{val}",
            ha="center",
            va="center",
            fontsize=9,
            color="white" if val > thresh else "#1E1B2E",
        )

cbar = plt.colorbar(im, ax=axes[1], shrink=0.85)
cbar.ax.tick_params(labelsize=8.5)
axes[1].set_xlabel("Label Prediksi", fontsize=10)
axes[1].set_ylabel("Label Aktual", fontsize=10)
axes[1].set_title(f"Confusion Matrix IndoBERTweet (Data Test, n = {len(df_pred):,})", fontsize=11.5, fontweight="bold", pad=12)

plt.tight_layout()
output_path = r"reports\figures\gambar3_evaluasi_indobertweet.png"
plt.savefig(output_path, dpi=300, bbox_inches="tight")
print(f"Berhasil disimpan ke: {output_path}")
