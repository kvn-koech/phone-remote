import logging
# pyrefly: ignore [missing-import]
from roku import Roku

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TCLTVController:
    def __init__(self):
        self.roku_tv = None
        self.mode = "mock"
        self._discover_tv()

    def _discover_tv(self):
        logger.info("Attempting to auto-discover TCL Roku TV on the local network...")
        try:
            # Discover Roku devices on the network
            rokus = Roku.discover()
            if rokus:
                self.roku_tv = rokus[0]
                self.mode = "roku"
                logger.info(f"Successfully connected to TCL Roku TV at {self.roku_tv.host}!")
            else:
                logger.warning("No TCL Roku TV found. Falling back to Mock TV Mode.")
                logger.warning("If your TCL TV is an Android TV, we will need its IP address.")
        except Exception as e:
            logger.error(f"Error discovering TV: {e}. Falling back to Mock TV Mode.")

    def send_command(self, command):
        """
        Sends command to TV. Falls back to mock if not connected.
        """
        if self.mode == "mock":
            logger.info(f"[MOCK] Executing TV Command: {command}")
            return {"status": "success", "command": command, "message": f"Executed {command} on mock TV"}
        
        try:
            logger.info(f"Sending {command} to TCL Roku TV")
            # Map our standard commands to Roku commands
            cmd_map = {
                'POWER': self.roku_tv.power,
                'UP': self.roku_tv.up,
                'DOWN': self.roku_tv.down,
                'LEFT': self.roku_tv.left,
                'RIGHT': self.roku_tv.right,
                'OK': self.roku_tv.select,
                'BACK': self.roku_tv.back,
                'HOME': self.roku_tv.home,
                'MUTE': self.roku_tv.volume_mute,
                'VOL_UP': self.roku_tv.volume_up,
                'VOL_DOWN': self.roku_tv.volume_down,
                'CH_UP': self.roku_tv.channel_up,
                'CH_DOWN': self.roku_tv.channel_down,
                'INPUT': self.roku_tv.input_tuner,
                'SETTINGS': self.roku_tv.info
            }
            
            if command in cmd_map:
                cmd_map[command]() # Execute Roku command
                return {"status": "success", "command": command, "message": f"Executed {command} on TCL Roku TV"}
            else:
                logger.warning(f"Command {command} not mapped to Roku.")
                return {"status": "error", "command": command, "message": "Command not mapped"}
                
        except Exception as e:
            logger.error(f"Failed to send command to TV: {e}")
            return {"status": "error", "command": command, "message": str(e)}
