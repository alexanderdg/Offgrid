import logging
from binary_fractions import TwosComplement
from BatteryFET import BatteryFET
from BatteryProtection import BatteryProtection

class Battery:
    def __init__(self, canbus):
        self.canbus = canbus
        self.logger = logging.getLogger(__name__)
        self.batteryData = BatteryData()

    def readData(self):
        result = True
        msgList = self.canbus.readRegister(2, 0, 5)
        if len(msgList) == 5:
            if msgList[0] is not None and len(msgList[0]) == 8:
                self.batteryData.batVoltage = (msgList[0].data[4] << 8 | msgList[0].data[5]) * 0.01
                currentvalue = float(msgList[0].data[6] << 8 | msgList[0].data[7])
                # if MSB bit is set then it's a 2complement number
                if currentvalue >= 32768:
                    currentvalue = TwosComplement.to_float("{0:b}".format(msgList[0].data[6] << 8 | msgList[0].data[7]))
                self.batteryData.batCurrent = currentvalue * 0.01
            else:
                result = False
            if msgList[1] is not None and len(msgList[1]) == 8:
                # Decode remaining capacity
                self.batteryData.remainingCapacity = (msgList[1].data[0] << 8 | msgList[1].data[1]) * 0.01
                # Decode nominal capacity
                self.batteryData.nominalCapacity = (msgList[1].data[2] << 8 | msgList[1].data[3]) * 0.01
                # Decode cycles
                self.batteryData.cycles = (msgList[1].data[4] << 8 | msgList[1].data[5])
            else:
                result = False
            if msgList[2] is not None and len(msgList[2]) == 8:
                data = msgList[2].data[4] << 8 | msgList[2].data[5]
                self.batteryData.batteryProtection.protectionStatus = data
                self.batteryData.batteryProtection.cellOverVoltageProtection = data & 1
                self.batteryData.batteryProtection.cellUnderVoltageProtection = (data >> 1) & 1
                self.batteryData.batteryProtection.batteryOverVoltageProtection = (data >> 2) & 1
                self.batteryData.batteryProtection.batteryUnderVoltageProtection = (data >> 3) & 1
                self.batteryData.batteryProtection.chargeOverTemperatureProtection = (data >> 4) & 1
                self.batteryData.batteryProtection.chargeUnderTemperatureProtection = (data >> 5) & 1
                self.batteryData.batteryProtection.dischargeOverTemperatureProtection = (data >> 6) & 1
                self.batteryData.batteryProtection.dischargeUnderTemperatureProtection = (data >> 7) & 1
                self.batteryData.batteryProtection.chargeOCProtection = (data >> 8) & 1
                self.batteryData.batteryProtection.dischargeOCProtection = (data >> 9) & 1
                self.batteryData.batteryProtection.shortCircuit = (data >> 10) & 1
                self.batteryData.batteryProtection.FEDIC = (data >> 11) & 1
                self.batteryData.batteryProtection.softwareLock = (data >> 12) & 1

                # Decode software version
                self.batteryData.softwareVersion = str(msgList[2].data[6] / 10.0)
                # Decode RSOC
                self.batteryData.RSOC = msgList[2].data[7]
            else:
                result = False
            if msgList[3] is not None and len(msgList[3]) == 8:
                # Decode FETcontrol
                data = msgList[3].data[0]
                self.batteryData.batteryFET.chargeFET = data & 1
                self.batteryData.batteryFET.dischargeFET = (data >> 1) & 1
                # Decode battery strings
                data = msgList[3].data[1]
                self.batteryData.batteryStrings = data
                # decode NTC's
                data = msgList[3].data[2]
                self.batteryData.NTCsensors = data
                # decode NTCtemperatures
                dataTemperature1 = msgList[3].data[3] << 8 | msgList[3].data[4]
                dataTemperature2 = msgList[3].data[5] << 8 | msgList[3].data[6]
                self.batteryData.temperature1 = (dataTemperature1 - 2731) / 10.0
                self.batteryData.temperature2 = (dataTemperature2 - 2731) / 10.0

            else:
                result = False
        else:
            self.logger.error("error in number of received CAN bytes")

    def getBatVoltage(self):
        return self.batteryData.batVoltage

    def getBatCurrent(self):
        return self.batteryData.batCurrent

    def getRemainingCapacity(self):
        return self.batteryData.remainingCapacity

    def getNominalCapacity(self):
        return self.batteryData.nominalCapacity

    def getCycles(self):
        return self.batteryData.cycles

    def getBatteryProtection(self):
        return self.batteryData.batteryProtection

    def getSoftwareVersion(self):
        return self.batteryData.softwareVersion

    def getRSOC(self):
        return self.batteryData.RSOC

    def getBatteryFet(self):
        return self.batteryData.batteryFET

    def getBatteryStringst(self):
        return self.batteryData.batteryStrings

    def getNTCSensors(self):
        return self.batteryData.NTCsensors

    def getTemperature1(self):
        return self.batteryData.temperature1

    def getTemperature2(self):
        return self.batteryData.temperature2

    def getTemperature3(self):
        return self.batteryData.temperature3

    def getBatteryData(self):
        return self.batteryData

class BatteryData:
    batVoltage = 0
    batCurrent = 0
    remainingCapacity = 0
    nominalCapacity = 0
    cycles = 0
    batteryProtection = BatteryProtection()
    softwareVersion = ""
    RSOC = 0
    batteryFET = BatteryFET()
    batteryStrings = 0
    NTCsensors = 0
    temperature1 = 0
    temperature2 = 0
    temperature3 = 0