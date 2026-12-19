from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.model_selection import learning_curve, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# =====================================================================
# IDENTITAS
# =====================================================================
NAME = "Jharmiyanto Kurnia Pasangkin"
TAGLINE = "Information Systems Graduate · Aspiring Data Scientist"
LOCATION = "Samarinda, Indonesia"
BIO = (
    "Lulusan Sistem Informasi Universitas Mulawarman (IPK 3.78/4.00) dengan "
    "pengalaman profesional di manajemen data dan administrasi proyek "
    "telekomunikasi. Saya terbiasa memverifikasi data, menyusun laporan, dan "
    "memastikan akurasinya. Saat ini saya mengikuti bootcamp Data Science & "
    "Machine Learning di Dibimbing.id dan membangun project di bidang computer "
    "vision, RAG, dan Generative AI."
)
EMAIL = "krn.pasangkin@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jharmiyanto-kurnia-pasangkin/"
GITHUB = "https://github.com/Jharmi22"

SKILLS = {
    "Programming & Database": ["Python (Pandas, NumPy, Scikit-Learn)", "SQL (MySQL)", "PHP", "JavaScript"],
    "Data Science & ML": ["Data Preprocessing", "Feature Engineering", "Supervised & Unsupervised Learning",
                          "Model Evaluation", "Deep Learning (TensorFlow/Keras)", "NLP", "Computer Vision",
                          "Generative AI"],
    "Analytics & Visualization": ["EDA", "Matplotlib", "Seaborn", "Microsoft Excel (Pivot Table, VLOOKUP)",
                                  "Statistics", "Data Mining"],
    "Tools": ["Jupyter Notebook", "Google Colab", "Git & GitHub", "VS Code", "Streamlit"],
}

EXPERIENCE = [
    ("Dec 2025 – Dec 2026", "Staff Document SSV & LV, PT Mingze Technology Indonesia",
     "Proyek Telkomsel (ZTE-Telkomsel), remote. PIC dokumentasi Single Site Verification (SSV) dan "
     "Lock Value (LV) untuk lebih dari 100 dokumen; menganalisis performa site terhadap KPI dan "
     "memantau parameter jaringan (alarm, packet loss, VSWR)."),
    ("Jun – Dec 2025", "Staff Document SSV & LV, PT GCI",
     "Proyek Telkomsel (ZTE-Telkomsel), remote. Mengelola dokumentasi SSV dan LV, memverifikasi "
     "KPI site sebelum pengajuan, dan melacak persetujuan lewat iOMS dan iEPMS."),
]

EDUCATION = [
    ("Jul 2020 – Sep 2024", "S1 Sistem Informasi, Universitas Mulawarman, Samarinda",
     "IPK 3.78/4.00. Tugas akhir: Sistem Informasi Surat Perjalanan Dinas berbasis web untuk "
     "Balai Wilayah Sungai Kalimantan IV Samarinda (metode Waterfall)."),
    ("Sedang berjalan", "Data Science & Machine Learning Bootcamp, Dibimbing.id", ""),
    ("Aug – Dec 2022", "Front-End Web Development Batch 3, Skilvul", ""),
    ("Jul – Aug 2022", "Application Development Foundations, Fresh Graduate Academy (FGA)", ""),
]

ASSETS = Path(__file__).parent / "assets"  # gambar thumbnail project ada di folder ini
# =====================================================================

st.set_page_config(page_title=f"Portofolio {NAME}", page_icon="📊", layout="wide")

# ---------------------------------------------------------------------
# Data & model (dataset bawaan scikit-learn, tidak perlu unduh apa pun)
# ---------------------------------------------------------------------
CLASS_NAMES = ["Malignant", "Benign"]  # indeks 0 dan 1

MODELS = {
    "Logistic Regression": lambda: make_pipeline(
        StandardScaler(), LogisticRegression(max_iter=1000)),
    "Random Forest": lambda: RandomForestClassifier(n_estimators=200, random_state=42),
    "KNN": lambda: make_pipeline(
        StandardScaler(), KNeighborsClassifier(n_neighbors=7)),
}


@st.cache_data
def load_data():
    d = load_breast_cancer(as_frame=True)
    return d.data, d.target


@st.cache_resource
def train_models():
    X, y = load_data()
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)
    trained = {}
    for name, build in MODELS.items():
        model = build()
        model.fit(X_tr, y_tr)
        trained[name] = model
    return trained, X_te, y_te


