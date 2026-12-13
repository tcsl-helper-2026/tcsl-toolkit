import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="華語教材詞彙等級比對資料庫", page_icon="📚", layout="wide")
st.title("📚 華語教材詞彙等級比對資料庫（TBCL / 國教院標準）")
st.caption("專為華語教師備課設計：即時分析文本字頻、詞彙難度分布，並串接國家教育研究院華語文語料庫。")

TBCL_DICT = {
    "我": 1, "你": 1, "他": 1, "出門": 1, "自己": 1, "帶": 1, "覺得": 1, "很多": 1, "買": 1, "賣": 1,
    "越來越": 2, "購物袋": 2, "雖然": 2, "剛開始": 2, "可能": 2, "有點": 2, "麻煩": 2, "只要": 2,
    "習慣": 2, "地球": 2, "垃圾": 2, "環境": 2, "方便": 2, "影響": 2,
    "隨著": 3, "環保": 3, "養成": 3, "減少": 3, "塑膠": 3, "溝通": 3, "立場": 3, "社會": 3,
    "意識": 4, "體會": 4, "畢竟": 4, "難免": 4, "現象": 4, "趨勢": 4,
    "抬頭": 5, "永續": 5, "倡議": 5
}

default_text = "隨著環保意識抬頭，越來越多人出門會自己帶環保杯和購物袋。雖然剛開始可能會覺得有點麻煩，但只要養成習慣，就能為地球減少很多塑膠垃圾。"
text = st.text_area("請貼上欲分析的華語課文或閱讀材料：", value=default_text, height=160)

if st.button("🔍 立即進行詞彙與等級比對", type="primary"):
    chars = re.findall(r'[\u4e00-\u9fff]', text)
    results = []
    for word, lvl in TBCL_DICT.items():
        cnt = text.count(word)
        if cnt > 0:
            results.append({"詞彙": word, "TBCL 基準等級": f"第 {lvl} 級", "等級數值": lvl, "文本出現次數": cnt})

    col1, col2, col3 = st.columns(3)
    col1.metric("總漢字數", f"{len(chars)} 字")
    col2.metric("不重複漢字數", f"{len(set(chars))} 字")
    col3.metric("命中基準詞彙數", f"{len(results)} 個")

    if results:
        df = pd.DataFrame(results).sort_values(by=["等級數值", "文本出現次數"], ascending=[True, False])
        st.subheader("📊 詞彙分級明細表")
        st.dataframe(df[["詞彙", "TBCL 基準等級", "文本出現次數"]], use_container_width=True, hide_index=True)

        st.subheader("📈 各等級詞彙分布統計")
        chart_data = df["TBCL 基準等級"].value_counts().sort_index()
        st.bar_chart(chart_data)
    else:
        st.info("未偵測到內建範例詞庫中的詞彙，請嘗試輸入較長的生活或社會議題短文。")

st.divider()
st.markdown("### 🔗 官方權威語料庫外部查詢")
st.markdown("- [國家教育研究院－華語文語料庫與能力基準整合應用系統 (COCT)](https://coct.naer.edu.tw/)")
st.markdown("- [臺灣華語文能力基準 (TBCL) 官方查詢平台](https://tbcl.mtc.ntnu.edu.tw/)")
