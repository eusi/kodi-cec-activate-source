import time
import xbmc

ADDON_NAME = "CEC Activate Source"
MIN_INTERVAL_SECONDS = 3.0


def log(message: str, level: int = xbmc.LOGINFO) -> None:
  xbmc.log(f"[{ADDON_NAME}] {message}", level)


class CecActivator:
  def __init__(self) -> None:
    self.last_trigger_time = 0.0

  def trigger(self, reason: str) -> None:
    now = time.monotonic()

    # Prevent duplicate triggers when multiple Kodi events fire at nearly the same time
    if now - self.last_trigger_time < MIN_INTERVAL_SECONDS:
      log(f"Skipped duplicate CECActivateSource trigger: {reason}")
      return

    self.last_trigger_time = now
    log(f"Sending CECActivateSource due to: {reason}")
    xbmc.executebuiltin("CECActivateSource")


class Monitor(xbmc.Monitor):
  def __init__(self, activator: CecActivator) -> None:
    super().__init__()
    self.activator = activator

  def onScreensaverDeactivated(self) -> None:
    self.activator.trigger("screensaver dismissed")

  def onDPMSDeactivated(self) -> None:
    self.activator.trigger("display woke up")


class Player(xbmc.Player):
  def __init__(self, activator: CecActivator) -> None:
    super().__init__()
    self.activator = activator

  def onAVStarted(self) -> None:
    # Fires when audio/video is actually available
    if self.isPlayingVideo():
      self.activator.trigger("video playback started")


def main() -> None:
  activator = CecActivator()
  monitor = Monitor(activator)
  player = Player(activator)

  log("Service started")

  while not monitor.waitForAbort(10):
    pass

  log("Service stopped")


if __name__ == "__main__":
  main()