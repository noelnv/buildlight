import serial
import logging

logger = logging.getLogger('BuildLight')
logger.setLevel(logging.DEBUG)
# create file handler which logs even debug messages
fh = logging.FileHandler('BuildLight.log')
fh.setLevel(logging.DEBUG)
# create console handler with a higher log level
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)
# create formatter and add it to the handlers
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fh.setFormatter(formatter)
ch.setFormatter(formatter)
# add the handlers to the logger
logger.addHandler(fh)
logger.addHandler(ch)


USB_SERIAL = '/dev/tty.usbmodem1411'
USB_BAUD = 115200

USB_TIMEOUT = 5

STRINGS = {
    'CONNECTING': 'Connecting to BuildLight...',
    'READY': 'Arduino Ready',
    'ONLINE': 'BuildLight is online.',
    'OFFLINE': 'BuildLight failed to connect.',
    'TX': '-> ',
    'RX': '<- '
}


COMMANDS = {
    'COMM_ERROR': 0, 
    'ACK': 1, 
    'ARDUINO_READY': 2,
    'ERR': 3,
    'all_off': 4,
    'id_off': 5,
    'all_fade_speed': 6,
    'id_fade_speed': 7,
    'all_time_adj': 8,
    'id_time_adj': 9,
    'all_fade_rgb': 10,
    'id_fade_rgb': 11,
    'all_set_rgb': 12,
    'id_set_rgb': 13,
    'all_fade_random_rgb': 14,
    'id_fade_random_rgb': 15,
    'id_get_rgb': 16,
    'all_play_script': 17,
    'id_play_script': 18,
    'all_stop_script': 19,
    'id_stop_script': 20,
}

LIGHT_1 = 0
LIGHT_2 = 1
LIGHT_3 = 2

class BuildLight:
    def __init__(self):
        self.ser = serial.Serial(USB_SERIAL, USB_BAUD, timeout=USB_TIMEOUT)
        self.arduinoReady()
        
    def sendCommand(self, *args):
        cmdStr = ''

        for i in range(len(args)):
            cmdStr+=str(args[i])
            if i < (len(args) - 1):
                cmdStr+=','
            else:
                cmdStr+=';'

        logger.debug(STRINGS['TX'] + cmdStr)
        self.ser.write(cmdStr)
        return self.read()

    def read(self):
        respStr = self.ser.readline().strip()
        logger.debug(STRINGS['RX'] + respStr)
        valList = respStr[:-1].split(',')
        rcmd = valList[0]
        if(int(rcmd) == COMMANDS['ACK']):
            return valList[1:]
        else:
            logger.error(respStr)

    def arduinoReady(self):
        result = self.sendCommand(COMMANDS['ARDUINO_READY'])
        if(result[0] == STRINGS['READY']):
            logger.info(STRINGS['ONLINE'])
        else:
            logger.info(STRINGS['OFFLINE'])
        return result;

    def all_off(self):
        result = self.sendCommand(COMMANDS['all_off'])
        logger.info(result)
        return result

    def id_off(self, lightId):
        result = self.sendCommand(COMMANDS['id_off'], lightId)
        logger.info(result)
        return result;

    def all_fade_speed(self):
        pass
    def id_fade_speed(self):
        pass
    def all_time_adj(self):
        pass
    def id_time_adj(self):
        pass
    def all_fade_rgb(self, r, g, b):
        result = self.sendCommand(COMMANDS['all_fade_rgb'],r,g,b)
        logger.info(result)
        return result

    def id_fade_rgb(self, lightId, r, g, b):
        result = self.sendCommand(COMMANDS['id_fade_rgb'], lightId, r, g, b)
        logger.info(result)
        return result

    def all_set_rgb(self):
        pass
    def id_set_rgb(self):
        pass
    def all_fade_random_rgb(self):
        pass
    def id_fade_random_rgb(self):
        pass
    def id_get_rgb(self):
        pass
    def all_play_script(self):
        pass
    def id_play_script(self):
        pass
    def all_stop_script(self):
        pass
    def id_stop_script(self):
        pass

