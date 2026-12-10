from maestro.domains import OFF, ON
from maestro.integrations import StateChangeEvent
from maestro.triggers import cron_trigger, state_change_trigger
from maestro.utils import Notif, clear_notification

from registry import person
from scripts.common.icons import Icon

from .common import Nyx, Tess, get_vehicle_config

DEFAULT_CHARGE_LIMIT = 80


def get_high_charge_limit_tag(name: str) -> str:
    return f"{name.lower()}_high_charge_limit"


def is_high_charge_limit(state: str) -> bool:
    try:
        return float(state) > DEFAULT_CHARGE_LIMIT
    except ValueError:
        return False


@state_change_trigger(Nyx.charger, Tess.charger, to_state=ON)
def high_charge_limit(state_change: StateChangeEvent) -> None:
    vehicle = get_vehicle_config(state_change.entity_id)
    if is_high_charge_limit(vehicle.charge_limit.state):
        name = vehicle.__name__
        Notif(
            title="High Charge Limit",
            message=f"{name} is plugged in with a charge limit of {vehicle.charge_limit.state}%.",
            tag=get_high_charge_limit_tag(name),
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


@state_change_trigger(Nyx.charger, Tess.charger, to_state=OFF)
def unplugged_clear_high_charge_limit(state_change: StateChangeEvent) -> None:
    vehicle = get_vehicle_config(state_change.entity_id)
    if is_high_charge_limit(vehicle.charge_limit.state):
        clear_notification(get_high_charge_limit_tag(vehicle.__name__), person.marshall)


@state_change_trigger(Nyx.charge_limit, Tess.charge_limit)
def lowered_clear_high_charge_limit(state_change: StateChangeEvent) -> None:
    if is_high_charge_limit(state_change.old.state) and not is_high_charge_limit(
        state_change.new.state
    ):
        name = get_vehicle_config(state_change.entity_id).__name__
        clear_notification(get_high_charge_limit_tag(name), person.marshall)
