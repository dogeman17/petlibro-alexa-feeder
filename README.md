# PETLIBRO Alexa Feeder

A private, self-hosted Alexa skill that dispenses food from a PETLIBRO feeder by voice:

> "Alexa, tell cat feeder six."

**Unofficial.** Not affiliated with or endorsed by PETLIBRO or Amazon. It uses an undocumented PETLIBRO cloud API that could change or stop working at any time.

## Features
- Choose the number of portions by voice
- Runs as a free-tier Alexa-hosted skill, with no home server
- At most 10 portions per command (configurable)
- Never retries a feed on its own, and says so when it can't confirm one

## Requirements
- A feeder that uses the main **PETLIBRO** app (not PETLIBRO Lite)
- A second PETLIBRO account with the feeder shared to it
- An Amazon developer account on the **same Amazon account as your Echo**
- **Alexa+ turned off** (see below)

## Setup
See [SETUP.md](SETUP.md).

## Known limitations
- **Alexa+:** in the author's setup, Alexa+ answered that it didn't see the device instead of running the skill. Turning Alexa+ off fixed it.
- **Household profiles:** if the Echo recognizes your voice as a different profile, it may not find the skill.
- **Routines:** a shorter phrase through an Alexa Routine did not work with Alexa+ on, and has not been confirmed with it off.
- **Limits are per command, not per day.** Anyone who can talk to your Echo can feed repeatedly.
- Tested live on a single feeder with the PETLIBRO app 1.9.80 (December 2026). Other models are untested.

Keep your normal feeding schedule in the PETLIBRO app. Don't rely on this for your pet's meals.

## Security
Your PETLIBRO password is stored in `lambda/config.py` inside your own skill. Use a password you use nowhere else, and never commit that file (it is listed in `.gitignore`, but uploading through a website ignores that list).

## Tests
The tests use a local stand-in server, so no food is dispensed.

    pip install ask-sdk-core
    python tests/test_skill.py

## Credits
The API request format follows [praveensharma/HomebridgeLibro](https://github.com/praveensharma/HomebridgeLibro) (MIT). Built with help from Claude.

## License
[MIT](LICENSE)
