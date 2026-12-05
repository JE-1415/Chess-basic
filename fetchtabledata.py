#%%
import requests
import pandas as pd
import matplotlib as plt
import json


headers = {
    "User-Agent": "my-app/1.0 (username: Quantavius1)"
}


pd.set_option('display.max_rows', None)


def fetch_games(username, YYYY, MM):
    """Takes in chess.com username, year in 4 digit format, month in two digit format and displays
    all games from that time with usernames, ratings and outcomes from both players"""




    url = f'https://api.chess.com/pub/player/{username}/games/{YYYY}/{MM}'
    response = requests.get(url, headers=headers, timeout=(3, 10))
    datag = response.json()
    Wusernames = [datag['games'][i]['white']['username'] for i in range(len(datag['games']))]
    Busernames = [datag['games'][i]['black']['username'] for i in range(len(datag['games']))]

    Wrating = [datag['games'][i]['white']['rating'] for i in range(len(datag['games']))]
    Brating = [datag['games'][i]['black']['rating'] for i in range(len(datag['games']))]

    Wresult = [datag['games'][i]['white']['result'] for i in range(len(datag['games']))]
    Bresult = [datag['games'][i]['black']['result'] for i in range(len(datag['games']))]

    gamedata = {
        'White username' : (Wusernames),
        'Black username' : (Busernames),
        'White rating' : (Wusernames),
        'Black rating' : (Brating),
        'White result' : (Wresult),
        'Black result' : (Bresult)
    }

    gd = pd.DataFrame(gamedata)
    return gd


# %%
