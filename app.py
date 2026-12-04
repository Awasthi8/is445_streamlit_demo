import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.title("What Makes Good Coffee?")
st.write("Atharva Awasthi - Solo")
st.write("How does Coffee around the world compare? The project comapres scores of taste, aroma, and overall quality.")

url = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/2e9bd5a67e09b14d01f616b00f7f7e0931515d24/data/2020/2020-07-07/coffee_ratings.csv"
df = pd.read_csv(url)

coffee = df[["country_of_origin", "processing_method", "aroma", "flavor", "total_cup_points"]].dropna()
coffee = coffee[(coffee["aroma"] > 0) & (coffee["flavor"] > 0) & (coffee["total_cup_points"] > 0)]

countries = coffee["country_of_origin"].value_counts().head(10).index.tolist()
methods = coffee["processing_method"].value_counts().head(4).index.tolist()
coffee = coffee[coffee["country_of_origin"].isin(countries) & coffee["processing_method"].isin(methods)]

averages = coffee.groupby(["country_of_origin", "processing_method"], as_index=False).agg(
    rating=("total_cup_points", "mean"),
    count=("total_cup_points", "size")
)

st.header("Explore Coffee Ratings")
st.write("Select square to see coffees in that group. Dot shows a coffee's aroma and flavor scores. Double-click a square to reset.")

selected = alt.selection_point(
    fields=["country_of_origin", "processing_method"],
    on="click", clear="dblclick", toggle=False
)

heatmap = alt.Chart(averages).mark_rect().encode(
    x=alt.X("processing_method:N", title="Method", sort=methods),
    y=alt.Y("country_of_origin:N", title="Country", sort=countries),
    color=alt.Color("rating:Q", title="Avg. rating", scale=alt.Scale(scheme="blues")),
    opacity=alt.condition(selected, alt.value(1), alt.value(0.35)),
    tooltip=[
        alt.Tooltip("country_of_origin:N", title="Country"),
        alt.Tooltip("processing_method:N", title="Method"),
        alt.Tooltip("rating:Q", title="Avg. rating", format=".1f"),
        alt.Tooltip("count:Q", title="Reviews")
    ]
).add_params(selected).properties(width=350, height=400, title="Ratings by Country and Method")

scatter = alt.Chart(coffee).mark_circle(size=60).encode(
    x=alt.X("aroma:Q", title="Aroma", scale=alt.Scale(zero=False)),
    y=alt.Y("flavor:Q", title="Flavor", scale=alt.Scale(zero=False)),
    color=alt.Color("total_cup_points:Q", title="Overall rating", scale=alt.Scale(scheme="greens")),
    tooltip=[
        alt.Tooltip("country_of_origin:N", title="Country"),
        alt.Tooltip("processing_method:N", title="Method"),
        "aroma:Q", "flavor:Q", "total_cup_points:Q"
    ]
).transform_filter(selected).properties(width=350, height=400, title="Aroma vs. Flavor")

st.altair_chart(alt.hconcat(heatmap, scatter))
st.write("The heatmap shows avg scores for different countries and methods. A higher rating = better coffee. Scores show samples from the dataset, not every coffee from every country.")

st.header("How Much Coffee Grown?")
st.write("Coffee ratings tell us about quality, but not how much is produced. This map shows coffee bean production in 2018. A country can produce a lot of coffee without having the highest quality (which is often the case).")
st.components.v1.iframe("https://ourworldindata.org/grapher/coffee-bean-production?tab=map&time=2018", height=430)
st.write("Source: [Our World in Data, using FAO data — Coffee production](https://ourworldindata.org/grapher/coffee-bean-production)")

st.header("How Much Coffee Is Grown per Hectare?")
st.write("Yield = # coffee grows in a given area of land. This map adds another view of coffee production. Growing more coffee does not = better coffee.")
st.components.v1.iframe("https://ourworldindata.org/grapher/coffee-yields?tab=map&time=2018", height=430)
st.write("Source: [Our World in Data, using FAO data — Coffee yields](https://ourworldindata.org/grapher/coffee-yields)")

st.header("What Does This Tell Us?")
st.write("The 3 charts give deeper dive and more info into coffee: quality, production, and yield/effeciency. They give a better idea/picture of where coffee comes from.")

st.header("Overall Summary")
st.write("""
To summarize everything that I have said since the beginning, the whole work is dedicated to the analysis of the quality of coffee worldwide. The first two graphs show the rating of coffee depending on the country and processing type. Also it shows the relationship between aroma, flavor and total score of the product. Selecting different samples we can see how ratings change.

The mnext diagram deals with the amount of produced coffee. It makes the whole picture more complete, as the high level of the production doesn't necessarily indicate the quality of the product. Some countries produce a lot of coffee and some less. Also production doesn't equal quality.

Finally, the diagram of the yield represents the amount of produced coffee in hectares. We can judge about the efficiency of different countries in terms of coffee production. In general, the analysis proves that these three notions are quite different and should be considered separately.
""")

st.header("Data Sources")
st.write("[Coffee Ratings CSV](https://github.com/rfordatascience/tidytuesday/blob/2e9bd5a67e09b14d01f616b00f7f7e0931515d24/data/2020/2020-07-07/readme.md)")
st.write("Coffee ratings: Coffee Quality Institute, curated by James LeDoux and shared through TidyTuesday. Production & yield charts: FAO data through Our World in Data.")
