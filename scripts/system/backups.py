from maestro.triggers import cron_trigger
from maestro.utils import Notif

from registry import person, sensor
from scripts.common.icons import Icon


@cron_trigger(hour=8)
def check_cloud_backup_state() -> None:
    if sensor.backup_state.state != "backed_up":
        Notif(
            title="Cloud Backup Failed",
            message="Google Drive backup appears to have failed - Check add-on",
            image=Notif.Image(Icon.CLOUD_ALERT),
        ).send(person.marshall)
