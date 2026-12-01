import socket
from contextlib import suppress
from dataclasses import asdict

from maestro.domains import ON, UNAVAILABLE, UNKNOWN, Sensor
from maestro.integrations import StateManager
from maestro.triggers import (
    HassEvent,
    MaestroEvent,
    cron_trigger,
    hass_trigger,
    maestro_trigger,
)
from maestro.utils import IntervalSeconds, local_now, resolve_timestamp

from registry import maestro, sensor, update
from scripts.frontend.common.entity_card import EntityCardAttributes, RowColor
from scripts.frontend.common.icons import Icon

card = maestro.entity_card_6

ZWAVE_CHECK_JOB_ID = "post_startup_zwave_check"
CARD_ICON = Icon.SERVER
RESOURCE_ALERT_PERCENT = 80


@hass_trigger(HassEvent.STARTUP)
@maestro_trigger(MaestroEvent.STARTUP)
def initialize_card() -> None:
    attributes = EntityCardAttributes(
        title="Hass",
        icon=CARD_ICON,
    )
    StateManager().initialize_hass_entity(
        entity_id=card.id,
        state="Loading...",
        attributes=asdict(attributes),
        restore_cached=True,
    )
    card.update(
        title=attributes.title,
        row_1_icon=Icon.TIMELAPSE,
        row_2_icon=Icon.MEMORY,
        row_3_icon=Icon.HARDDISK,
    )
    set_row_1()


@cron_trigger("* * * * *")
def set_state() -> None:
    update_available = (
        update.home_assistant_core_update.state == ON
        or update.home_assistant_supervisor_update.state == ON
    )
    if not check_internet_connection():
        state = "Offline"
        icon = Icon.WEB_OFF
        blink = True
    else:
        state = update.home_assistant_core_update.installed_version[2:]
        icon = Icon.UPDATE if update_available else CARD_ICON
        blink = False

    card.update(state=state, icon=icon, active=update_available, blink=blink)


@cron_trigger(minute=0)
def set_row_1() -> None:
    last_boot = resolve_timestamp(sensor.uptime.state)
    elapsed_seconds = (local_now() - last_boot).total_seconds()
    elapsed_hours = int(elapsed_seconds // IntervalSeconds.ONE_HOUR)

    if elapsed_hours < 25:
        value = f"{elapsed_hours} Hours"
    else:
        elapsed_days = int(elapsed_seconds // IntervalSeconds.ONE_DAY)
        value = f"{elapsed_days} Days"

    card.row_1_value = value


@cron_trigger("* * * * *")
def set_resource_rows() -> None:
    row_2_value, row_2_color = format_percent_pair(
        sensor.system_monitor_processor_use,
        sensor.system_monitor_memory_usage,
    )
    row_3_value, row_3_color = format_percent_pair(
        sensor.system_monitor_disk_usage,
        sensor.system_monitor_swap_usage,
    )
    card.update(
        row_2_value=row_2_value,
        row_2_color=row_2_color,
        row_3_value=row_3_value,
        row_3_color=row_3_color,
    )


def format_percent_pair(first: Sensor, second: Sensor) -> tuple[str, RowColor]:
    if any(s.state in [UNKNOWN, UNAVAILABLE] for s in (first, second)):
        return "Offline", RowColor.DEFAULT
    percents = (float(first.state), float(second.state))
    color = RowColor.RED if max(percents) >= RESOURCE_ALERT_PERCENT else RowColor.DEFAULT
    return f"{percents[0]:.0f}% · {percents[1]:.0f}%", color


def check_internet_connection() -> bool:
    """Check internet connection by attempting TCP connections"""
    for host in [("8.8.8.8", 53), ("1.1.1.1", 53)]:
        with suppress(OSError), socket.create_connection(host, timeout=3):
            return True
    return False
