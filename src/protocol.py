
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

