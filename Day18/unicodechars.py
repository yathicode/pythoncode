url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

import requests
from bs4 import BeautifulSoup


def print_secret_message(url):
    print("<<<<<<<<<<function kicking off!>>>>>")
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    characters = {}
    max_x = 0
    max_y = 0

    rows = soup.find_all("tr")

    for row in rows:
        cells = row.find_all(["td", "th"])

        if len(cells) != 3:
            continue

        values = [cell.get_text(strip=True) for cell in cells]

        try:
            x = int(values[0])
            char = values[1]
            y = int(values[2])
        except ValueError:
            continue

        characters[(x, y)] = char

        max_x = max(max_x, x)
        max_y = max(max_y, y)

    if not characters:
        print("No character data found.")
        return

    for y in range(max_y, -1,-1):
        line = ""

        for x in range(max_x + 1):
            line += characters.get((x, y), " ")

        print(line)
print(f"starting printing program.....")
print_secret_message(url)
print(f"printing program finished....")
