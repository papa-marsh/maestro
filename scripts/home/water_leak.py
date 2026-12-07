from maestro.domains import OFF, ON
from maestro.triggers import state_change_trigger
from maestro.utils import Notif, local_now

from registry import binary_sensor, person
from scripts.common.icons import Icon, NotifColor


@state_change_trigger(binary_sensor.laundry_room_water_leak, from_state=OFF, to_state=ON)
def laundry_room_water_leak() -> None:
    _send_leak_alert("Laundry Room")


@state_change_trigger(binary_sensor.dishwasher_water_leak, from_state=OFF, to_state=ON)
def dishwasher_water_leak() -> None:
    _send_leak_alert("Dishwasher")


def _send_leak_alert(location: str) -> None:
    time = local_now().strftime("%-I:%M %p")
    Notif(
        title="⚠️ Water Leak Detected ⚠️",
        message=f"{location} water detected at {time}",
        priority=Notif.Priority.CRITICAL,
        image=NotifColor.CRITICAL.image(Icon.WATER_ALERT),
    ).send(person.marshall)
