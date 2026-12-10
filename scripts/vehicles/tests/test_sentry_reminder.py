from typing import Any

from maestro.domains import OFF, ON
from maestro.integrations import Domain
from maestro.testing import MaestroTest

from registry import person, zone
from scripts.vehicles.common import Tess

from .. import sentry_reminder


def test_reminder_job_gets_set_and_cancelled(mt: MaestroTest) -> None:
    # Job gets scheduled when Tess arrives at the deprees
    mt.trigger_state_change(Tess.location, new=zone.the_deprees.entity_name)
    mt.assert_job_scheduled(sentry_reminder.SENTRY_REMINDER_JOB_ID, sentry_reminder.send_reminder)

    # Test job gets cancelled when Tess leaves
    mt.trigger_state_change(Tess.location, old=zone.the_deprees.entity_name)
    mt.assert_job_not_scheduled(sentry_reminder.SENTRY_REMINDER_JOB_ID)


def test_send_reminder_triggers_notif(mt: MaestroTest) -> None:
    # Notif doesn't fire if sentry is off
    mt.set_state(Tess.sentry_mode, OFF)
    sentry_reminder.send_reminder()
    mt.assert_action_not_called(Domain.NOTIFY, person.marshall.notify_action_name)

    # Notif fires if sentry is on
    mt.set_state(Tess.sentry_mode, ON)
    sentry_reminder.send_reminder()
    mt.assert_action_called(Domain.NOTIFY, person.marshall.notify_action_name)


def test_reminder_cleared(mt: MaestroTest) -> None:
    clear_kwargs: dict[str, Any] = {
        "message": "clear_notification",
        "data": {"tag": sentry_reminder.SENTRY_REMINDER_TAG},
    }
    notify_action = person.marshall.notify_action_name

    # Sentry turning off elsewhere doesn't clear
    mt.set_state(Tess.location, "Away")
    mt.trigger_state_change(Tess.sentry_mode, old=ON, new=OFF)
    mt.assert_action_not_called(Domain.NOTIFY, notify_action)

    # Sentry turning off at the deprees clears
    mt.set_state(Tess.location, zone.the_deprees.entity_name)
    mt.trigger_state_change(Tess.sentry_mode, old=ON, new=OFF)
    mt.assert_action_called(Domain.NOTIFY, notify_action, call_count=1, **clear_kwargs)

    # Leaving the deprees clears
    mt.trigger_state_change(Tess.location, old=zone.the_deprees.entity_name, new="Away")
    mt.assert_action_called(Domain.NOTIFY, notify_action, call_count=2, **clear_kwargs)
