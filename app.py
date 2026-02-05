import streamlit as st
from openai import OpenAI

# 這是你的專業背景設定 
BIO = "Joseph Ting，擁有CFP®國際認證高級理財規劃顧問執照，英國劍橋FTT®引導式培訓師 Level 3 大師級國際認證，20年保險銷售及相關稅務規劃經驗。"

st.set_page_config(page_title="臉書爆文生產線", layout="wide")
st.title("🚀 Joseph 的超級爆文實驗室")

# 側邊欄輸入 API Key
api_key = st.sidebar.text_input("輸入 OpenAI API Key", type="password")

# 輸入框
user_input = st.text_area("請輸入素材或想法：", height=150)

if st.button("🔥 開始執行自動化改寫"):
    if not api_key:
        st.error("請輸入 API Key！")
    else:
        client = OpenAI(api_key=api_key)
        
        # 第一階段：基礎爆文 [cite: 4, 8-12]
        # 使用你提供的段落結構：火爆開場、觀念翻轉、覺醒洞察、行動呼籲 [cite: 9-12]
        base_prompt = f"根據來源寫成臉書爆文：{user_input}\n段落需含：火爆開場、觀念翻轉、覺醒洞察、行動呼籲。語調：{BIO}"
        base_art = client.chat.completions.create(model="gpt-4o", messages=[{"role": "user", "content": base_prompt}]).choices[0].message.content
        
        # 第二階段：三風格改寫與去 AI 感 [cite: 14, 26, 112]
        # 自動執行你要求的格式：【主標】與 —— 副標 [cite: 21-22, 31-32]
        st.divider()
        c1, c2, c3 = st.columns(3)
        styles = {"正面": "積極引導", "反面": "批判思考 [cite: 14]", "上帝視角": "中立客觀"}
        
        for i, (name, task) in enumerate(styles.items()):
            # 這裡會自動過濾禁用詞（如：不是而是、溫柔提醒等） [cite: 17, 28]
            p = f"改寫為{name}風格：{base_art}\n格式：【主標】、—— 副標、內文置入 ▋。字數800。禁止使用：不是而是、溫柔提醒。"
            out = client.chat.completions.create(model="gpt-4o", messages=[{"role": "user", "content": p}]).choices[0].message.content
            
            # 第三階段：去 AI 感優化 [cite: 112-113]
            refine = client.chat.completions.create(model="gpt-4o", messages=[{"role": "user", "content": f"修成自然人味，去掉 首先、此外：\n{out}"}]).choices[0].message.content
            
            with [c1, c2, c3][i]:
                st.subheader(name)
                st.write(refine)