@st.cache_data
def get_learning_curve(model_name):
    X, y = load_data()
    sizes, train_scores, val_scores = learning_curve(
        MODELS[model_name](), X, y, cv=5, scoring="accuracy",
        train_sizes=np.linspace(0.1, 1.0, 8), shuffle=True, random_state=42)
    return sizes, train_scores.mean(axis=1), val_scores.mean(axis=1)


X_ALL, Y_ALL = load_data()
FEATURES = list(X_ALL.columns)
TRAINED, X_TEST, Y_TEST = train_models()


# ---------------------------------------------------------------------
# Komponen umum
# ---------------------------------------------------------------------
def header():
    st.title(f"📊 Portofolio Data Science & AI: {NAME}")
    st.markdown(
        "Portofolio **Data Science & AI** berisi profil, project computer vision, RAG, dan "
        "Generative AI, serta demo prediksi model machine learning yang bisa dicoba "
        "langsung dengan mengunggah file CSV."
    )
    st.divider()


def show_fig(fig):
    st.pyplot(fig)
    plt.close(fig)


# ---------------------------------------------------------------------
# Halaman 1: Tentang Saya
# ---------------------------------------------------------------------
def page_about():
    header()
    left, right = st.columns([1, 2])
    with left:
        photo = ASSETS / "profile.jpg"
        if photo.exists():
            st.image(str(photo), width="stretch")
        else:
            st.markdown("## 👤")
        st.markdown(f"### {NAME}")
        st.caption(TAGLINE)
        st.write(f"📍 {LOCATION}")
        st.write(f"✉️ {EMAIL}")
        st.link_button("GitHub", GITHUB)
        if LINKEDIN:
            st.link_button("LinkedIn", LINKEDIN)
    with right:
        st.subheader("Tentang Saya")
        st.write(BIO)

        st.subheader("Keahlian")
        for group, items in SKILLS.items():
            st.markdown(f"**{group}**")
            st.write(" · ".join(f"`{i}`" for i in items))

    st.divider()
    col_exp, col_edu = st.columns(2)
    with col_exp:
        st.subheader("Pengalaman Kerja")
        for period, title, desc in EXPERIENCE:
            st.markdown(f"**{title}**")
            st.caption(period)
            st.write(desc)
    with col_edu:
        st.subheader("Pendidikan & Pelatihan")
        for period, title, desc in EDUCATION:
            st.markdown(f"**{title}**")
            st.caption(period)
            if desc:
                st.write(desc)


# ---------------------------------------------------------------------
# Halaman 2: Proyek Saya
# ---------------------------------------------------------------------
PROJECTS = [
    {
        "title": "🦺 Construction Helmet Detection",
        "tech": "Python · YOLOv8 (Ultralytics) · OpenCV · ONNX Runtime",
        "desc": (
            "Melatih dan membandingkan 3 konfigurasi YOLOv8 untuk mendeteksi Hardhat / NO-Hardhat "
            "pada dataset 44 ribu gambar, memakai weighted sampling untuk menangani ketidakseimbangan "
            "kelas. Model terbaik (YOLOv8s) diekspor ke ONNX dengan selisih mAP kurang dari 0.005."
        ),
        "metrics": [("mAP@0.5", "0.904"), ("mAP@0.5:0.95", "0.559")],
        "image": "helmet.png",
        "url": "https://github.com/Jharmi22/Construction_Helmet_Detection-",
    },
    {
        "title": "💬 RAG Chatbot: Consumer Behavior Knowledge Assistant",
        "tech": "Python · ChromaDB · Sentence-Transformers (multilingual-e5) · Gemini API",
        "desc": (
            "Chatbot Retrieval-Augmented Generation dengan section-aware chunking, pencarian vektor, "
            "dan manajemen knowledge base (tambah, ganti, hapus). Ukuran chunk dan setup embedding "
            "di-tuning, dan chatbot menolak 3 dari 3 pertanyaan di luar cakupan tanpa halusinasi."
        ),
        "metrics": [("Hit@3", "1.0"), ("MRR", "0.938")],
        "image": "rag.png",
        "url": "https://github.com/Jharmi22/RAG-Chatbot_Consumer-Behavior-Knowledge-Assistant",
    },
    {
        "title": "🧋 Generative AI Product Advertising (Es Teh)",
        "tech": "Python · Stable Diffusion 1.5 · Diffusers · ControlNet · IP-Adapter · LoRA",
        "desc": (
            "Menghasilkan visual iklan dari satu foto produk memakai inpainting, ControlNet, "
            "IP-Adapter, dan LoRA sambil menjaga piksel produk asli. Berbagai teknik dan parameter "
            "(seed, control scale) dibandingkan secara sistematis untuk mencari keseimbangan antara "
            "fidelity dan kreativitas."
        ),
        "metrics": [],
        "image": "esteh.png",
        "url": "https://github.com/Jharmi22/Generative_AI_Product-Advertising--Es-Teh-",
    },
]


