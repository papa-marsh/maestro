from enum import Enum, StrEnum

from maestro.utils import Notif


class Icon(StrEnum):
    BABY = "mdi:baby"
    BABY_BUGGY = "mdi:baby-buggy"
    BASEBALL = "mdi:baseball"
    BATTERY_UNKNOWN = "mdi:battery-unknown"
    CALENDAR_TODAY = "mdi:calendar-today"
    CAR_ELECTRIC = "mdi:car-electric"
    CAR_ELECTRIC_OUTLINE = "mdi:car-electric-outline"
    CLOUD = "mdi:cloud"
    CLOUD_OFF_OUTLINE = "mdi:cloud-off-outline"
    CLOUD_OUTLINE = "mdi:cloud-outline"
    CRADLE = "mdi:cradle"
    DOG = "mdi:dog"
    DOOR_OPEN = "mdi:door-open"
    FAN = "mdi:fan"
    FINANCE = "mdi:finance"
    FIRE = "mdi:fire"
    FOOTBALL = "mdi:football"
    HARDDISK = "mdi:harddisk"
    HEADSET = "mdi:headset"
    HELP = "mdi:help"
    HISTORY = "mdi:history"
    HOME = "mdi:home"
    HOME_ASSISTANT = "mdi:home-assistant"
    HOME_IMPORT_OUTLINE = "mdi:home-import-outline"
    HUMAN_FEMALE_DANCE = "mdi:human-female-dance"
    HUMAN_MALE_FEMALE = "mdi:human-male-female"
    HVAC = "mdi:hvac"
    HVAC_OFF = "mdi:hvac-off"
    LOCK = "mdi:lock"
    LOCK_OPEN_VARIANT = "mdi:lock-open-variant"
    LOCK_QUESTION = "mdi:lock-question"
    MAP_CLOCK = "mdi:map-clock"
    MEMORY = "mdi:memory"
    NAVIGATION = "mdi:navigation"
    PROGRESS_QUESTION = "mdi:progress-question"
    RADIATOR = "mdi:radiator"
    ROAD_VARIANT = "mdi:road-variant"
    SERVER = "mdi:server"
    SHIELD_AIRPLANE = "mdi:shield-airplane"
    SHIELD_MOON = "mdi:shield-moon"
    SLEEP = "mdi:sleep"
    SNOWFLAKE = "mdi:snowflake"
    STORE = "mdi:store"
    TIMELAPSE = "mdi:timelapse"
    TIMER_OUTLINE = "mdi:timer-outline"
    THERMOMETER = "mdi:thermometer"
    THERMOMETER_OFF = "mdi:thermometer-off"
    THERMOMETER_WATER = "mdi:thermometer-water"
    UPDATE = "mdi:update"
    WEB_OFF = "mdi:web-off"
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
    battery: float, charging: bool = False, full_threshold: int = 100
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
