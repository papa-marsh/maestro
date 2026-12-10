from datetime import timedelta

from maestro.domains import OFF
from maestro.triggers import state_change_trigger
from maestro.utils import JobScheduler, Notif, clear_notification, local_now

from registry import person, zone
from scripts.common.icons import Icon

from .common import Tess

SENTRY_REMINDER_JOB_ID = "sentry_reminder_job_id"
SENTRY_REMINDER_TAG = "turn_sentry_off_reminder"


@state_change_trigger(Tess.location, to_state=zone.the_deprees.entity_name)
def sentry_reminder() -> None:
    """Reminder to turn off Sentry at the deprees after a 30 min debounce"""

    JobScheduler().schedule_job(
        run_time=local_now() + timedelta(minutes=30),
        func=send_reminder,
        job_id=SENTRY_REMINDER_JOB_ID,
    )


@state_change_trigger(Tess.location, from_state=zone.the_deprees.entity_name)
def cancel_reminder() -> None:
    JobScheduler().cancel_job(SENTRY_REMINDER_JOB_ID)
    clear_notification(SENTRY_REMINDER_TAG, person.marshall)


@state_change_trigger(Tess.sentry_mode, to_state=OFF)
def clear_reminder() -> None:
    if Tess.location.state == zone.the_deprees.entity_name:
        clear_notification(SENTRY_REMINDER_TAG, person.marshall)


def send_reminder() -> None:
    if Tess.sentry_mode.state == OFF:
        return

    Notif(
        title="Sentry Mode On",
        message="Consider turning Sentry Mode off to conserve battery",
        tag=SENTRY_REMINDER_TAG,
        image=Tess.notif_color.image(Icon.SHIELD_CAR),
    ).send(person.marshall)
