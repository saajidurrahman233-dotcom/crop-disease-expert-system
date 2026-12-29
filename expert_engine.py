from dataclasses import dataclass
from typing import Iterable


SYMPTOMS = {
    "tanaman_jagung": "Tanaman jagung",
    "tanaman_kentang": "Tanaman kentang",
    "tanaman_padi": "Tanaman padi",
    "tanaman_gandum": "Tanaman gandum",
    "tanaman_tebu": "Tanaman tebu",
    "bintik_oranye": "Bintik/bercak oranye atau cokelat",
    "bintik_kuning": "Bintik atau karat kuning",
    "bintik_abu": "Bintik abu-abu atau persegi panjang",
    "bercak_cokelat": "Bercak cokelat atau cokelat tua",
    "lesi_panjang": "Lesi memanjang pada daun",
    "daun_menguning": "Daun menguning",
    "batang_merah": "Batang/jaringan berwarna merah",
    "batang_lunak": "Batang/leher lunak atau membusuk",
    "kondisi_sehat": "Tidak ada gejala penyakit yang mencolok",
    "malai_menguning": "Malai atau kepala padi menguning",
}


DISEASES = {
    "Corn___Common_Rust": ("Karat daun jagung", "Jagung", "Pisahkan tanaman terinfeksi, kurangi kelembapan kanopi, dan konsultasikan fungisida berlabel kepada penyuluh."),
    "Corn___Healthy": ("Jagung sehat", "Jagung", "Pertahankan pemupukan seimbang, pengairan memadai, dan pemantauan rutin."),
    "Potato___Late_Blight": ("Blight akhir kentang", "Kentang", "Segera isolasi tanaman, jaga kelembapan rendah, dan konsultasikan tindakan cepat kepada penyuluh."),
    "Potato___Healthy": ("Kentang sehat", "Kentang", "Pertahankan sanitasi alat, rotasi tanaman, dan pemantauan rutin."),
    "Rice___Leaf_Blast": ("Blas daun padi", "Padi", "Kurangi nitrogen berlebihan, jaga drainase, dan gunakan varietas/tindakan yang direkomendasikan."),
    "Rice___Healthy": ("Padi sehat", "Padi", "Pertahankan pemantauan, pengairan, dan pemupukan seimbang."),
    "Wheat___Yellow_Rust": ("Karat kuning gandum", "Gandum", "Pantau penyebaran, gunakan varietas tahan, dan ikuti rekomendasi penyuluh setempat."),
    "Sugarcane_Red_Rot": ("Busuk merah tebu", "Tebu", "Gunakan bibit sehat, isolasi tanaman sakit, dan lakukan sanitasi alat kebun."),
}


@dataclass(frozen=True)
class Rule:
    id: str
    disease: str
    symptoms: tuple[str, ...]
    source: str


