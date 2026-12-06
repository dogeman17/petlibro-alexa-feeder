# PETLIBRO Alexa Feeder

Dispense food from a PETLIBRO feeder by voice, with two versions:

| | Alexa+ version | Classic skill |
|---|---|---|
| Works with Alexa+ on | Yes | No |
| Example | "Alexa, turn on cat food six" or your own routine phrase | "Alexa, tell cat feeder six" |
| Runs on | Free Cloudflare Worker + URL Switch | Free Alexa-hosted skill |
| Setup | [alexa-plus/SETUP.md](alexa-plus/SETUP.md) | [SETUP.md](SETUP.md) |

**Unofficial.** Not affiliated with or endorsed by PETLIBRO or Amazon. It uses an undocumented PETLIBRO cloud API that could change or stop working at any time.

## Features
- Choose the number of portions by voice
- Free to run, with no home server
- At most 10 portions per command (configurable)
- Never retries a feed on its own, and says so when it can't confirm one

## Requirements
- A feeder that uses the main **PETLIBRO** app (not PETLIBRO Lite)
- A second PETLIBRO account with the feeder shared to it
- Alexa+ version: a free Cloudflare account and the free **URL Switch** Alexa skill
- Classic skill: an Amazon developer account on the **same Amazon account as your Echo**, and **Alexa+ turned off**

## Known limitations
- **Alexa+ and the classic skill:** Alexa+ answered "I don't see a cat feeder in your setup" instead of running the skill. Use the Alexa+ version, or turn Alexa+ off.
- **Alexa+ version:** Alexa may say something went wrong even when food came out, because URL Switch stops waiting. Ticking **Always report success** hides this, but then Alexa says OK even if a feed fails. Your secret feed address is stored by the URL Switch service.
- **Household profiles:** if the Echo recognizes your voice as a different profile, it may not find the skill.
- **Routines:** with Alexa+ on, routines whose action types an "ask cat feeder" command did not work. Routines that turn on a URL Switch device are the intended way to use custom phrases.
- **Limits are per command, not per day.** Anyone who can talk to your Echo can feed repeatedly.
- Tested live on a single feeder with the PETLIBRO app 1.9.80 (December 2026). Other models are untested.

Keep your normal feeding schedule in the PETLIBRO app. Don't rely on this for your pet's meals.

## Security
Classic skill: your PETLIBRO password is stored in `lambda/config.py` inside your own skill. Alexa+ version: it's stored as a Cloudflare secret, and the feed address is protected by a long random key you create. Anyone with that full address can feed your pet.
 Use a password you use nowhere else, and never commit that file (it is listed in `.gitignore`, but uploading through a website ignores that list).

## Tests
The tests use a local stand-in server, so no food is dispensed.

    pip install ask-sdk-core
    python tests/test_skill.py
    node tests/test_worker.mjs

## Credits
The API request format follows [praveensharma/HomebridgeLibro](https://github.com/praveensharma/HomebridgeLibro) (MIT). Built with help from Claude.

## License
[MIT](LICENSE)
