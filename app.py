import streamlit as st
from logic import get_pdf_text, azure_ai_call, generate_smart_study_plan

# إعدادات الصفحة
st.set_page_config(page_title="Learning Hub AI", page_icon="🎓", layout="wide")

# تحسين الـ UI وحل مشكلة الشفافية
st.markdown("""
    <style>
    /* تنسيق الزراير */
    .stButton>button { 
        width: 100%; border-radius: 8px; font-weight: bold; height: 3.5em;
        background-color: #0078D4; color: white !important; transition: 0.3s;
    }
    .stButton>button:hover { background-color: #005A9E; border: 1px solid white; }
    
    /* صندوق النتائج (حل مشكلة الكلام الشفاف) */
    .result-box { 
        background-color: #ffffff; padding: 25px; border-radius: 12px; 
        border-left: 8px solid #0078D4; color: #1E1E1E !important; 
        box-shadow: 0px 4px 10px rgba(0,0,0,0.1); margin-top: 15px;
    }
    .result-box * { color: #1E1E1E !important; } /* إجبار كل العناصر داخل الصندوق على اللون الأسود */
    
    /* تعديل شكل التنبيهات */
    .stAlert { border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2800/2800015.png", width=70)
    st.title("Control Panel")
    st.markdown("---")
    language = st.selectbox("Response Language", ["English", "العربية"])
    level = st.select_slider("Difficulty", options=["Easy", "Medium", "Advanced"])
    q_type = st.selectbox("Question Style", ["MCQs", "True/False", "Short Answer"])
    st.markdown("---")
    # زرار الخطة الدراسية الذكية
    plan_btn = st.button("📅 Generate AI Study Plan")

st.title("🎓 Learning Hub: Professional AI Tutor")
st.markdown("Upload your study materials and let the AI organize your learning journey.")

# منطقة رفع الملف
uploaded_file = st.file_uploader("Drop your PDF file here", type="pdf")

if uploaded_file:
    if "raw_text" not in st.session_state:
        with st.spinner("⏳ Reading and indexing document..."):
            st.session_state.raw_text = get_pdf_text(uploaded_file)
            st.success("File ready for processing!")

    # 1. عرض الخطة الدراسية لو ضغط على الزرار
    if plan_btn:
        with st.spinner("🧠 Analyzing content to build your roadmap..."):
            plan = generate_smart_study_plan(st.session_state.raw_text, language)
            st.markdown("### 🗓️ Your Customized Study Roadmap")
            st.markdown(f'<div class="result-box">{plan}</div>', unsafe_allow_html=True)
            st.balloons()

    # 2. أزرار الخدمات السريعة
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📝 Summarize Content"):
            with st.spinner("Creating summary..."):
                res = azure_ai_call(f"Summarize the main points of this text in {language}.", st.session_state.raw_text)
                st.markdown(f'<div class="result-box"><h4>Summary:</h4>{res}</div>', unsafe_allow_html=True)

    with col2:
        if st.button("❓ Create Practice Quiz"):
            with st.spinner("Generating questions..."):
                res = azure_ai_call(f"Create 5 {q_type} questions at {level} level in {language}.", st.session_state.raw_text)
                st.markdown(f'<div class="result-box"><h4>Practice Quiz:</h4>{res}</div>', unsafe_allow_html=True)

    # 3. قسم الشات (Chat Interface)
    st.divider()
    st.subheader("💬 Deep Chat")
    user_q = st.chat_input("Ask a specific question about the PDF...")
    if user_q:
        with st.chat_message("user"): st.write(user_q)
        with st.chat_message("assistant"):
            ans = azure_ai_call(f"Answer this in {language}: {user_q}", st.session_state.raw_text)
            st.write(ans)

else:
    st.info("Please upload a PDF file to unlock AI features.")