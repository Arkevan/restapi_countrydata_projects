import argparse
import requests
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("name")
args = parser.parse_args()
target_country = args.name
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
    print(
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
        print(f"- {item}")

    print(f"\nCurrencies: ")
    cur = data_dict["currencies"]
    keys = list(cur.keys())
    cdicts = list(cur.values())
    n = 0
    for x in keys:
         print(f"- {cdicts[n]["name"]} ({keys[n]})\n")
         n += 1

    print(f"Timezones: \n")
    tzs = data_dict["timezones"]
    n = 0
    for x in tzs:
        print(f"- {tzs[n]}")
        n+=1
    flg = data_dict["flags"]["png"]
    print(f"\nFlag: {flg}")

get_country_info(target_country)
