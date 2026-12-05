#%%
import requests
import pandas as pd
import matplotlib.pyplot as plt
import json
from datetime import datetime, timezone

pd.set_option('display.max_rows', None)

headers = {
    "User-Agent": "my-app/1.0 (username: Quantavius1)"
}
def openingFreq(username, YYYY):
    positions = []
    for i in range(1,13):
        month = f"{i:02d}"
        url = f'https://api.chess.com/pub/player/{username}/games/{YYYY}/{month}'
        response = requests.get(url, headers=headers, timeout=(3, 10))
        data = response.json()

        games = data['games']
        
        for game in games:
            pos = game['eco']
            positions.append(pos.split('/', -1)[-1])


    freq = {

    }

    for position in positions:
        freq[position] = 0
        for i in range(len(positions)):
            if position == positions[i]:
                freq[position] += 1


    freq_table = []

    for pos, freqs in freq.items():
        freq_table.append({'Position': pos, 'Frequency': freqs})

    fr = pd.DataFrame(freq_table)
    fr.set_index('Position', inplace=True)
    fr = fr.sort_values(by='Frequency')
    fr.tail(10).plot(kind='bar', legend=False, color = 'g')
    fr.head(5).plot(kind='bar', color='r', legend=False)
    print(fr)
    plt.show()
