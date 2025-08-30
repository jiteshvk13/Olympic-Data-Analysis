import streamlit as st
import pandas as pd
from helpers import *


summer, winter = data_preprocessor()

summer, winter = duplicate_rows_remover(summer, winter)

summer.dropna(subset=['region'], inplace = True)
winter.dropna(subset=['region'], inplace = True)


st.sidebar.title("Menu")
Season = st.sidebar.radio("Choose Season", ("Summer", "Winter"))
Options = st.sidebar.radio(" Options", ("Medal-tally", "Country-wise","Year-wise", "Year_wise-progress" ))

#Medal Tally

if Season == "Summer" and Options == "Medal-tally":
    st.subheader("Summer Olympics Medal tally")
    medal_pivot_summer = medal_tally_calculator(summer)
    medal_pivot_summer = medal_pivot_summer.sort_values(by =["Gold", "Silver","Bronze"], ascending = False)
    st.dataframe(medal_pivot_summer)

elif Season == "Winter" and Options == "Medal-tally":
    st.subheader("Winter Olympics Medal tally")
    medal_pivot_winter = medal_tally_calculator(winter)
    medal_pivot_winter = medal_pivot_winter.sort_values(by =["Gold", "Silver","Bronze"], ascending = False)
    st.dataframe(medal_pivot_winter)


#Country Wise
elif Season == "Summer" and Options == "Country-wise":
    st.subheader("Summer Olympics Country Wise Medal  tally")
    medal_pivot_summer = medal_tally_calculator(summer)
    noc = st.selectbox("Select Noc:", medal_pivot_summer.index)
    details = country_wise_search(noc, medal_pivot_summer)
    table = pd.DataFrame.from_dict(details, orient = "index", columns = ['value'])
    st.dataframe(table)

elif Season == "Winter" and Options == "Country-wise":
    st.subheader("Winter Olympics Country Wise Medal  tally")
    medal_pivot_winter = medal_tally_calculator(winter)
    noc = st.selectbox("Select Noc:", medal_pivot_winter.index)
    details = country_wise_search(noc, medal_pivot_winter)
    table = pd.DataFrame.from_dict(details, orient = "index", columns = ['value'])
    st.dataframe(table)


#year Wise
elif Season == "Summer" and Options == "Year-wise":
    st.subheader("Summer Year Wise Search")
    years = sorted(summer["Year"].unique())
    selected_year = st.selectbox("Select Year", years)
    countries = sorted(summer[summer["Year"] == selected_year]['region'].unique())
    selected_country  = st.selectbox("Select Country", countries)

    plot_medals(selected_year, selected_country, summer)

elif Season == "Winter" and Options == "Year-wise":
    st.subheader("Winter Year Wise Search")
    years = sorted(winter["Year"].unique())
    selected_year = st.selectbox("Select Year", years)
    countries = sorted(winter[winter["Year"] == selected_year]['region'].unique())
    selected_country  = st.selectbox("Select Country", countries)

    plot_medals(selected_year, selected_country, winter)


#Year Wise Progress
elif Season == "Summer" and Options == "Year_wise-progress":
    st.subheader("Summer Year Wise Progress")
    countries = sorted(summer['region'].unique())
    selected_country = st.selectbox("Choose Country :",countries)

    plot_year_progress(selected_country, summer)


else:
    st.subheader("Winter Year Wise Progress")
    countries = sorted(winter['region'].unique())
    selected_country = st.selectbox("Choose Country :",countries)

    plot_year_progress(selected_country, winter)

