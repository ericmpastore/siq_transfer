import pandas as pd
import pandas_gbq
import json

"""
Docstring for script to read a json file and upload to Google BigQuery

EPastore, 01/16/2025
"""

songs_df = pd.read_json("C:\\Users//epas0//OneDrive//Desktop//my_spotify_data//Spotify Extended Streaming History//Streaming_History_Audio_2015-2025.json")

print(songs_df.head())

songs_df.to_csv('spotify_wrapped.csv',index=False)

pandas_gbq.to_gbq(songs_df,'spotify_wrapped.song_data',project_id='siqifytraining')

