import streamlit as st
import joblib
import numpy as np

st.set_page_config(
    page_title='Product Browsing Duration Prediction',
    layout='wide'
    )

#style
st.markdown(
    """
    <style>
    [data-testid="stMetric"]{
        background-color:#132333;
        border:1px solid rgba(56,189,248,0.25);
        border-radius:10px;
        padding:1.25rem;
        text-align:center;
    }
    [data-testid="stMetricValue"]{
        color:#22d3ee;
        font-weight:700;
    }
    </style>
    """,
    unsafe_allow_html=True
)

#importing
model=joblib.load('model.pkl')
le1=joblib.load('le1.pkl')
le2=joblib.load('le2.pkl')

#title
st.title('Product Browsing Duration Prediction')
st.write("""
Predict the browsing duration of the
product\n
Enter the information below to get a duration prediction.
""")

#user input
c1,c2,c3=st.columns(3)
with c1:
    product=st.number_input("Product Related pages",min_value=0,step=1)
    adm=st.number_input("Administrative pages",min_value=0,step=1)
    adm_dur=st.number_input("Administrative Duration",min_value=0.0)
    info=st.number_input("Informational pages",min_value=0,step=1)
    info_dur=st.number_input("Informational Duration",min_value=0.0)
with c2:
    bounce=st.number_input("Bounce Rates", min_value=0.0,max_value=1.0,format="%.4f")
    pages=st.number_input("Page Values",min_value=0.0)
    exitt=st.number_input("Exit Rates", min_value=0.0,max_value=1.0,format="%.4f")
    special=st.slider("Special Day",min_value=0.0,max_value=1.0,value=0.0)
    weekend=st.checkbox("Weekend",value=False)
with c3:
    month_options=["Feb","Mar","May","June","Jul","Aug","Sep","Oct","Nov","Dec"]
    month=st.selectbox("Month",month_options)
    visitor_options=["Returning_Visitor","New_Visitor","Other"]
    visitor=st.selectbox("Visitor_Type",visitor_options)
    os_val=st.number_input("Operating_System",min_value=0,step=1)
    browser=st.number_input("Browser",min_value=0,step=1)
    region=st.number_input("Region",min_value=0,step=1)
    traffic=st.number_input("Traffic_type",min_value=0,step=1)

#button and prediction
if st.button("Predict"):
    if month and visitor:  # Check if inputs are not empty
        try:
            month = le1.transform([month])[0]
            visitor = le2.transform([visitor])[0]
            
            prediction = model.predict([[adm,adm_dur,info,info_dur,product,bounce,exitt,pages,special,month,os_val,browser,region,traffic,visitor,int(weekend)]])[0]
            pred_sec=np.expm1(prediction)
            pred_min=pred_sec/60.0
            m1,m2=st.columns(2)
            m1.metric("Predicted Duration in seconds",f"{pred_sec:.2f} s")
            m2.metric("Predicted Duration in minutes",f"{pred_min:.2f} m")
        except Exception as e:
            st.error(f"Error in prediction: {e}")