def page_projects():
    header()
    st.subheader("Proyek Saya")
    st.write("Tiga project Data Science & AI yang pernah saya kerjakan. Kode lengkapnya ada di GitHub.")
    for p in PROJECTS:
        with st.container(border=True):
            img_col, text_col = st.columns([2, 3])
            with img_col:
                img = ASSETS / p["image"]
                if img.exists():
                    st.image(str(img), width="stretch")
            with text_col:
                st.markdown(f"### {p['title']}")
                st.caption(p["tech"])
                st.write(p["desc"])
                if p["metrics"]:
                    cols = st.columns(len(p["metrics"]))
                    for col, (label, value) in zip(cols, p["metrics"]):
                        col.metric(label, value)
                st.link_button("🔗 Lihat di GitHub", p["url"])


# ---------------------------------------------------------------------
# Halaman 3: Prediksi berbasis model
# ---------------------------------------------------------------------
def validate_csv(df):
    """Mengembalikan daftar pesan error. Kosong berarti valid."""
    errors = []
    if df.empty:
        return ["File CSV tidak berisi baris data."]
    missing = [c for c in FEATURES if c not in df.columns]
    if missing:
        errors.append(
            f"Kolom wajib tidak ditemukan ({len(missing)} kolom): "
            + ", ".join(missing[:5]) + (" ..." if len(missing) > 5 else ""))
        return errors
    data = df[FEATURES]
    non_numeric = [c for c in FEATURES if not pd.api.types.is_numeric_dtype(data[c])]
    if non_numeric:
        errors.append("Kolom harus berisi angka: " + ", ".join(non_numeric[:5]))
    if data.isna().any().any():
        n = int(data.isna().any(axis=1).sum())
        errors.append(f"Ada nilai kosong pada {n} baris. Lengkapi dulu datanya.")
    return errors


def page_predict():
    header()
    st.subheader("Prediksi dengan Model yang Sudah Dilatih")
    st.write(
        "Unggah file CSV berisi fitur, pilih model, lalu klik tombol untuk menjalankan "
        "prediksi. Model dilatih pada dataset **Breast Cancer Wisconsin** (30 fitur numerik) "
        "sebagai demo pipeline."
    )
    st.warning("Ini demo pembelajaran, bukan alat diagnosis medis.")

    model_name = st.selectbox("Pilih model", list(MODELS.keys()))

    st.download_button(
        "⬇️ Unduh contoh CSV untuk dicoba",
        X_TEST.head(10).to_csv(index=False).encode("utf-8"),
        file_name="contoh_input.csv", mime="text/csv")

    uploaded = st.file_uploader("Unggah file CSV", type=["csv"])

    if uploaded is None:
        st.info(f"CSV harus memiliki {len(FEATURES)} kolom fitur dengan nama yang sama "
                "seperti contoh CSV di atas.")
        with st.expander("Lihat daftar kolom yang dibutuhkan"):
            st.write(FEATURES)
        return

    try:
        df = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"File tidak bisa dibaca sebagai CSV: {exc}")
        return

    st.write(f"Pratinjau data ({len(df)} baris):")
    st.dataframe(df.head(), width="stretch")

    errors = validate_csv(df)
    if errors:
        for e in errors:
            st.error(e)
        return
    st.success("Validasi berhasil: kolom dan tipe data sesuai.")

    if st.button("🚀 Jalankan Prediksi", type="primary"):
        model = TRAINED[model_name]
        data = df[FEATURES]
        proba = model.predict_proba(data)
        result = df.copy()
        result["prediksi"] = [CLASS_NAMES[i] for i in proba.argmax(axis=1)]
        result["keyakinan"] = proba.max(axis=1).round(3)
        st.session_state["pred_result"] = (model_name, result)

    saved = st.session_state.get("pred_result")
    if saved:
        used_model, result = saved
        st.subheader(f"Hasil prediksi ({used_model})")
        c1, c2 = st.columns([2, 1])
        with c1:
            show_cols = ["prediksi", "keyakinan"] + [c for c in result.columns
                                                     if c not in ("prediksi", "keyakinan")]
            st.dataframe(result[show_cols], width="stretch")
        with c2:
            st.write("Jumlah per kelas")
            st.bar_chart(result["prediksi"].value_counts())
        st.download_button("⬇️ Unduh hasil (CSV)",
                           result.to_csv(index=False).encode("utf-8"),
                           file_name="hasil_prediksi.csv", mime="text/csv")


