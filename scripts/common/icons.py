from enum import Enum, StrEnum

from maestro.utils import Notif


class Icon(StrEnum):
    ACCOUNT_VOICE_OFF = "mdi:account-voice-off"
    BABY = "mdi:baby"
    BABY_BUGGY = "mdi:baby-buggy"
    BASEBALL = "mdi:baseball"
    BATTERY_ARROW_UP = "mdi:battery-arrow-up"
    BATTERY_UNKNOWN = "mdi:battery-unknown"
    BED_CLOCK = "mdi:bed-clock"
    CALENDAR_TODAY = "mdi:calendar-today"
    CAR_ELECTRIC = "mdi:car-electric"
    CAR_ELECTRIC_OUTLINE = "mdi:car-electric-outline"
    CHART_TIMELINE_VARIANT = "mdi:chart-timeline-variant"
    CLOCK_EDIT_OUTLINE = "mdi:clock-edit-outline"
    CLOUD = "mdi:cloud"
    CLOUD_ALERT = "mdi:cloud-alert"
    CLOUD_OFF_OUTLINE = "mdi:cloud-off-outline"
    CLOUD_OUTLINE = "mdi:cloud-outline"
    CONSOLE = "mdi:console"
    CRADLE = "mdi:cradle"
    DOG = "mdi:dog"
    DOOR_OPEN = "mdi:door-open"
    EV_PLUG_TESLA = "mdi:ev-plug-tesla"
    FAN = "mdi:fan"
    FINANCE = "mdi:finance"
    FIRE = "mdi:fire"
    FOOTBALL = "mdi:football"
    GARAGE_OPEN = "mdi:garage-open"
    HARDDISK = "mdi:harddisk"
    HEADSET = "mdi:headset"
    HELP = "mdi:help"
    HISTORY = "mdi:history"
    HOME = "mdi:home"
    HOME_ASSISTANT = "mdi:home-assistant"
    HOME_CLOCK = "mdi:home-clock"
    HOME_EXPORT_OUTLINE = "mdi:home-export-outline"
    HOME_IMPORT_OUTLINE = "mdi:home-import-outline"
    HUMAN_FEMALE_DANCE = "mdi:human-female-dance"
    HUMAN_MALE_FEMALE = "mdi:human-male-female"
    HVAC = "mdi:hvac"
    HVAC_OFF = "mdi:hvac-off"
    LOCK = "mdi:lock"
    LOCK_OPEN_VARIANT = "mdi:lock-open-variant"
    LOCK_QUESTION = "mdi:lock-question"
    MAP_CLOCK = "mdi:map-clock"
    MAP_MARKER_CHECK = "mdi:map-marker-check"
    MAP_MARKER_RADIUS = "mdi:map-marker-radius"
    MAP_MARKER_RIGHT = "mdi:map-marker-right"
    MEMORY = "mdi:memory"
    NAVIGATION = "mdi:navigation"
    PAW = "mdi:paw"
    PROGRESS_QUESTION = "mdi:progress-question"
    RADIATOR = "mdi:radiator"
    ROAD_VARIANT = "mdi:road-variant"
    SERVER = "mdi:server"
    SHIELD_AIRPLANE = "mdi:shield-airplane"
    SHIELD_CAR = "mdi:shield-car"
    SHIELD_MOON = "mdi:shield-moon"
    SLEEP = "mdi:sleep"
    SNOWFLAKE = "mdi:snowflake"
    STORE = "mdi:store"
    THERMOMETER = "mdi:thermometer"
    THERMOMETER_OFF = "mdi:thermometer-off"
    THERMOMETER_WATER = "mdi:thermometer-water"
    THERMOSTAT = "mdi:thermostat"
    THERMOSTAT_AUTO = "mdi:thermostat-auto"
    TIMELAPSE = "mdi:timelapse"
    TIMER_OUTLINE = "mdi:timer-outline"
    TIMER_SAND = "mdi:timer-sand"
    UPDATE = "mdi:update"
    WASHING_MACHINE = "mdi:washing-machine"
    WATER_ALERT = "mdi:water-alert"
    WEB_OFF = "mdi:web-off"
    WHITE_BALANCE_SUNNY = "mdi:white-balance-sunny"
    Z_WAVE = "mdi:z-wave"


class NotifColor(Enum):
    """Notification icon colors as (background, icon) pairs"""

    MARSHALL = ("#FF9A3C", "#7A3300")
    EMILY = ("#F48FB1", "#880E4F")
    OLIVIA = ("#B07FE6", "#3E1477")
    ELLIE = ("#FFD43B", "#6E5200")
    CRITICAL = ("#EF5350", "#5C0000")

    def __init__(self, background: str, foreground: str) -> None:
        self.background = background
        self.foreground = foreground

    def image(self, icon: Icon) -> Notif.Image:
        return Notif.Image(
            icon,
            icon_color=self.foreground,
            icon_background_color=self.background,
        )


def battery_icon(
    battery: float,
    charging: bool = False,
    full_threshold: int = 100,
) -> str:
    """
    Returns a battery icon name corresponding to how full the battery is and whether it's charging.
    Output string includes "mdi:" prefix. Use full_threshold if "full" is less than 100%.
    """
    if 0 < battery < 1:
        battery *= 100
    battery = min(battery * (100 / full_threshold), 100)

    icon = "mdi:battery-charging-" if charging else "mdi:battery-"
    icon += str(round(battery / 10) * 10)

    return "mdi:battery" if icon == "mdi:battery-100" else icon
