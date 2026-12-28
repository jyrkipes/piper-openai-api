# CLAUDE.md – piper-openai-api

Tämä tiedosto ohjaa Claude Codea tässä repositoriossa. Lue se kokonaan ennen ensimmäistä muutosta.

## Mikä tämä on
FastAPI-palvelin, joka tarjoaa paikalliset Piper-puheäänet OpenAI-yhteensopivan rajapinnan kautta
(`/v1/audio/speech`, `/v1/models`), esimerkiksi Open WebUI:lle. Ajetaan suoraan Pythonilla tai Dockerissa.

## Hakemistot
| Polku | Sisältö |
|---|---|
| `piper_openai_api/main.py` | rajapinnan reitit ja pyynnön tarkistus |
| `piper_openai_api/piper.py` | puhesynteesi Piperin komentorivillä |
| `piper_openai_api/audio.py` | muunnos wavista muihin äänimuotoihin (ffmpeg) |
| `piper_openai_api/config.py` | asetukset (`.env`) ja äänien haku |
| `tests/` | pytest-testit vale-Piperilla, äänimalleja ei tarvita |
| `voices/` | äänimallit, ei versionhallinnassa |

## Komennot
```
.venv/bin/pip install -e ".[dev]"                                              # asennus
.venv/bin/python -m uvicorn piper_openai_api.main:app --host 0.0.0.0 --port 8000  # käynnistys
docker compose up --build                                                      # käynnistys Dockerissa
.venv/bin/python -m pytest -q                                                  # testit
laatu gate                                                                     # laatuportti (joka commitissa)
```

## Projektin omat periaatteet
- Repo on julkinen: ei sisäisiä koneiden nimiä, osoitteita eikä käytäntöjä.
- CI ajetaan GitHubin koneella, ei koskaan omalla ajokoneella: julkisen repon forkista voisi muuten ajaa koodia siellä.
- Synteesi ei saa jättää väliaikaistiedostoja eikä estää palvelinta vastaamasta muihin pyyntöihin.

## Älä
- commitoi tunnuksia, salasanoja, `.env`-tiedostoa tai äänimalleja

## Yhteiset laatusäännöt
Säännöt tulevat yksityisestä laatu-reposta, eikä niitä kopioida tähän (älä aja `laatu paivita`):
@~/src/laatu/standardi/yhteinen.md
