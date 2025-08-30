import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


athletes = pd.read_csv('data/athlete_events.csv')
regions = pd.read_csv("data/noc_regions.csv")

def data_preprocessor():
    global athletes, regions
    df = pd.merge(athletes, regions, on = "NOC")
    df.drop_duplicates(inplace = True)
    df["Medal"].fillna("No Medal", inplace = True)
    summer = df[df["Season"]== "Summer"]
    winter = df[df["Season"]== "Winter"]
    return summer, winter


def duplicate_rows_remover(df1,df2):
    df1 = df1.drop_duplicates(subset = ["Team", "NOC", "Games", "Year", "Season","City","Sport", "Event" ])
    df2 = df2.drop_duplicates(subset = ["Team", "NOC", "Games", "Year", "Season","City","Sport", "Event" ])
    return df1, df2


def medal_tally_calculator(df):
    medal_counts = df.groupby(["NOC", "Medal"]).size().reset_index(name = "count")
    medal_pivot = medal_counts.pivot(index  = "NOC", columns = "Medal", values = "count").fillna(0)
    medal_pivot = medal_pivot.astype(int)

    if "No Medal" in medal_pivot.columns:
        medal_pivot.drop(columns = "No Medal", inplace = True)
    medal_pivot["Total_medal"]= medal_pivot[["Gold", "Bronze", "Silver"]].sum(axis = 1)
    return medal_pivot

def country_wise_search(noc, pivot_table):
  if noc in pivot_table.index:
    details = {
        "Gold": int(pivot_table.loc[noc, "Gold"]),
        "Silver": int(pivot_table.loc[noc, "Silver"]),
        "Bronze": int(pivot_table.loc[noc, "Bronze"]),
        "Total_medals": int(pivot_table.loc[noc, "Total_medal"])
    }
    return details
  else:
    print("No Noc Exists")

def plot_medals(year, country, df):
    medals_count = df.groupby(["Year","region", "Medal"]).size().unstack(fill_value  = 0)
    medals_count = medals_count.reset_index()

    medals_count["Total_Medals"] = medals_count["Gold"]  + medals_count["Silver"]  + medals_count["Bronze"] 




    filtered_df = medals_count[(medals_count["Year"] == year) & (medals_count["region"] == country)]

    if filtered_df.empty:
        print(f"No data found for {country} in {year}")
        return

    gold = int(filtered_df["Gold"].iloc[0])
    silver = int(filtered_df["Silver"].iloc[0])
    bronze = int(filtered_df["Bronze"].iloc[0])
    total_medal = int(filtered_df["Total_Medals"].iloc[0])

    fig, ax = plt.subplots()
    medals = ["Gold", "Silver", "Bronze", "Total_Medals"]
    counts = [gold, silver, bronze, total_medal]
    ax.bar(medals, counts, color=["gold", "silver", "brown", "green"])
    ax.set_title(f"Medals for {country} in {year}")


    st.pyplot(fig)



def plot_year_progress(country, df):
  
    medals_count = df.groupby(["Year","region", "Medal"]).size().unstack(fill_value  = 0)
    medals_count = medals_count.reset_index()

    medals_count["Total_Medals"] = medals_count["Gold"]  + medals_count["Silver"]  + medals_count["Bronze"] 

    filtered_df = medals_count[medals_count['region']==country]
    fig,ax = plt.subplots()
    ax.plot(filtered_df["Year"], filtered_df["Gold"], color = "gold", label = "GOLD")
    ax.plot(filtered_df["Year"], filtered_df["Silver"], color = "silver", label = "SILVER")
    ax.plot(filtered_df["Year"], filtered_df["Bronze"], color = "brown", label = "BROWN") 
    ax.plot(filtered_df["Year"], filtered_df["Total_Medals"], color = "green", label = "TOTAL_MEDAL")
    ax.legend()
    st.pyplot(fig)


