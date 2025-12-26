def calculate_dose(weight, medicine, age, kidney=False, liver=False):
    medications = {
        "Paracetamol": {"dose_per_kg": 15, "max_total": 4000, "img": "https://i.imgur.com/Zb1ZV5Y.png"},
        "Ibuprofen": {"dose_per_kg": 10, "max_total": 1200, "img": "https://i.imgur.com/DXvRjoT.png"},
        "Amoxicillin": {"dose_per_kg": 20, "max_total": 1000, "img": "https://i.imgur.com/HeqN4fq.png"},
        "Aspirin": {"dose_per_kg": 10, "max_total": 4000, "img": "https://i.imgur.com/68Uv0Pm.png"},
        "Metformin": {"dose_per_kg": 15, "max_total": 2000, "img": "https://i.imgur.com/bUPwPfH.png"},
        "Cefalexin": {"dose_per_kg": 25, "max_total": 4000, "img": "https://i.imgur.com/fY3Yj8v.png"},
        "Lisinopril": {"dose_per_kg": 0.5, "max_total": 40, "img": "https://i.imgur.com/yfFqFJ5.png"},
        "Simvastatin": {"dose_per_kg": 0.5, "max_total": 80, "img": "https://i.imgur.com/3GcyVwU.png"},
        "Omeprazole": {"dose_per_kg": 1, "max_total": 80, "img": "https://i.imgur.com/E6tK7yx.png"},
        "Azithromycin": {"dose_per_kg": 10, "max_total": 500, "img": "https://i.imgur.com/7z2r1yj.png"}
    }

    if medicine not in medications:
        return None

    dose_per_kg = medications[medicine]["dose_per_kg"]
    max_total = medications[medicine]["max_total"]
    img_url = medications[medicine]["img"]

    dose = weight * dose_per_kg

    if kidney or liver:
        dose *= 0.7

    if age < 12:
        dose *= 0.8
    elif age > 65:
        dose *= 0.9

    dose = min(dose, max_total)

    return round(dose), max_total, img_url
