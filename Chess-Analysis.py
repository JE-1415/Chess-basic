#%%
import requests
import pandas as pd
import matplotlib as plt
import matplotlib.pyplot as pyplt
import json
from datetime import datetime, timezone

headers = {
   "User-Agent": "my-app/1.0 (username: )"  #Put Chess.com username here for this to work
}


pd.set_option('display.max_rows', None)


def player_games(username, YYYY, MM):
    """Takes in chess.com username (caps sensitive) year in 4 digit format, month in two digit format and displays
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
        'White rating' : (Wrating),
        'Black rating' : (Brating),
        'White result' : (Wresult),
        'Black result' : (Bresult)
    }

    gd = pd.DataFrame(gamedata)
    return gd




def rating(username, YYYY, time_control='600', window=25):
    """Takes Chess.com Username (caps sensitive) year, time control and window for rolling mean and graphs rating over that time frame 
    along with 25 game moving average of black and white win rate. Larger rolling mean means better graph but need more games for it.
    Rated games only."""
        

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
            if game['time_control'] == time_control and game['rated'] == True:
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

    white['WR'] = white['Outcome'].rolling(window=window).mean()
    black['WR'] = black['Outcome'].rolling(window=window).mean()


    fig, (ax1, ax2) = pyplt.subplots(2,1, figsize=(10,10), sharex=True)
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

    pyplt.show()
    


def openingFreq(username, YYYY):
    """Takes Chess.com username (caps sensitive) and year and plots 10 most frequent positions and 5 least frequent positions in your games over the year
    on all RATED games"""



    positions = []
    for i in range(1,13):
        
        month = f"{i:02d}"
        url = f'https://api.chess.com/pub/player/{username}/games/{YYYY}/{month}'
        response = requests.get(url, headers=headers, timeout=(3, 10))
        data = response.json()

        games = data['games']
        
        for game in games:
            if game['rated'] == True:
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
    pyplt.show()
