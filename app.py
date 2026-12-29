from pathlib import Path

import pandas as pd
import streamlit as st

from expert_engine import (
    DISEASES,
    RULES,
    SYMPTOMS,
    backward_chain,
    run_test_cases,
)


st.set_page_config(
    page_title="Sistem Pakar Penyakit Tanaman",
    page_icon=":material/eco:",
    layout="wide",
)

DATASET_ROOT = Path(__file__).parent / "Crop Diseases" / "Crop___Disease"
DATASET_MANIFEST = Path(__file__).parent / "dataset_manifest.csv"


def dataset_counts() -> pd.DataFrame:
    if DATASET_MANIFEST.exists():
        return pd.read_csv(DATASET_MANIFEST)

    rows = []
    if not DATASET_ROOT.exists():
        return pd.DataFrame(rows)
    for crop_dir in DATASET_ROOT.iterdir():
        if not crop_dir.is_dir():
            continue
        for class_dir in crop_dir.iterdir():
            if class_dir.is_dir():
                rows.append({
                    "Tanaman": crop_dir.name,
                    "Kelas": class_dir.name,
                    "Jumlah gambar": sum(1 for path in class_dir.iterdir() if path.is_file()),
                })
    return pd.DataFrame(rows)


st.title("Sistem Pakar Penyakit Tanaman", icon=":material/eco:")

step_1, step_2, step_3 = st.columns(3)
with step_1:
    st.container(border=True).markdown(
        "**1. Pilih tanaman**\n\nTentukan jenis tanaman yang akan diperiksa."
    )
with step_2:
    st.container(border=True).markdown(
        "**2. Pilih gejala**\n\nPilih gejala yang terlihat dan tetapkan tingkat keyakinannya."
    )
with step_3:
    st.container(border=True).markdown(
        "**3. Lihat diagnosis**\n\nAnalisis akan menampilkan diagnosis, keyakinan, dan saran."
    )

with st.sidebar:
    st.header("Ringkasan sistem", icon=":material/analytics:")
    st.metric("Kaidah produksi", len(RULES), help="Aturan IF–THEN yang digunakan mesin inferensi.")
    st.metric("Kesimpulan", len(DISEASES), help="Jumlah diagnosis yang tersedia.")
    st.metric("Gejala", len(SYMPTOMS), help="Gejala dan kriteria yang dapat dipilih.")

tab_consult, tab_rules, tab_dataset, tab_tests, tab_ref = st.tabs([
    ":material/search: Konsultasi",
    ":material/menu_book: Basis pengetahuan",
    ":material/database: Dataset",
    ":material/science: Kasus uji",
    ":material/library_books: Rujukan",
])

