from datetime import timedelta

from maestro.domains import OFF, ON
from maestro.integrations import Domain
from maestro.testing import MaestroTest
from maestro.utils import local_now

from registry import binary_sensor, person

from .. import chelsea


def test_feed_chelsea_reminder(mt: MaestroTest) -> None:
    # Notif doesn't send after recent state change
    half_hour_ago = local_now() - timedelta(minutes=30)
    mt.set_state(
        entity=binary_sensor.chelsea_cabinet,
        state=OFF,
        attributes={"last_changed": half_hour_ago},
    )
    chelsea.feed_chelsea_reminder()
    mt.assert_action_not_called(Domain.NOTIFY, person.marshall.notify_action_name)
    mt.assert_action_not_called(Domain.NOTIFY, person.emily.notify_action_name)

    # Notif sends to both people if no recent state change
    eight_hours_ago = local_now() - timedelta(hours=8)
    mt.set_state(
        entity=binary_sensor.chelsea_cabinet,
        state=OFF,
        attributes={"last_changed": eight_hours_ago},
    )
    chelsea.feed_chelsea_reminder()
    mt.assert_action_called(Domain.NOTIFY, person.marshall.notify_action_name)
    mt.assert_action_called(Domain.NOTIFY, person.emily.notify_action_name)


def test_cabinet_opened_clears_reminder(mt: MaestroTest) -> None:
    mt.trigger_state_change(binary_sensor.chelsea_cabinet, old=OFF, new=ON)
    for target in (person.marshall, person.emily):
        mt.assert_action_called(
            Domain.NOTIFY,
            target.notify_action_name,
            message="clear_notification",
            data={"tag": chelsea.FEED_CHELSEA_TAG},
        )
