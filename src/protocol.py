SYNC = b"\xA5\x5A"
VER=0x03
crc_init = 0xFFFF
crc_c1=0x1021



def crc16(data):
    crc=crc_init
    for byte in data:
        crc =crc^(byte << 8)
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1)^crc_c1)&crc_init
            else:
                crc = (crc << 1)&crc_init
    return crc


def build(typ,seq,zaihe=b""):
    if len(zaihe) > 64:
        raise ValueError("载荷字节超过上限")
               
    a=bytes([VER,typ,seq,len(zaihe)]) + zaihe
    check_a=crc16(a)
    check=bytes([check_a&0xFF,check_a >> 8])
    return SYNC+a+check





