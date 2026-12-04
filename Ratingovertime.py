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
            elif game['black']['username'] == username:
                ratings.append(game['black']['rating'])
                dates.append(game['end_time'])
            else:
                print("Something has failed")

    dates = [pd.to_datetime(dates[i], unit='s', utc=True) for i in range(len(dates))]
    comp_data = {
        'Ratings' : ratings,

    }

    rt = pd.DataFrame(comp_data, index=(dates))
    rt.plot(linestyle=None)
    plt.show()
    

