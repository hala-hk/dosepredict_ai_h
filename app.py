import streamlit as st
from dose_model import calculate_dose

st.set_page_config(
    page_title="💊 DosePredict AI",
    layout="centered"
)

# خلفية زهري واضحة مع !important
st.markdown("""
<style>
body {
    background-color: #ffe6f0 !important;
}
h1, h2, h3 {
    color: #d6336c;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.markdown("## 🧬 BIOSYNC")
st.markdown("### 🤖 DosePredict AI")
st.write("💡 نظام ذكي لتحديد الجرعات الدوائية بشكل شخصي")

st.markdown("---")

name = st.text_input("👤 الاسم الكامل")
age = st.number_input("🎂 العمر", min_value=1, max_value=100)
weight = st.number_input("⚖️ الوزن (كغ)", min_value=10, max_value=200)

medicine = st.selectbox("💊 اختر الدواء", [
    "Paracetamol", "Ibuprofen", "Amoxicillin", "Aspirin", 
    "Metformin", "Cefalexin", "Lisinopril", "Simvastatin", 
    "Omeprazole", "Azithromycin"
])

st.markdown("### 🏥 الحالة الصحية")
kidney = st.checkbox("🫁 يعاني من مرض في الكلى")
liver = st.checkbox("🧠 يعاني من مرض في الكبد")

st.markdown("---")

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("🧮 احسب الجرعة"):
    if not name:
        st.warning("⚠️ الرجاء إدخال الاسم")
    else:
        dose, max_total, img_url = calculate_dose(weight, medicine, age, kidney, liver)
        if dose is None:
            st.error("❌ الدواء غير معروف")
        else:
            risk = "🟢 منخفض"
            if kidney or liver:
                risk = "🔴 مرتفع"

            st.image(img_url, width=120)

            st.success(f"👤 الاسم: {name}")
            st.success(f"💊 الدواء: {medicine}")
            st.success(f"💊 الجرعة المقترحة: {dose} mg")
            st.info(f"⚠️ مستوى الخطر: {risk}")
            st.info(f"💡 الحد الأقصى للجرعة: {max_total} mg")

            st.session_state.history.append({
                "الاسم": name,
                "الدواء": medicine,
                "الجرعة": dose,
                "الخطر": risk
            })

if st.session_state.history:
    st.markdown("---")
    st.markdown("### 📝 سجل الجرعات")
    st.table(st.session_state.history)