RULES = [
    Rule("R01", "Corn___Common_Rust", ("tanaman_jagung", "bintik_oranye"), "Dataset lokal: Corn/Corn___Common_Rust"),
    Rule("R02", "Corn___Common_Rust", ("tanaman_jagung", "bintik_oranye", "daun_menguning"), "Dataset lokal: Corn/Corn___Common_Rust"),
    Rule("R03", "Corn___Common_Rust", ("tanaman_jagung", "bintik_oranye", "lesi_panjang"), "Dataset lokal: Corn/Corn___Common_Rust"),
    Rule("R04", "Corn___Common_Rust", ("tanaman_jagung", "bintik_oranye", "bercak_cokelat"), "Dataset lokal: Corn/Corn___Common_Rust"),
    Rule("R05", "Corn___Common_Rust", ("tanaman_jagung", "bintik_oranye", "batang_lunak"), "Dataset lokal: Corn/Corn___Common_Rust"),
    Rule("R06", "Corn___Healthy", ("tanaman_jagung", "kondisi_sehat"), "Dataset lokal: Corn/Corn___Healthy"),
    Rule("R07", "Corn___Healthy", ("tanaman_jagung", "kondisi_sehat", "daun_menguning"), "Dataset lokal: Corn/Corn___Healthy"),
    Rule("R08", "Corn___Healthy", ("tanaman_jagung", "kondisi_sehat", "bintik_abu"), "Dataset lokal: Corn/Corn___Healthy"),
    Rule("R09", "Potato___Late_Blight", ("tanaman_kentang", "bintik_oranye"), "Dataset lokal: Potato/Potato___Late_Blight"),
    Rule("R10", "Potato___Late_Blight", ("tanaman_kentang", "bintik_oranye", "batang_lunak"), "Dataset lokal: Potato/Potato___Late_Blight"),
    Rule("R11", "Potato___Late_Blight", ("tanaman_kentang", "bintik_oranye", "daun_menguning"), "Dataset lokal: Potato/Potato___Late_Blight"),
    Rule("R12", "Potato___Late_Blight", ("tanaman_kentang", "bercak_cokelat", "batang_lunak"), "Dataset lokal: Potato/Potato___Late_Blight"),
    Rule("R13", "Potato___Late_Blight", ("tanaman_kentang", "batang_lunak", "lesi_panjang"), "Dataset lokal: Potato/Potato___Late_Blight"),
    Rule("R14", "Potato___Healthy", ("tanaman_kentang", "kondisi_sehat"), "Dataset lokal: Potato/Potato___Healthy"),
    Rule("R15", "Potato___Healthy", ("tanaman_kentang", "kondisi_sehat", "daun_menguning"), "Dataset lokal: Potato/Potato___Healthy"),
    Rule("R16", "Potato___Healthy", ("tanaman_kentang", "kondisi_sehat", "bintik_abu"), "Dataset lokal: Potato/Potato___Healthy"),
    Rule("R17", "Rice___Leaf_Blast", ("tanaman_padi", "lesi_panjang"), "Dataset lokal: Rice/Rice___Leaf_Blast"),
    Rule("R18", "Rice___Leaf_Blast", ("tanaman_padi", "lesi_panjang", "bintik_oranye"), "Dataset lokal: Rice/Rice___Leaf_Blast"),
    Rule("R19", "Rice___Leaf_Blast", ("tanaman_padi", "lesi_panjang", "bercak_cokelat"), "Dataset lokal: Rice/Rice___Leaf_Blast"),
    Rule("R20", "Rice___Leaf_Blast", ("tanaman_padi", "lesi_panjang", "bintik_abu"), "Dataset lokal: Rice/Rice___Leaf_Blast"),
    Rule("R21", "Rice___Leaf_Blast", ("tanaman_padi", "lesi_panjang", "batang_lunak"), "Dataset lokal: Rice/Rice___Leaf_Blast"),
    Rule("R22", "Rice___Healthy", ("tanaman_padi", "kondisi_sehat"), "Dataset lokal: Rice/Rice___Healthy"),
    Rule("R23", "Rice___Healthy", ("tanaman_padi", "kondisi_sehat", "malai_menguning"), "Dataset lokal: Rice/Rice___Healthy"),
    Rule("R24", "Rice___Healthy", ("tanaman_padi", "kondisi_sehat", "daun_menguning"), "Dataset lokal: Rice/Rice___Healthy"),
    Rule("R25", "Wheat___Yellow_Rust", ("tanaman_gandum", "bintik_kuning"), "Dataset lokal: Wheat/Wheat___Yellow_Rust"),
    Rule("R26", "Wheat___Yellow_Rust", ("tanaman_gandum", "bintik_kuning", "daun_menguning"), "Dataset lokal: Wheat/Wheat___Yellow_Rust"),
    Rule("R27", "Wheat___Yellow_Rust", ("tanaman_gandum", "bintik_kuning", "bercak_cokelat"), "Dataset lokal: Wheat/Wheat___Yellow_Rust"),
    Rule("R28", "Wheat___Yellow_Rust", ("tanaman_gandum", "bintik_kuning", "lesi_panjang"), "Dataset lokal: Wheat/Wheat___Yellow_Rust"),
    Rule("R29", "Sugarcane_Red_Rot", ("tanaman_tebu", "batang_merah"), "Dataset lokal: sugarcane/Red Rot"),
    Rule("R30", "Sugarcane_Red_Rot", ("tanaman_tebu", "batang_merah", "batang_lunak"), "Dataset lokal: sugarcane/Red Rot"),
    Rule("R31", "Sugarcane_Red_Rot", ("tanaman_tebu", "batang_merah", "daun_menguning"), "Dataset lokal: sugarcane/Red Rot"),
]


def fuzzy_mamdani(value: float) -> tuple[float, float, float]:
    value = max(0.0, min(100.0, value))
    low = max(0.0, min(1.0, (50.0 - value) / 50.0)) if value <= 50 else 0.0
    medium = max(0.0, min(1.0, (value - 25.0) / 25.0, (75.0 - value) / 25.0))
    high = max(0.0, min(1.0, (value - 50.0) / 50.0)) if value >= 50 else 0.0
    return low, medium, high


