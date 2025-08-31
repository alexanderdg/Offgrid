from time import sleep
import threading
from Battery import Battery
from charger import Charger
from canbus import Canbus
from Mqtt import Mqtt
from Load import Load
import queue
import logging



def canbusCollector(stopThreadEvent):
    while not stopThreadEvent.is_set():
        charger.readData()
        chargerData = charger.getChargerData()
        qCharger.put(chargerData)
        battery.readData()
        batteryData = battery.getBatteryData()
        qBattery.put(batteryData)
        sleep(1)
    logger.info("Can bus collector thread stopped")
    print("Can bus collector thread stopped")

def mqttDataPush(stopThreadEvent):
    while not stopThreadEvent.is_set():
        if not qCharger.empty():
            try:
                item = qCharger.get(timeout=0.5)
                mqttimp.pushMqttChargerData(item)
            except queue.Empty:
                logger.error("Error in charger que handling")
        if not qBattery.empty():
            try:
                item = qBattery.get(timeout=0.5)
                mqttimp.pushMqqtBatteryData(item)
            except queue.Empty:
                logger.error("Error in charger que handling")
        mqttimp.pushMqqtLoadData()
        sleep(0.1)
    logger.info("MQTT push thread stopped")
    print("MQTT push thread stopped")

logger = logging.getLogger(__name__)
logging.basicConfig(format='%(asctime)s %(levelname)-8s %(message)s',
                    filename='Offgrid.log',
                    level=logging.INFO,
                    datefmt='%Y-%m-%d %H:%M:%S')


canbus = Canbus(logger)
canbus.canbusInit()
charger = Charger(canbus, logger)
battery = Battery(canbus)
load = Load()
qCharger = queue.Queue()
qBattery = queue.Queue()
stopThreadEvent = threading.Event()

mqttimp = Mqtt(charger, load)
mqttimp.startMqtt()

canThread = threading.Thread(target = canbusCollector, args=(stopThreadEvent,))
mqttThread = threading.Thread(target = mqttDataPush, args=(stopThreadEvent,))
canThread.start()
mqttThread.start()

try:
    while True:
        sleep(1)
except KeyboardInterrupt:
    canbus.canbusClose()
    stopThreadEvent.set()
    canThread.join()