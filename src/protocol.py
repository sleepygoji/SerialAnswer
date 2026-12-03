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

def parse(buf):

    while True:
        i=buf.find(SYNC)
        if i<0:
            if buf.endswith(b"\xA5"):
                left = b"\xA5"
            else:
                left = b""
            return None,left

        if i>0:
            buf=buf[i:]

        if len(buf) < 8:
            return None,buf

        length=buf[5]
        if length>64:
            buf=buf[1:]
            continue
        total = 8 +length
        if len(buf) < total:
            return None,buf
        frame=buf[:total]
        jiaoyan1=frame[-1] << 8
        jioayan=frame[-2] | jiaoyan1
        real=crc16(frame[2:total-2])
        if jioayan!=real:
            buf=buf[1:]
            continue
        return{ "ver":frame[2],
                "type":frame[3],
                "seq":frame[4],
                "len":length,
                "data":frame[6:6+length],
                },buf[total:]
                