with tab_consult:
    st.subheader("Konsultasi diagnosis", icon=":material/psychology:")
    st.caption("Ikuti tiga langkah di atas, lalu pilih **Analisis diagnosis**.")

    crop = st.segmented_control(
        "1. Pilih tanaman",
        ["Jagung", "Kentang", "Padi", "Gandum", "Tebu"],
        default="Jagung",
        help="Jenis tanaman menentukan gejala yang relevan.",
    )
    crop_map = {
        "Jagung": "tanaman_jagung",
        "Kentang": "tanaman_kentang",
        "Padi": "tanaman_padi",
        "Gandum": "tanaman_gandum",
        "Tebu": "tanaman_tebu",
    }
    selected = {crop_map[crop]: 100.0}

    symptom_choices = [
        symptom for symptom in SYMPTOMS
        if symptom not in crop_map.values()
    ]
    chosen = st.multiselect(
        "2. Pilih gejala yang diamati",
        options=[SYMPTOMS[symptom] for symptom in symptom_choices],
        default=[],
        placeholder="Ketik untuk mencari gejala, lalu pilih...",
        help="Dapat memilih lebih dari satu gejala.",
        key="selected_symptoms",
    )
    label_to_key = {label: key for key, label in SYMPTOMS.items()}
    for label in chosen:
        key = label_to_key[label]
        selected[key] = st.slider(
            f"3. Tingkat keyakinan — {label}",
            min_value=0,
            max_value=100,
            value=75,
            step=5,
            key=f"cf_{key}",
            help="Geser sesuai seberapa yakin gejala tersebut terlihat.",
        )

    if st.button("Analisis diagnosis", type="primary", icon=":material/search:", width="stretch"):
        conclusions, trace = backward_chain(selected)
        if conclusions:
            top = conclusions[0]
            result_card = st.container(border=True)
            with result_card:
                st.success(
                    f"Diagnosis teratas: **{top['name']}**",
                    icon=":material/check_circle:",
                )
                confidence_col, crop_col = st.columns(2)
                confidence_col.metric("Keyakinan", f"{top['confidence']:.1f}%")
                crop_col.metric("Tanaman", top["crop"])
                st.write("**Tindakan awal:**")
                st.write(top["recommendation"])

            st.subheader("Hasil backward chaining")
            result_df = pd.DataFrame([
                {
                    "Diagnosis": item["name"],
                    "Tanaman": item["crop"],
                    "Keyakinan": f"{item['confidence']:.1f}%",
                    "Rule pemicu": item["rule"],
                }
                for item in conclusions
            ])
            st.dataframe(
                result_df,
                hide_index=True,
                alt="Daftar diagnosis, keyakinan, tanaman, dan rule pemicu hasil mesin inferensi",
            )

            with st.expander("Lihat jejak kaidah", icon=":material/route:"):
                st.caption("Tabel ini menjelaskan kaidah yang diperiksa dan nilai aktivasi Mamdani.")
                st.dataframe(
                    pd.DataFrame(trace),
                    hide_index=True,
                    alt="Jejak kaidah backward chaining beserta aktivasi fuzzy Mamdani",
                )
        else:
            st.warning(
                "Tidak ada kaidah yang terpicu cukup kuat.",
                icon=":material/help:",
            )
            st.caption("Coba tambahkan gejala yang terlihat atau tingkatkan keyakinannya.")

with tab_rules:
    st.subheader("Basis pengetahuan IF–THEN")
    rule_rows = [
        {
            "ID": rule.id,
            "IF": " DAN ".join(SYMPTOMS[symptom] for symptom in rule.symptoms),
            "THEN": DISEASES[rule.disease][0],
            "Sumber": rule.source,
        }
        for rule in RULES
    ]
    st.dataframe(
        pd.DataFrame(rule_rows),
        hide_index=True,
        alt="Tabel kaidah produksi IF THEN beserta diagnosis dan sumber",
    )

with tab_dataset:
    st.subheader("Ringkasan dataset")
    counts = dataset_counts()
    if counts.empty:
        st.warning("Folder dataset tidak ditemukan pada jalur yang diharapkan.")
    else:
        st.dataframe(
            counts,
            hide_index=True,
            alt="Ringkasan jumlah gambar per kelas dataset penyakit tanaman",
        )
        st.metric("Total gambar", int(counts["Jumlah gambar"].sum()))

with tab_tests:
    st.subheader("Kasus uji inferensi")
    st.write("Kasus uji menjalankan mesin yang sama dengan antarmuka konsultasi dan membandingkan hasil teratas dengan ekspektasi.")
    test_df = pd.DataFrame(run_test_cases())
    st.dataframe(
        test_df,
        hide_index=True,
        alt="Tabel hasil kasus uji backward chaining",
    )
    passed = int((test_df["Status"] == "LULUS").sum())
    st.metric("Kasus lulus", f"{passed}/{len(test_df)}")

with tab_ref:
    st.subheader("Sumber rujukan")
    st.markdown(
        """
- **Dataset lokal:** folder `Crop Diseases/Crop___Disease`.
- **Sumber diagnosis:** nama folder kelas dataset lokal, misalnya `Corn___Common_Rust`, `Potato___Late_Blight`, dan `Sugarcane/Red Rot`.
- **Basis pengetahuan:** kaidah IF–THEN pada tab Basis pengetahuan dengan sumber kelas dataset per kaidah.
- **Metode ketidakpastian:** Fuzzy Mamdani dengan fungsi keanggotaan rendah, sedang, dan tinggi serta defuzzifikasi centroid singleton.
- **Mesin inferensi:** backward chaining berbasis tujuan (`goal`) penyakit dan pembuktian kondisi IF.
- **Catatan:** diagnosis sistem ini bersifat pendukung keputusan dan bukan pengganti pemeriksaan laboratorium atau penyuluh pertanian.
"""
    )
