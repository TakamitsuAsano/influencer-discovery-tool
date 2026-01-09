import streamlit as st

def generate_deep_research_prompt(genre, platform_hint):
    """
    ユーザーの入力に基づき、キャズム理論の初期16%層をターゲットとした
    深掘りリサーチ用のプロンプトを生成する関数
    """
    
    prompt = f"""
# 命令書: 潜在的インフルエンサーの発掘（ディープリサーチ）

## ターゲットジャンル
{genre}

## 目的
上記のジャンルにおいて、将来的にトレンドを作る可能性のある「種（Seed）」となるインフルエンサーを可能な限り多くリストアップしてください。

## 検索・選定の重要ロジック（キャズム理論の16%ルール）
単にフォロワー数が多いインフルエンサー（マジョリティ層）は**除外**してください。
以下の「イノベーター理論」における初期16%の層に該当する人物を探してください。

1. **イノベーター（Innovators: ~5%）**: 
   - 新しいものを好む「ギーク」「オタク」気質の層。
   - 一般層には知られていないが、その技術や製品に深く精通している。
2. **アーリーアダプター（Early Adopters: ~11%）**: 
   - 流行に敏感で、イノベーターが見つけたものを早期に取り入れる層。
   - 特定の界隈（コミュニティ）内で強い信頼と影響力を持つが、マス層への認知はまだ低い。

## 選定基準（KPIではなく定性評価）
- **除外対象:** すでにテレビや一般メディアで広く認知されている「完成された」有名人。
- **対象:** - 特定の界隈で熱狂的に支持されている。
    - エンゲージメント率が非常に高い（コメント欄の熱量が高い）。
    - 専門性が極めて高い（例: 単なる家電好きではなく、モーターの仕様にこだわる等）。

## 出力要件
- 可能な限り数多く（As many as possible）リストアップしてください。
- 各インフルエンサーについて以下の情報を付記してください。
    - 名前/アカウント名
    - 主な活動プラットフォーム{f"（特に {platform_hint} を重視）" if platform_hint else ""}
    - なぜ「16%層（イノベーター/アーリーアダプター）」に該当すると判断したかの理由
    - 現在の推定フェーズ（イノベーター or アーリーアダプター）

"""
    return prompt

# --- Streamlit UI設定 ---

st.set_page_config(page_title="16% Finder - Influencer Discovery", layout="wide")

st.title("🕵️‍♀️ 16% Finder: インフルエンサー発掘プロンプト生成")

st.markdown("""
このアプリは、Takamitsu Asano氏のコンセプトに基づき、**キャズム理論における初期16%（イノベーター・アーリーアダプター）**に位置する
「これから流行を作る種となるインフルエンサー」を発見するためのリサーチ用プロンプトを生成します。
""")

# サイドバー: ロジックの解説
with st.sidebar:
    st.header("💡 選定ロジックについて")
    st.info("""
    **KPI（フォロワー数）だけで判断しません。**
    
    マジョリティ（一般層）に普及する前の、
    以下の**16%の層**をターゲットにします。
    
    * **Innovators (約5%)**: 
        オタク・ギーク・新しもの好き
    * **Early Adopters (約11%)**: 
        流行の兆しを掴むインフルエンサー
        
    **狙い:** 売れ筋になる前の「種」を見つけること。
    """)

# メインエリア
st.subheader("1. 検索条件の入力")

col1, col2 = st.columns([2, 1])

with col1:
    # ジャンルはプルダウンではなく自由入力 
    target_genre = st.text_input(
        "ターゲットジャンルを入力してください", 
        placeholder="例：高機能ドライヤー、クラフトコーラ、ヴィンテージキャンプギア",
        help="具体的な製品カテゴリや趣味の分野を入力してください。"
    )

with col2:
    platform = st.selectbox(
        "プラットフォーム（任意）",
        ["指定なし", "Instagram", "TikTok", "YouTube", "X (Twitter)"],
        index=0
    )

generate_btn = st.button("プロンプトを生成する", type="primary")

st.divider()

# プロンプト生成結果の表示
if generate_btn and target_genre:
    st.subheader("2. 生成されたリサーチ用プロンプト")
    st.caption("以下のプロンプトをコピーして、ChatGPT (o1/4o) や Perplexity、Gemini Advanced 等のAIに入力してください。")
    
    # プロンプトの構築
    platform_hint = platform if platform != "指定なし" else ""
    prompt_text = generate_deep_research_prompt(target_genre, platform_hint)
    
    # テキストエリアとして表示（コピーしやすくするため）
    st.code(prompt_text, language="markdown")
    
    st.success("プロンプトが生成されました。このテキストをAIリサーチツールに貼り付けて、候補者をリストアップさせてください。")

elif generate_btn and not target_genre:
    st.warning("ジャンルを入力してください。")