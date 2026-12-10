from maestro.domains import ON, UNAVAILABLE, UNKNOWN
from maestro.integrations import StateChangeEvent
from maestro.triggers import cron_trigger, state_change_trigger
from maestro.utils import Notif, clear_notification

from registry import person
from scripts.common.icons import Icon

from .common import Nyx, Tess, get_vehicle_config

DEFAULT_CHARGE_LIMIT = 80


@state_change_trigger(Nyx.charger, Tess.charger, to_state=ON)
def high_charge_limit(state_change: StateChangeEvent) -> None:
    vehicle = get_vehicle_config(state_change.entity_id)
    if vehicle.charge_limit.state in [UNKNOWN, UNAVAILABLE]:
        return

    if float(vehicle.charge_limit.state) > DEFAULT_CHARGE_LIMIT:
        name = vehicle.__name__
        Notif(
            title="High Charge Limit",
            message=f"{name} is plugged in with a charge limit of {vehicle.charge_limit.state}%.",
            tag="high_charge_limit",
            image=vehicle.notif_color.image(Icon.BATTERY_ARROW_UP),
        ).send(person.marshall)


def get_charge_reminder_tag(name: str) -> str:
    return f"{name.lower()}_charge_reminder"


@cron_trigger(hour=20, minute=30)
def charge_reminder() -> None:
    for vehicle in (Nyx, Tess):
        name = vehicle.__name__

        unplugged = not vehicle.charger.is_on
        low_battery = float(vehicle.battery.state) < float(vehicle.charge_limit.state) - 25

        if vehicle.location.is_home and unplugged and low_battery:
            Notif(
                title=f"{name} Battery",
                message=f"{name} is unplugged with only {vehicle.battery.state}% battery",
                tag=get_charge_reminder_tag(name),
                priority=Notif.Priority.TIME_SENSITIVE,
                image=vehicle.notif_color.image(Icon.EV_PLUG_TESLA),
            ).send(person.marshall, person.emily)


@state_change_trigger(Nyx.charger, Tess.charger, to_state=ON)
def clear_charge_reminder(state_change: StateChangeEvent) -> None:
    name = get_vehicle_config(state_change.entity_id).__name__
    clear_notification(get_charge_reminder_tag(name), person.marshall, person.emily)
