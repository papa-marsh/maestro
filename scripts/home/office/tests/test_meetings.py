from maestro.domains import AWAY, HOME, OFF, ON
from maestro.integrations import Domain
from maestro.testing import MaestroTest
from maestro.triggers import HassEvent

from registry import maestro, person, switch
from scripts.common.event_type import EventType

from .. import meetings


def test_initialize_meeting_active_entity(mt: MaestroTest) -> None:
    # Entity created by hass startup
    mt.assert_entity_does_not_exist(maestro.meeting_active)
    mt.trigger_hass_event(HassEvent.STARTUP)
    mt.assert_entity_exists(maestro.meeting_active)

    # No-op if entity already exists
    mt.set_state(maestro.meeting_active, ON)
    mt.trigger_hass_event(HassEvent.STARTUP)
    mt.assert_state(maestro.meeting_active, ON)


def test_toggle_meeting_active(mt: MaestroTest) -> None:
    # Event toggles meeting_active entity
    mt.set_state(maestro.meeting_active, OFF)
    mt.trigger_event(EventType.MEETING_ACTIVE)
    mt.assert_state(maestro.meeting_active, ON)
    mt.trigger_event(EventType.MEETING_ACTIVE)
    mt.assert_state(maestro.meeting_active, OFF)


def test_send_meeting_notif(mt: MaestroTest) -> None:
    # Notif doesn't send when Emily's away
    mt.set_state(person.emily, AWAY)
    mt.trigger_state_change(maestro.meeting_active, new=ON)
    mt.assert_action_not_called(Domain.NOTIFY, person.emily.notify_action_name)

    # Notif sends when Emily arrives home if meeting is active
    mt.trigger_state_change(person.emily, new=HOME)
    mt.assert_action_called(Domain.NOTIFY, person.emily.notify_action_name)

    # Notif sends immediately if Emily is home
    mt.clear_action_calls()
    mt.trigger_state_change(maestro.meeting_active, new=OFF)
    mt.assert_action_called(
        Domain.NOTIFY, person.emily.notify_action_name, call_count=0, title="Dad's In a Meeting"
    )
    mt.trigger_state_change(maestro.meeting_active, new=ON)
    mt.assert_action_called(Domain.NOTIFY, person.emily.notify_action_name)


def test_toggle_door_leds(mt: MaestroTest) -> None:
    # Door LEDs respond to meeting active event
    mt.trigger_state_change(maestro.meeting_active, new=ON)
    mt.assert_action_called(Domain.SWITCH, "turn_on", switch.office_door_led.id)
    mt.trigger_state_change(maestro.meeting_active, new=OFF)
    mt.assert_action_called(Domain.SWITCH, "turn_off", switch.office_door_led.id)


def test_meeting_end_clears_notif(mt: MaestroTest) -> None:
    mt.trigger_state_change(maestro.meeting_active, old=ON, new=OFF)
    mt.assert_action_called(
        Domain.NOTIFY,
        person.emily.notify_action_name,
        message="clear_notification",
        data={"tag": meetings.MEETING_NOTIF_TAG},
    )
