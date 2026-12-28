# Birthday Surprise

A Flask birthday microsite with an animated gift reveal and a private,
client-side message-sharing flow.

## Run locally

```powershell
python -m pip install -r requirements.txt
python app.py
```

The greeting uses generic names unless `BIRTHDAY_RECIPIENT` and
`BIRTHDAY_SENDER` are set in the environment. Messages are shared through the
browser and are not uploaded or stored by this app.

Run the privacy checks with `python -m unittest discover -s tests`.