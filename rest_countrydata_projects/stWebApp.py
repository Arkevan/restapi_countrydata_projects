
import requests
import streamlit as st
from pathlib import Path

st.title("REST Country Search")


base_url = "https://restcountries.com/v3.1/name/"
def get_country_info(country_name):
    link = f"{base_url}{country_name}"
    response = requests.get(link)
    if response.status_code != 200:
        print(f"Error, Status Code: {response.status_code}")
        return None

    data = response.json()
    data_dict = data[0]
    pop = format(round(data_dict["population"]), ",")
    area = format(round(data_dict["area"]), ",")

    st.text(
        f"Country: {data_dict["name"]["common"]}\n"
        f"Official Name: {data_dict["name"]["official"]}\n"
        f"Capital: {data_dict["capital"][0]}\n"
        f"Region: {data_dict["region"]}\n"
        f"Subregion: {data_dict["subregion"]}\n"
        f"Population: {pop}\n"
        f"Area: {area} km²\n\n"
        f"Languages: "
    )
    items = list(data_dict["languages"].values())
    for item in items:
        st.text(f"- {item}")

    st.text(f"\nCurrencies: ")
    cur = data_dict["currencies"]
    keys = list(cur.keys())
    cdicts = list(cur.values())
    n = 0
    for x in keys:
         st.text(f"- {cdicts[n]["name"]} ({keys[n]})\n")
         n += 1

    st.text(f"Timezones: \n")
    tzs = data_dict["timezones"]
    n = 0
    for x in tzs:
        st.text(f"- {tzs[n]}")
        n+=1
    flg = data_dict["flags"]["png"]
    st.image(flg, width="content")


st.header("Country Explorer")
search = st.text_input("Enter country name")
get_country_info(search)


