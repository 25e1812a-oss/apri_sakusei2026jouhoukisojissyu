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
        st.write('【おすすめ】ルビーの靴～シーズンを楽しめるせいろとかき氷のお店～')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='ドライフラワーの装飾が素敵なカフェ', use_column_width=True)
        # 善光寺周辺（[36.64, 138.19]付近）のカフェ候補マップ
        df = pd.DataFrame([[36.6483, 138.1868], columns=['lat', 'lon'])
        st.map(df)

    if mood == 'アクティブに散策':
        st.write('【おすすめ】善光寺・仲見世通り食べ歩き')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='親機やソフトクリームを楽しみながら散策', use_column_width=True)
        df = pd.DataFrame([[36.6615, 138.1877]], columns=['lat', 'lon'])
        st.map(df)

    if mood == '美味しいグルメ':
        st.write('【おすすめ】食堂　スワロウ')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='地元の美味しいものを満喫', use_column_width=True)
        df = pd.DataFrame([[36.6524, 138.1916]], columns=['lat', 'lon'])
        st.map(df)

    if mood == '絶景・写真映え':
        st.write('【おすすめ】地附山公園')
        img = Image.open('original_a3fd47d0-c342-45f4-8f7a-58e70d5f6b14_20250903_152323.jpg')
        st.image(img, caption='長野市街地を一望できる場所', use_column_width=True)
        df = pd.DataFrame([[36.6828, 138.1812]], columns=['lat', 'lon'])
        st.map(df)