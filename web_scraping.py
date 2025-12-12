import requests
from bs4 import BeautifulSoup
import csv

date = input("enter date : ")
page = requests.get(f"https://www.yallakora.com/match-center/?date={date}")

def main(page):
    src = page.content
    soup = BeautifulSoup(src, "lxml")
    matches_details = []

    championships = soup.find_all("div", class_="matchCard")

    for champ in championships:
        title_tag = champ.find("h2")
        if not title_tag:
            continue
        championship_title = title_tag.text.strip()

        matches = champ.find_all("li")
        for m in matches:
            teamA = m.find("div", class_="teamA")
            teamB = m.find("div", class_="teamB")
            result = m.find("div", class_="MResult")

            if not (teamA and teamB and result):
                continue

            team_A = teamA.text.strip()
            team_B = teamB.text.strip()

            score_spans = result.find_all("span", class_="score")
            if len(score_spans) == 2:
                score = f"{score_spans[0].text.strip()} - {score_spans[1].text.strip()}"
            else:
                score = "لم تبدأ"

            time_tag = result.find("span", class_="time")
            match_time = time_tag.text.strip() if time_tag else "غير معروف"

            matches_details.append({
                "نوع البطولة": championship_title,
                "الفريق الأول": team_A,
                "الفريق الثاني": team_B,
                "ميعاد المباراة": match_time,
                "النتيجة": score
            })

    if not matches_details:
        print("No matches found for this date.")
        return

    keys = matches_details[0].keys()
    with open('matches-details.csv', 'w', encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, keys)
        writer.writeheader()
        writer.writerows(matches_details)

    print("file created")

main(page)