import struct
import src.link*

def readname():
    f=link.get_real(0x01)
    i=f["data"]

    return {
            "xingtu": struct.unpack("<H", i[0:2])[0],
            "first": struct.unpack("<3f", i[2:6])[0],
            "second": struct.unpack("<3f", i[6:10])[0],
            "third"：struct.unpack("<3f", i[10:14])[0],          
            "speed":struct.unpack("<f", i[14:18])[0],
            "light_request":struct.unpack("<H", i[18:])[0],
            }
