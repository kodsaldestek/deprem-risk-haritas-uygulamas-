import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# -------------------------
# Sayfa ayarları
# -------------------------
st.set_page_config(page_title="Türkiye Deprem Risk Haritası", page_icon="🌍", layout="wide")

# -------------------------
# CSS & HTML
# -------------------------
st.markdown("""
<style>
body { background-color: #1E1E2F; color: #FFFFFF; font-family: 'Arial', sans-serif; }
h1 { font-family: 'Arial Black', sans-serif; font-size: 50px; text-align: center;
    background: linear-gradient(to right, #FF4B4B, #FFD700, #FF4B4B);
    -webkit-background-clip: text; color: transparent; animation: gradient 5s infinite;
    text-shadow: 2px 2px 5px rgba(0,0,0,0.5); }
@keyframes gradient { 0% {background-position: 0%;} 50% {background-position: 100%;} 100% {background-position: 0%;} }
.card { background: linear-gradient(135deg, #FF4B4B, #FF8C00); padding: 25px; border-radius: 20px;
    box-shadow: 0px 0px 20px rgba(0,0,0,0.6); text-align: center; margin-bottom: 20px; animation: fadeIn 1s ease-in; }
@keyframes fadeIn { from {opacity: 0; transform: translateY(-20px);} to {opacity: 1; transform: translateY(0);} }
.stButton>button { background-color: #FF4B4B; color: white; font-size: 18px; border-radius: 10px; padding: 10px 20px; margin-top: 10px; }
.progress-bar { background-color: #FFD700; height: 20px; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# -------------------------
# Başlık
# -------------------------
st.markdown("<h1>🌍 Türkiye Deprem Risk Haritası</h1>", unsafe_allow_html=True)
st.write("### Şehrini seç, risk seviyesini öğren ve haritada gör!")

# -------------------------
# Veri yükle
# -------------------------
data = pd.read_csv("deprem_risk.csv")

# -------------------------
# İl koordinatları (gerçek) [enlem, boylam]
# -------------------------
coords = {
    "Adana":[37.0,35.3213],"Adıyaman":[37.7648,38.2763],"Afyonkarahisar":[38.7507,30.5566],
    "Ağrı":[39.7191,43.0503],"Aksaray":[38.3687,34.0361],"Amasya":[40.6539,35.8336],
    "Ankara":[39.9334,32.8597],"Antalya":[36.8969,30.7133],"Ardahan":[41.1108,42.7022],
    "Artvin":[41.1828,41.8196],"Aydın":[37.8440,27.8453],"Balıkesir":[39.6484,27.8826],
    "Bartın":[41.5811,32.4616],"Batman":[37.8870,41.1320],"Bayburt":[40.2550,40.2246],
    "Bilecik":[40.1500,29.9833],"Bingöl":[38.8840,40.4939],"Bitlis":[38.3933,42.1236],
    "Bolu":[40.5760,31.5788],"Burdur":[37.4611,30.0661],"Bursa":[40.1950,29.0600],
    "Çanakkale":[40.1553,26.4142],"Çankırı":[40.6013,33.6134],"Çorum":[40.5506,34.9556],
    "Denizli":[37.7765,29.0864],"Diyarbakır":[37.9144,40.2306],"Düzce":[40.8438,31.1565],
    "Edirne":[41.6771,26.5557],"Elazığ":[38.6744,39.2222],"Erzincan":[39.7511,39.4911],
    "Erzurum":[39.9044,41.2670],"Eskişehir":[39.7767,30.5206],"Gaziantep":[37.0662,37.3833],
    "Giresun":[40.9128,38.3895],"Gümüşhane":[40.4600,39.4811],"Hakkari":[37.5744,43.7409],
    "Hatay":[36.2028,36.1600],"Iğdır":[39.8886,44.0048],"Isparta":[37.7648,30.5566],
    "İstanbul":[41.0082,28.9784],"İzmir":[38.4192,27.1287],"Kahramanmaraş":[37.5790,36.9371],
    "Karabük":[41.2050,32.6200],"Karaman":[37.1811,33.2150],"Kars":[40.6011,43.0975],
    "Kastamonu":[41.3887,33.7827],"Kayseri":[38.7225,35.4875],"Kırıkkale":[39.8469,33.5153],
    "Kırklareli":[41.7333,27.2167],"Kırşehir":[39.1428,34.1700],"Kilis":[36.7167,37.1167],
    "Kocaeli":[40.7667,29.9167],"Konya":[37.8714,32.4846],"Kütahya":[39.4206,29.9833],
    "Malatya":[38.3552,38.3095],"Manisa":[38.6191,27.4289],"Mardin":[37.3212,40.7240],
    "Mersin":[36.7998,34.6322],"Muğla":[37.2153,28.3636],"Muş":[38.7467,41.4944],
    "Nevşehir":[38.6244,34.7142],"Niğde":[37.9667,34.6833],"Ordu":[40.9839,37.8764],
    "Osmaniye":[37.0745,36.2396],"Rize":[41.0201,40.5234],"Sakarya":[40.7566,30.3986],
    "Samsun":[41.2867,36.33],"Siirt":[37.9333,41.9500],"Sinop":[42.0231,35.1510],
    "Sivas":[39.7483,37.0156],"Şanlıurfa":[37.1674,38.7958],"Şırnak":[37.5136,42.4541],
    "Tekirdağ":[40.9833,27.5167],"Tokat":[40.3114,36.5544],"Trabzon":[41.0015,39.7178],
    "Tunceli":[39.1086,39.5486],"Uşak":[38.6822,29.4082],"Van":[38.5017,43.4167],
    "Yalova":[40.6500,29.2667],"Yozgat":[39.8189,34.8147],"Zonguldak":[41.4564,31.7987]
}

# -------------------------
# İl seçimi
# -------------------------
secili_il = st.selectbox("Şehrini Seç:", sorted(data["il"].unique()))
il_veri = data[data["il"] == secili_il].iloc[0]
risk = il_veri["risk_seviyesi"]
bolge = il_veri["bolge"]

# Risk rengine göre etiket
renk_emoji = {1:"🟢 Düşük",2:"🟡 Orta",3:"🟠 Yüksek",4:"🔴 Çok Yüksek",5:"⚫ Kritik"}[risk]

# -------------------------
# Risk Kartı
# -------------------------
st.markdown(f"""
<div class='card'>
    <h2>{secili_il} ({bolge} Bölgesi)</h2>
    <p style='font-size:24px; color:white'>Deprem Riski: {renk_emoji} ({risk}/5)</p>
</div>
""", unsafe_allow_html=True)

# -------------------------
# Türkiye Haritası
# -------------------------
turkiye_merkez = [39, 35]
harita = folium.Map(location=turkiye_merkez, zoom_start=5)

for _, row in data.iterrows():
    il_risk = row["risk_seviyesi"]
    renk = {1:"green",2:"yellow",3:"orange",4:"red",5:"black"}[il_risk]
    lat, lon = coords[row["il"]]
    folium.CircleMarker(
        location=[lat, lon],
        radius=14,
        color=renk,
        fill=True,
        fill_color=renk,
        fill_opacity=0.8,
        popup=f"{row['il']} - Risk: {il_risk}/5"
    ).add_to(harita)

st.markdown("<div style='border:5px solid #FF4B4B; border-radius:20px; padding:5px'>", unsafe_allow_html=True)
st_folium(harita, width=900, height=600)
st.markdown("</div>", unsafe_allow_html=True)