def mamdani_defuzzify(value: float) -> tuple[float, tuple[float, float, float]]:
    low, medium, high = fuzzy_mamdani(value)
    numerator = low * 0.0 + medium * 50.0 + high * 100.0
    denominator = low + medium + high
    output = numerator / denominator if denominator else 0.0
    return output, (low, medium, high)


def backward_chain(selected: dict[str, float]) -> tuple[list[dict], list[dict]]:
    conclusions: list[dict] = []
    trace: list[dict] = []
    disease_by_rule = {}

    for goal in DISEASES:
        disease_by_rule[goal] = [rule for rule in RULES if rule.disease == goal]
        trace.append({
            "Rule": "-",
            "Tujuan": DISEASES[goal][0],
            "Kondisi IF": "Cari kaidah yang menyimpulkan tujuan ini",
            "Aktivasi Mamdani": 0.0,
            "Keyakinan input": 0.0,
            "Keputusan": "TUJUAN",
            "Sumber": "Mesin inferensi backward chaining",
        })

        for rule in disease_by_rule[goal]:
            missing = [s for s in rule.symptoms if s not in selected]
            if missing:
                trace.append({
                    "Rule": rule.id,
                    "Tujuan": DISEASES[goal][0],
                    "Kondisi IF": " DAN ".join(SYMPTOMS[s] for s in rule.symptoms),
                    "Aktivasi Mamdani": 0.0,
                    "Keyakinan input": 0.0,
                    "Keputusan": "TIDAK TERBUKTI",
                    "Sumber": rule.source,
                })
                continue

            raw_confidence = min(selected[s] for s in rule.symptoms)
            activation, memberships = mamdani_defuzzify(raw_confidence)
            trace.append({
                "Rule": rule.id,
                "Tujuan": DISEASES[goal][0],
                "Kondisi IF": " DAN ".join(SYMPTOMS[s] for s in rule.symptoms),
                "Aktivasi Mamdani": round(activation / 100.0, 3),
                "Keyakinan input": round(raw_confidence, 1),
                "Keputusan": "TERPICU" if activation >= 40 else "DI BAWAH AMBANG",
                "Sumber": rule.source,
                "Low/Medium/High": "/".join(f"{v:.2f}" for v in memberships),
            })
            if activation >= 40:
                conclusions.append({
                    "disease": goal,
                    "name": DISEASES[goal][0],
                    "crop": DISEASES[goal][1],
                    "confidence": activation,
                    "rule": rule.id,
                    "recommendation": DISEASES[goal][2],
                })

    best_by_disease = {}
    for item in conclusions:
        prior = best_by_disease.get(item["disease"])
        if prior is None or item["confidence"] > prior["confidence"]:
            best_by_disease[item["disease"]] = item
    return sorted(best_by_disease.values(), key=lambda item: item["confidence"], reverse=True), trace


def test_cases() -> list[dict]:
    return [
        {
            "name": "Karat daun jagung",
            "facts": {"tanaman_jagung": 100.0, "bintik_oranye": 90.0, "daun_menguning": 70.0},
            "expected": "Corn___Common_Rust",
        },
        {
            "name": "Blight akhir kentang",
            "facts": {"tanaman_kentang": 100.0, "bintik_oranye": 85.0, "batang_lunak": 80.0},
            "expected": "Potato___Late_Blight",
        },
        {
            "name": "Blas daun padi",
            "facts": {"tanaman_padi": 100.0, "lesi_panjang": 90.0, "bintik_oranye": 80.0},
            "expected": "Rice___Leaf_Blast",
        },
        {
            "name": "Karat kuning gandum",
            "facts": {"tanaman_gandum": 100.0, "bintik_kuning": 95.0, "daun_menguning": 80.0},
            "expected": "Wheat___Yellow_Rust",
        },
        {
            "name": "Busuk merah tebu",
            "facts": {"tanaman_tebu": 100.0, "batang_merah": 90.0, "batang_lunak": 75.0},
            "expected": "Sugarcane_Red_Rot",
        },
        {
            "name": "Jagung sehat",
            "facts": {"tanaman_jagung": 100.0, "kondisi_sehat": 90.0},
            "expected": "Corn___Healthy",
        },
    ]


def run_test_cases() -> list[dict]:
    results = []
    for case in test_cases():
        conclusions, _ = backward_chain(case["facts"])
        actual = conclusions[0]["disease"] if conclusions else None
        results.append({
            "Kasus": case["name"],
            "Ekspektasi": DISEASES[case["expected"]][0],
            "Hasil": DISEASES[actual][0] if actual else "Tidak ada kesimpulan",
            "Status": "LULUS" if actual == case["expected"] else "GAGAL",
        })
    return results
