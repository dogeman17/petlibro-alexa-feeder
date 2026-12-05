import logging

from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.utils import get_slot_value, is_intent_name, is_request_type

import config
import petlibro

log = logging.getLogger(__name__)
sb = SkillBuilder()

ASK = "How many rounds should I dispense?"


def ask(h, text):
    return h.response_builder.speak(text).ask(ASK).response


def tell(h, text):
    return h.response_builder.speak(text).set_should_end_session(True).response


@sb.request_handler(can_handle_func=is_request_type("LaunchRequest"))
def launch(h):
    return ask(h, ASK)


@sb.request_handler(can_handle_func=is_intent_name("FeedIntent"))
def feed(h):
    raw = get_slot_value(h, "rounds")
    if raw is None:
        return ask(h, ASK)
    try:
        rounds = int(raw)
    except ValueError:
        return ask(h, "I didn't catch the number. " + ASK)
    if rounds < 1 or rounds > config.MAX_ROUNDS:
        return ask(h, "I can dispense from 1 to %d rounds. %s" % (config.MAX_ROUNDS, ASK))
    word = "round" if rounds == 1 else "rounds"
    try:
        petlibro.feed(config, rounds)
    except petlibro.FeedUnconfirmed as exc:
        log.error("Feed unconfirmed: %s", exc)
        return tell(h, "I sent the command but couldn't confirm it. "
                       "Check the feeder or the app before trying again.")
    except petlibro.PetlibroError as exc:
        log.error("%s", exc)
        return tell(h, "Sorry, the feeding didn't go through. Please use the PETLIBRO app.")
    return tell(h, "Okay, dispensing %d %s." % (rounds, word))


@sb.request_handler(can_handle_func=lambda h: is_intent_name("AMAZON.HelpIntent")(h)
                    or is_intent_name("AMAZON.FallbackIntent")(h))
def help_handler(h):
    return ask(h, "You can say, dispense three rounds. " + ASK)


@sb.request_handler(can_handle_func=lambda h: is_intent_name("AMAZON.CancelIntent")(h)
                    or is_intent_name("AMAZON.StopIntent")(h)
                    or is_intent_name("AMAZON.NavigateHomeIntent")(h))
def stop(h):
    return tell(h, "Okay.")


@sb.request_handler(can_handle_func=is_request_type("SessionEndedRequest"))
def ended(h):
    return h.response_builder.response


@sb.exception_handler(can_handle_func=lambda h, e: True)
def on_error(h, exc):
    log.error(exc, exc_info=True)
    return tell(h, "Something went wrong. Check the app to see whether food was dispensed.")


lambda_handler = sb.lambda_handler()
