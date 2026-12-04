import struct
from src.link import get_real


def readname():
    f=get_real(0x01,b"")
    i=f["data"]

    return {
            "xingtu": struct.unpack("<H", i[0:2])[0],
            "first": struct.unpack("<f", i[2:6])[0],
            "second": struct.unpack("<f", i[6:10])[0],
            "third":struct.unpack("<f", i[10:14])[0],          
            "speed":struct.unpack("<f", i[14:18])[0],
            "light_request":struct.unpack("<H", i[18:])[0],
            }
