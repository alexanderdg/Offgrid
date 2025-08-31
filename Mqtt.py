import paho.mqtt.client as mqtt

class Mqtt:
    def __init__(self, charger, load):
        self.mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.mqttc.on_connect = self.onConnect
        self.mqttc.on_message = self.onMessage
        self.charger = charger
        self.load = load

    def startMqtt(self):
        self.mqttc.connect("localhost", 1883, 60)
        self.mqttc.loop_start()
        self.subscribe()

    def onConnect(self, client, userdata, flags, reason_code, properties):
        print("MQTT is connected to broker")

    def onMessage(self, client, userdata, msg):
        if msg.topic == "MPPT/CHARGERCONTROL":
            if str(msg.payload) == "b'ON'":
                self.charger.enableCharger()
            else:
                self.charger.disableCharger()
        elif msg.topic == "LOAD/LOAD1":
            if str(msg.payload) == "b'ON'":
                self.load.enableLoad1()
            else:
                self.load.disableLoad1()
        elif msg.topic == "LOAD/LOAD2":
            if str(msg.payload) == "b'ON'":
                self.load.enableLoad2()
            else:
                self.load.disableLoad2()


    def subscribe(self):
        self.mqttc.subscribe("MPPT/CHARGERCONTROL")
        self.mqttc.subscribe("LOAD/LOAD1")
        self.mqttc.subscribe("LOAD/LOAD2")
        self.mqttc.subscribe("CONVERTER/CONTROL")

    def pushMqttChargerData(self, chargerdata):
        self.mqttc.publish("MPPT/BATTERYVOLTAGE", "{:.2f}".format(chargerdata.batteryVoltage))
        self.mqttc.publish("MPPT/BATTERYCURRENT", "{:.2f}".format(chargerdata.batteryCurrent))
        self.mqttc.publish("MPPT/SOLARVOLTAGE", "{:.2f}".format(chargerdata.solarVoltage))
        self.mqttc.publish("MPPT/SOLARCURRENT", "{:.2f}".format(chargerdata.solarCurrent))
        self.mqttc.publish("MPPT/STATE", chargerdata.state)
        self.mqttc.publish("MPPT/HSTEMP", "{:.2f}".format(chargerdata.temperature))

    def pushMqqtBatteryData(self, batteryData):
        self.mqttc.publish("BATTERY/BATVOLTAGE", "{:.2f}".format(batteryData.batVoltage))
        self.mqttc.publish("BATTERY/BATCURRENT", "{:.2f}".format(batteryData.batCurrent))
        self.mqttc.publish("BATTERY/REMCAPACITY", "{}".format(batteryData.remainingCapacity))
        self.mqttc.publish("BATTERY/NOMCAPACITY", "{}".format(batteryData.nominalCapacity))
        self.mqttc.publish("BATTERY/BATCYCLES", "{}".format(batteryData.cycles))
        self.mqttc.publish("BATTERY/BATRSOC", "{}".format(batteryData.RSOC))
        self.mqttc.publish("BATTERY/TEMPERATURE1", "{}".format(batteryData.temperature1))
        self.mqttc.publish("BATTERY/TEMPERATURE2", "{}".format(batteryData.temperature2))

    def pushMqqtLoadData(self):
        if self.load.load1Status == 1:
            self.mqttc.publish("LOAD/LOADSTATUS1", "ON")
        else:
            self.mqttc.publish("LOAD/LOADSTATUS1", "OFF")
        if self.load.load2Status == 1:
            self.mqttc.publish("LOAD/LOADSTATUS2", "ON")
        else:
            self.mqttc.publish("LOAD/LOADSTATUS2", "OFF")