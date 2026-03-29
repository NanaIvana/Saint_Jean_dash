import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("bank.csv")
st.set_page_config(page_title='Real Time Science Dashboard', page_icon='🈸',layout='wide')

st.title("Real Time/Live Data Analysis")
#filtre sur le type
job_filter = st.selectbox("Select a job", pd.unique(df["job"]))
#un endroit pour afficher les données filtrées
df = df[df["job"] == job_filter]
#indicateurs
avg_age = np.mean(df["age"])
count_married= int(df[(df["marital"]== 'married')]['marital'].count())
balance  = np.mean(df["balance"])

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric(label='Age⏳', value=round(avg_age),delta=round(avg_age))
kpi2.metric(label='Married Count💍', value=int(count_married), delta=round(count_married))
kpi3.metric(label='Balance💰', value=f"$ {round(balance):,.2f}", delta=round(balance/count_married)*100)


#Graphs
col1,col2 = st.columns(2)
with col1:
    st.markdown("### First Chart")
    fig1 = plt.figure()
    sns.barplot(data=df, y='age',x='marital', palette='mako')
    st.pyplot(fig1)
with col2:
    st.markdown("### Second Chart")
    fig2 = plt.figure()
    sns.histplot(data=df, y='age')
    st.pyplot(fig2)

st.markdown('### DETAILED DATA VIEW')
st.dataframe(df)