from datetime import timedelta

from maestro.domains import ON
from maestro.triggers import cron_trigger, state_change_trigger
from maestro.utils import Notif, clear_notification, local_now

from registry import binary_sensor, person
from scripts.common.icons import Icon

FEED_CHELSEA_TAG = "feed_chelsea"


@cron_trigger(hour=8)
@cron_trigger(hour=20, minute=30)
def feed_chelsea_reminder() -> None:
    now = local_now()
    if binary_sensor.chelsea_cabinet.last_changed > now - timedelta(hours=2):
        return

    Notif(
        title="Feed Beth",
        message=f"Don't forget Chelsea's {'breakfast' if now.hour < 12 else 'dinner'}",
        tag=FEED_CHELSEA_TAG,
        image=Notif.Image(Icon.PAW),
        priority=Notif.Priority.TIME_SENSITIVE,
    ).send(person.marshall, person.emily)


@state_change_trigger(binary_sensor.chelsea_cabinet, to_state=ON)
def clear_feed_chelsea_reminder() -> None:
    clear_notification(FEED_CHELSEA_TAG, person.marshall, person.emily)
