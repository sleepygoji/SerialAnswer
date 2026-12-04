import time
import serial
from src.protocol import build,parse

ser = None
seq=0
buf=b""

def openport(port):
    global ser
    ser=serial.Serial(port,115200,timeout=0.04) #小心半帧？

def closeport():
    ser.close()


