import streamlit as st
st.title('お出かけスポット診断')
st.write('今の気分と元気度から、長野・善光寺周辺のおすすめスポットを提案します！')

name = st.text_input('ニックネームを入力してください')
energy = st.slider('今の元気度（体力）は？', 0, 100, 50)
mood = st.selectbox('今日の気分は？', list(['のんびりカフェ', 'アクティブに散策', '美味しいグルメ', '絶景・写真映え']))

left_column, right_column = st.columns(2)
button = left_column.button('診断結果を見る！')

if button:
    right_column.write(name + 'さんの診断結果が出ました！')
    right_column.write('元気度：', energy)

    if mood == 'のんびりカフェ':
        st.write('【おすすめ】古民家カフェでゆったりコーヒータイム')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='落ち着いた空間でリラックス', use_column_width=True)
        # 善光寺周辺（[36.64, 138.19]付近）のカフェ候補マップ
        df = pd.DataFrame(np.random.rand(5, 2) / [100, 100] + [36.65, 138.18], columns=['lat', 'lon'])
        st.map(df)

    if mood == 'アクティブに散策':
        st.write('【おすすめ】城山公園〜善光寺のぶらりウォーキング')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='気持ちいい風を感じながら散策', use_column_width=True)
        df = pd.DataFrame(np.random.rand(10, 2) / [80, 80] + [36.66, 138.19], columns=['lat', 'lon'])
        st.map(df)

    if mood == '美味しいグルメ':
        st.write('【おすすめ】門前町の食べ歩き＆信州そば巡り')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='地元の美味しいものを満喫', use_column_width=True)
        df = pd.DataFrame(np.random.rand(8, 2) / [100, 100] + [36.65, 138.18], columns=['lat', 'lon'])
        st.map(df)

    if mood == '絶景・写真映え':
        st.write('【おすすめ】高台から長野盆地を一望するビュースポット')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='思い出に残るベストショットを', use_column_width=True)
        df = pd.DataFrame(np.random.rand(5, 2) / [50, 50] + [36.64, 138.19], columns=['lat', 'lon'])
        st.map(df)