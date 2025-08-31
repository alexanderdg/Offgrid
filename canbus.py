import can

class Canbus:
    def __init__(self, logger):
        self.bus = None
        self.logger = logger

    def canbusInit(self):
        self.bus = can.Bus(interface='slcan', channel='/dev/ttyACM0', bitrate=500000)

    def canbusClose(self):
        self.bus.shutdown()

    def readRegister(self, id, register, numBytes):
        for i in range(5):
            self.bus.recv(0.0)
        msg = None
        msgList = list()
        msgSend = can.Message(arbitration_id=id,
                              data=[register, 0, 0, 0, 0, 0, 0, 0],
                              is_extended_id=False)
        try:
            self.bus.send(msgSend)
        except can.CanError:
            self.logger.error("CAN message hasn't been send")
        for i in range(numBytes):
            try:
                msg = self.bus.recv(0.2)
                msgList.append(msg)
            except Exception as e:
                print(e)
        return msgList

    def writeRegister(self, id, register, data):
        msgSend = can.Message(arbitration_id=id,
                              data=[register, data, 0, 0, 0, 0, 0, 0],
                              is_extended_id=False)
        try:
            self.bus.send(msgSend)
        except can.CanError:
            self.logger.error("CAN message hasn't been send")
