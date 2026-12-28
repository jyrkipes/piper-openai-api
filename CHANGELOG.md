# Changelog

Kaikki merkittävät muutokset tähän projektiin kirjataan tähän tiedostoon.

Formaatti perustuu Keep a Changelog -käytäntöön.

---

## [Unreleased]

### Added
- OpenAI-yhteensopiva TTS API (`/v1/audio/speech`)
- Piper-pohjainen tekstistä puheeksi -generointi
- `/v1/models` endpoint käytettävissä olevien äänten listaamiseen
- `/health` health check endpoint
- Docker-tuki
- Tuki useille Piper-äänille (`.onnx` + `.onnx.json`)
- `.env`-konfiguraatio `pydantic-settings`-pohjaisesti

### Changed
- Siirretty Piper-käynnistys suoraan CLI-binäärin kautta
- Yhdistetty ääni- ja mallipolkujen hallinta `Settings`-luokkaan

### Fixed
- Virheenkäsittely puuttuville äänimalleille
- Docker build -konfiguraation CMD-syntaksi

---

## [0.1.0] - 2026-07-03

### Added
- Ensimmäinen toimiva versio
- OpenAI-yhteensopiva TTS endpoint
- Docker build ja runtime -tuki
