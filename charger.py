


class Charger:
    def __init__(self, canbus, logger):
        self.canbus = canbus
        self.batteryVoltage = -1.00
        self.batteryCurrent = -1.00
        self.solarVoltage = -1.00
        self.solarCurrent = -1.00
        self.temperature = -1.00
        self.state = ""

        self.chargeStatesNames = ["OFF", "INIT", "LOW_VOLTAGE", "CHARGING", "TOPOFF", "FAULT"]
        self.logger = logger

    def readData(self):
        result = True
        msgList = self.canbus.readRegister(1, 1, 1)
        if len(msgList) == 1:
            msg = msgList[0]
            if (msg is not None) and (len(msg) == 8):
                self.batteryVoltage = (msg.data[0] << 8 | msg.data[1]) / 1000.0
                self.batteryCurrent = (msg.data[2] << 8 | msg.data[3]) / 1000.0
                self.solarVoltage = (msg.data[4] << 8 | msg.data[5]) / 1000.0
                self.solarCurrent = (msg.data[6] << 8 | msg.data[7]) / 1000.0
            else:
                result = False
        else:
            self.logger.error("error in number of received CAN bytes")
        msgList = self.canbus.readRegister(1, 2, 1)
        if len(msgList) == 1:
            msg2 = msgList[0]
            if (msg2 is not None) and (len(msg2) == 3):
                self.temperature = (msg2.data[0] << 8 | msg2.data[1]) / 100.0
                self.state = self.chargeStatesNames[msg2.data[2]]
            else:
                result = False
            if result is False:
                self.logger.error("error in CAN read data")
        else:
            self.logger.error("error in number of received CAN bytes")
        return result

    def getBatteryVoltage(self):
        return self.batteryVoltage

    def getBatteryCurrent(self):
        return self.batteryCurrent

    def getSolarVoltage(self):
        return self.solarVoltage

    def getSolarCurrent(self):
        return self.solarCurrent

    def getTemperature(self):
        return self.temperature

    def getState(self):
        return self.state

    def getChargerData(self):
        chargerData = ChargerData()
        chargerData.batteryVoltage = self.batteryVoltage
        chargerData.batteryCurrent = self.batteryCurrent
        chargerData.solarVoltage = self.solarVoltage
        chargerData.solarCurrent = self.solarCurrent
        chargerData.temperature = self.temperature
        chargerData.state = self.state
        return chargerData

    def enableCharger(self):
        self.canbus.writeRegister(1, 0, 1)

    def disableCharger(self):
        self.canbus.writeRegister(1, 0, 0)


class ChargerData:
    batteryVoltage = -1.0
    batteryCurrent = -1.0
    solarVoltage = -1.0
    solarCurrent = -1.0
    temperature = -1.0
    state = ""
