

import streamlit as st
import random

# إعدادات الصفحة
st.set_page_config(page_title="لعبة المافيا", page_icon="🕵️")

st.title("🕵️ موزع أدوار المافيا")

# إذا كانت الأدوار غير موزعة، نقوم بتهيئتها
if 'game_roles' not in st.session_state:
    st.session_state.game_roles = {}
    st.session_state.players = []

# إدخال أسماء اللاعبين (للمدير فقط)
with st.expander("إعدادات اللعبة (للمدير)"):
    names_input = st.text_area("أدخل أسماء اللاعبين (فصل بينهم بفارزة):")
    mafia_count = st.number_input("عدد المافيا", min_value=1, value=1)
    
    if st.button("توزيع الأدوار"):
        players = [name.strip() for name in names_input.split(",") if name.strip()]
        if len(players) < (mafia_count + 2):
            st.error("عدد اللاعبين قليل جداً!")
        else:
            roles = (["مافيا"] * mafia_count) + ["دكتور", "محقق"]
            while len(roles) < len(players):
                roles.append("مواطن")
            
            random.shuffle(roles)
            st.session_state.game_roles = dict(zip(players, roles))
            st.success("تم توزيع الأدوار بسرية!")

# واجهة اللاعب
st.divider()
player_name = st.selectbox("اختار اسمك لرؤية دورك:", [""] + list(st.session_state.game_roles.keys()))

if player_name:
    if st.button("أظهر دوري"):
        role = st.session_state.game_roles[player_name]
        
        # عرض النص والصورة بناءً على الشخصية
        if role == "مافيا":
            st.error(f"أنت: {role} 🔫")
            st.image("mafia.jpg", caption="حافظ على سريتك واقضِ عليهم!")
            
        elif role == "دكتور":
            st.warning(f"أنت: {role} ⚕️")
            st.image("doctor.jpg", caption="اختيارك الصحيح ينقذ حياة!")
            
        elif role == "محقق":
            st.info(f"أنت: {role} 🔍")
            st.image("detective.jpg", caption="ابحث عن الحقيقة...")
            
        else: # المواطن
            st.success(f"أنت: {role} 🏠")
            st.image("citizen.jpg", caption="حاول كشف المافيا قبل فوات الأوان")