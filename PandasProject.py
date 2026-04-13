import requests
from bs4 import BeautifulSoup
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

def scrape_data(url, tag, class__):
    page = requests.get(url, verify=False)
    
    #return empty list
    if page.status_code != 200:
        return []
    
    soup = BeautifulSoup(page.content, "html.parser")
    tags = soup.find_all(tag, class_ = class__)
    
    #list_ = [tag.text for tag in tags]
    return [tag.text for tag in tags]

#get men's swimming team data
mens_swimming_urls = [
"https://csidolphins.com/sports/mens-swimming-and-diving/roster/2023-2024",
"https://yorkathletics.com/sports/mens-swimming-and-diving/roster",
"https://athletics.baruch.cuny.edu/sports/mens-swimming-and-diving/roster",
"https://www.brooklyncollegeathletics.com/sports/mens-swimming-and-diving/roster",
"https://lindenwoodlions.com/sports/mens-swimming-and-diving/roster",
"https://mckbearcats.com/sports/mens-swimming-and-diving/roster",
"https://ramapoathletics.com/sports/mens-swimming-and-diving/roster",
"https://oneontaathletics.com/sports/mens-swimming-and-diving/roster",
"https://binghamtonbearcats.com/sports/mens-swimming-and-diving/roster/2021-22",
"https://albrightathletics.com/sports/mens-swimming-and-diving/roster/2021-22"]

mens_swimming_names = []
mens_swimming_heights = []
print("Collecting men's swimming team data...")
for mens_swimming_url in mens_swimming_urls:
    temp_1 = scrape_data(mens_swimming_url, "a", "sidearm-roster-player-name")
    mens_swimming_names += [" ".join(name.split("\n")) for name in temp_1]
    temp_2 = scrape_data(mens_swimming_url, "span", "sidearm-roster-player-height")
    mens_swimming_heights += temp_2[:len(temp_1)] #more heights than names so this corrects that

mens_swimming_data = {
"Names" : mens_swimming_names,
"Heights" : mens_swimming_heights }

mens_swimming_df = pd.DataFrame(mens_swimming_data)
mens_swimming_df.to_csv("Men's Swimming Team.csv")

#get women's swimming team data
womens_swimming_urls = [
"https://csidolphins.com/sports/womens-swimming-and-diving/roster/2023-2024",
"https://queensknights.com/sports/womens-swimming-and-diving/roster",
"https://yorkathletics.com/sports/womens-swimming-and-diving/roster",
"https://athletics.baruch.cuny.edu/sports/womens-swimming-and-diving/roster/2021-22?path=wswim",
"https://www.brooklyncollegeathletics.com/sports/womens-swimming-and-diving/roster",
"https://lindenwoodlions.com/sports/womens-swimming-and-diving/roster",
"https://mckbearcats.com/sports/womens-swimming-and-diving/roster",
"https://ramapoathletics.com/sports/womens-swimming-and-diving/roster"
"https://keanathletics.com/sports/womens-swimming-and-diving/roster",
"https://oneontaathletics.com/sports/womens-swimming-and-diving/roster"]

womens_swimming_names = []
womens_swimming_heights = []
print("Collecting women's swimming team data...")
for womens_swimming_url in womens_swimming_urls:
    temp_1 = scrape_data(womens_swimming_url, "a", "sidearm-roster-player-name")
    womens_swimming_names += [" ".join(name.split("\n")) for name in temp_1]
    temp_2 = scrape_data(womens_swimming_url, "span", "sidearm-roster-player-height")
    womens_swimming_heights += temp_2[:len(temp_1)] #more heights than names so this corrects that

womens_swimming_data = {
"Names" : womens_swimming_names,
"Heights" : womens_swimming_heights }

womens_swimming_df = pd.DataFrame(womens_swimming_data)
womens_swimming_df.to_csv("Women's Swimming Team.csv")

#get men's volleyball data
mens_volleyball_urls = [
"https://ccnyathletics.com/sports/mens-volleyball/roster",
"https://lehmanathletics.com/sports/mens-volleyball/roster",
"https://www.brooklyncollegeathletics.com/sports/mens-volleyball/roster",
"https://johnjayathletics.com/sports/mens-volleyball/roster",
"https://athletics.baruch.cuny.edu/sports/mens-volleyball/roster",
"https://mecathletics.com/sports/mens-volleyball/roster",
"https://www.huntercollegeathletics.com/sports/mens-volleyball/roster",
"https://yorkathletics.com/sports/mens-volleyball/roster",
"https://ballstatesports.com/sports/mens-volleyball/roster"]

mens_volleyball_names = []
mens_volleyball_heights = []
print("Collecting men's volleyball team data...")
for mens_volleyball_url in mens_volleyball_urls:
    temp_1 = scrape_data(mens_volleyball_url, "a", "sidearm-roster-player-name")
    mens_volleyball_names += [" ".join(name.split("\n")) for name in temp_1]
    temp_2 = scrape_data(mens_volleyball_url, "span", "sidearm-roster-player-height")
    mens_volleyball_heights += temp_2[:len(temp_1)] #more heights than names so this corrects that

mens_volleyball_data = {
"Names" : mens_volleyball_names,
"Heights" : mens_volleyball_heights }

mens_volleyball_df = pd.DataFrame(mens_volleyball_data)
mens_volleyball_df.to_csv("Men's Volleyball Team.csv")

#get women's volleyball data
womens_volleyball_urls = [
"https://bmccathletics.com/sports/womens-volleyball/roster/2023",
"https://yorkathletics.com/sports/womens-volleyball/roster",
"https://hostosathletics.com/sports/womens-volleyball/roster/2023-2024",
"https://bronxbroncos.com/sports/womens-volleyball/roster/2021",
"https://queensknights.com/sports/womens-volleyball/roster",
"https://augustajags.com/sports/wvball/roster",
"https://flaglerathletics.com/sports/womens-volleyball/roster",
"https://pacersports.com/sports/womens-volleyball/roster",
"https://www.lockhavenathletics.com/sports/womens-volleyball/roster/2024"]

womens_volleyball_names = []
womens_volleyball_heights = []
print("Collecting women's volleyball team data...")
for womens_volleyball_url in womens_volleyball_urls:
    temp_1 = scrape_data(womens_volleyball_url, "a", "sidearm-roster-player-name")
    womens_volleyball_names += [" ".join(name.split("\n")) for name in temp_1]
    temp_2 = scrape_data(womens_volleyball_url, "span", "sidearm-roster-player-height")
    womens_volleyball_heights += temp_2[:len(temp_1)] #more heights than names so this corrects that

womens_volleyball_data = {
"Names" : womens_volleyball_names,
"Heights" : womens_volleyball_heights }

womens_volleyball_df = pd.DataFrame(womens_volleyball_data)
womens_volleyball_df.to_csv("Women's Volleyball Team.csv")

print("Done!")