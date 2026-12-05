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
def rating(username, YYYY):
    ratings = []
    dates = []
    colour = []
    outcome = []
    for i in range(1,13):
        month = f"{i:02d}"
        url = f'https://api.chess.com/pub/player/{username}/games/{YYYY}/{month}'
        response = requests.get(url, headers=headers, timeout=(3, 10))
        data = response.json()

        games = data['games']
        
        for game in games:
            if game['white']['username'] == username:
                ratings.append(game['white']['rating'])
                dates.append(game['end_time'])
                colour.append('W')
                if game['white']['result'] == 'win':
                    outcome.append(1)
                else:
                    outcome.append(0)
            elif game['black']['username'] == username:
                ratings.append(game['black']['rating'])
                dates.append(game['end_time'])
                colour.append('B')

                if game['black']['result'] == 'win':
                    outcome.append(1)
                else:
                    outcome.append(0)
            else:
                print("Something has failed")

    dates = [pd.to_datetime(dates[i], unit='s', utc=True) for i in range(len(dates))]
    comp_data = {
        'Ratings' : ratings,
        'Dates' : dates,
        'Colour' : colour,
        'Outcome' : outcome
    }


    rt = pd.DataFrame(comp_data)
    rt.set_index('Dates', inplace=True)

    white = rt[rt['Colour'] == 'W'].copy()
    black = rt[rt['Colour'] == 'B'].copy()

    white['WR'] = white['Outcome'].rolling(window=25).mean()
    black['WR'] = black['Outcome'].rolling(window=25).mean()


    fig, (ax1, ax2) = plt.subplots(2,1, figsize=(10,10), sharex=True)
    ax1.plot(rt.index, rt['Ratings'], color='blue', label='Rating')
    ax1.set_ylabel('Rating') 
    ax1.tick_params(labelleft=True, labelright=True, labeltop=False, labelbottom=False,left=True, right=True, top=False, bottom = True)
    ax1.legend()

    ax2.plot(white.index, white['WR'],color='g', label='White Win Rate', )
    ax2.plot(black.index, black['WR'],color='black', label='Black Win Rate' )
    ax2.tick_params(labelleft=True, labelright=True, labeltop=True, labelbottom=False,left=True, right=True, top=True, bottom = False)
    ax2.set_ylabel('Win Rate')
    ax2.set_xlabel('Date')
    ax2.legend()

    plt.show()

