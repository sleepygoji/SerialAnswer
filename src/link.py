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

def get_real(typ,zaihe):
    global ser,seq,buf
    seq=(seq+1)%256
    frame=build(typ,seq,zaihe)
    
    for _ in range(3):
        ser.write(frame)
        for _ in range(6):
            a=ser.read(64)
            if a:
                buf+=a
                f,res=parse(buf)
                if f is None:
                    buf = res
                    continue
                else:
                    if f["seq"]==seq:
                        buf = res
                        return f

    raise TimeoutError(f"0x{typ:02X}超时")

            
