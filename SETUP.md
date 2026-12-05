# Cat feeder Alexa skill: setup

Works with feeders that use the main **PETLIBRO** app (not **PETLIBRO Lite**).
It uses an unofficial connection to PETLIBRO, so an update on their end could break it.

**Before you start:** this worked only with **Alexa+ turned off**. Say "Alexa, exit Alexa Plus" to your Echo. The Alexa phone app and website may still use Alexa+.

## 1. Make a second PETLIBRO account
PETLIBRO allows one login per account at a time.
1. Create a new account with a different email and a password you use nowhere else.
2. From your main account, share the feeder with the new one.
3. Accept the invite on the new account, then sign your phone back into your main account.

## 2. Create the skill
1. Go to https://developer.amazon.com/alexa/console/ask and sign in with **the same Amazon account your Echo uses**.
2. Create Skill. Name: Cat Feeder. Language: English (US). Model: Custom. Hosting: **Alexa-hosted (Python)**. Template: Start from scratch.

## 3. Add the voice commands
1. Build tab > Interaction Model > JSON Editor.
2. Replace everything with the contents of `interaction_model.json`.
3. Save, then Build skill.

## 4. Add the code
1. Code tab. Replace everything in `lambda/lambda_function.py` with the new one.
2. Create `lambda/petlibro.py` and paste in that file. Create `lambda/config.py` and paste in the contents of `config.example.py`.
3. In `config.py`, enter the second account's email and password.
4. Leave `requirements.txt` as it is. Click Save, then Deploy.

## 5. Turn it on and test
1. Test tab: change the dropdown to **Development**.
2. Stand by the feeder and say: **"Alexa, ask cat feeder to dispense one round."**
3. Check that exactly one portion came out. You do not need to publish the skill.

## 6. Shorter phrase
Say **"Alexa, tell cat feeder six."** Any number from 1 to 10 works.

## If it doesn't work
- Alexa says the feeding didn't go through: the Code tab's logs show why (usually a wrong password or the feeder not shared).
- Several devices on the account: the logs list their serial numbers. Put the feeder's in `DEVICE_SN`.
- Alexa says she doesn't see a cat feeder in your setup: check that Alexa+ is off.
- Alexa answers as if the skill doesn't exist: check step 5.1, that the Amazon accounts match, and that the Echo's language is English (US).
- Works for one person but not another: the Echo may be switching profiles by voice. Deleting that person's Voice ID fixed it for the author, at the cost of voice personalization.
- Login fails with the right password: try setting `APP_VERSION` in `petlibro.py` to your app's version.
