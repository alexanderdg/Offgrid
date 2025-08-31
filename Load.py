import RPi.GPIO as GPIO
from time import sleep
from rpi_hardware_pwm import HardwarePWM

class Load:
    def __init__(self):
        self.ledstripMonoPWM = HardwarePWM(pwm_channel=1, hz=200, chip=0)
        self.ledstripMonoPWM.start(0)
        self.load1EnablePin = 16
        self.load2EnablePin = 20
        self.load1Status = False
        self.load2Status = False
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        GPIO.setup(self.load1EnablePin, GPIO.OUT)
        GPIO.setup(self.load2EnablePin, GPIO.OUT)



    def writePwmMono(self, pwmvalue):
        self.ledstripMonoPWM.change_duty_cycle(pwmvalue)

    def enableLoad1(self):
        GPIO.output(self.load1EnablePin, GPIO.HIGH)
        self.load1Status = True

    def disableLoad1(self):
        GPIO.output(self.load1EnablePin, GPIO.LOW)
        self.load1Status = False

    def enableLoad2(self):
        GPIO.output(self.load2EnablePin, GPIO.HIGH)
        self.load2Status = True

    def disableLoad2(self):
        GPIO.output(self.load2EnablePin, GPIO.LOW)
        self.load2Status = False