# ---------------------------------------------------------------------
# Halaman 4: Visualisasi model dan data
# ---------------------------------------------------------------------
def page_visual():
    header()
    st.subheader("Visualisasi Data dan Performa Model")

    tab_data, tab_model = st.tabs(["📈 Dataset", "🤖 Performa Model"])

    with tab_data:
        df = X_ALL.copy()
        df["kelas"] = Y_ALL.map(dict(enumerate(CLASS_NAMES)))
        c1, c2, c3 = st.columns(3)
        c1.metric("Jumlah sampel", len(df))
        c2.metric("Jumlah fitur", len(FEATURES))
        c3.metric("Jumlah kelas", len(CLASS_NAMES))

        left, right = st.columns(2)
        with left:
            st.markdown("**Distribusi kelas**")
            fig, ax = plt.subplots(figsize=(5, 3.5))
            sns.countplot(data=df, x="kelas", ax=ax, palette="Set2", hue="kelas", legend=False)
            show_fig(fig)
        with right:
            feat = st.selectbox("Pilih fitur untuk distribusi", FEATURES)
            fig, ax = plt.subplots(figsize=(5, 3.5))
            sns.histplot(data=df, x=feat, hue="kelas", kde=True, ax=ax)
            show_fig(fig)

        st.markdown("**Korelasi antar fitur (10 fitur rata-rata)**")
        corr = X_ALL[FEATURES[:10]].corr()
        fig, ax = plt.subplots(figsize=(9, 6))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax,
                    annot_kws={"size": 7})
        show_fig(fig)

    with tab_model:
        name = st.selectbox("Pilih model yang divisualisasikan", list(MODELS.keys()))
        model = TRAINED[name]
        pred = model.predict(X_TEST)

        a, b, c, d = st.columns(4)
        a.metric("Accuracy", f"{accuracy_score(Y_TEST, pred):.3f}")
        b.metric("Precision", f"{precision_score(Y_TEST, pred):.3f}")
        c.metric("Recall", f"{recall_score(Y_TEST, pred):.3f}")
        d.metric("F1-score", f"{f1_score(Y_TEST, pred):.3f}")

        left, right = st.columns(2)
        with left:
            st.markdown("**Confusion matrix (data uji)**")
            cm = confusion_matrix(Y_TEST, pred)
            fig, ax = plt.subplots(figsize=(5, 4))
            sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax,
                        xticklabels=CLASS_NAMES, yticklabels=CLASS_NAMES)
            ax.set_xlabel("Prediksi")
            ax.set_ylabel("Aktual")
            show_fig(fig)
        with right:
            st.markdown("**Learning curve (5-fold CV)**")
            sizes, tr, va = get_learning_curve(name)
            fig, ax = plt.subplots(figsize=(5, 4))
            ax.plot(sizes, tr, "o-", label="Training")
            ax.plot(sizes, va, "o-", label="Validasi")
            ax.set_xlabel("Jumlah data latih")
            ax.set_ylabel("Accuracy")
            ax.legend()
            ax.grid(alpha=0.3)
            show_fig(fig)

        st.markdown("**Perbandingan semua model**")
        rows = []
        for n, m in TRAINED.items():
            p = m.predict(X_TEST)
            rows.append({"Model": n,
                         "Accuracy": accuracy_score(Y_TEST, p),
                         "Precision": precision_score(Y_TEST, p),
                         "Recall": recall_score(Y_TEST, p),
                         "F1-score": f1_score(Y_TEST, p)})
        st.dataframe(pd.DataFrame(rows).set_index("Model").round(3),
                     width="stretch")


# ---------------------------------------------------------------------
# Navigasi
# ---------------------------------------------------------------------
PAGES = {
    "🏠 Tentang Saya": page_about,
    "🗂️ Proyek Saya": page_projects,
    "🔮 Prediksi Model": page_predict,
    "📊 Visualisasi Model & Data": page_visual,
}

st.sidebar.title("Navigasi")
choice = st.sidebar.radio("Pilih halaman", list(PAGES.keys()), label_visibility="collapsed")
st.sidebar.divider()
st.sidebar.caption(f"© {NAME}")
PAGES[choice]()
