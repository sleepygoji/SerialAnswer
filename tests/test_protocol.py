from src.protocol import crc16,build,parse

def test_crc16():
    assert crc16(b"123456789") == 0x29B1

def hx(data):
    return " ".join(f"{b:02X}" for b in data) #辅助函数，变可读

def test_mingpai():
    assert hx(build(0x01,1)) == "A5 5A 03 01 01 00 1D 1B"
def linshi(typ=0x81,seq=2,payload=None):
    if payload is None:
        payload = bytes(range(20))
    return build(typ,seq,payload)
def test_parse_1():
    f,rest=parse(linshi())
    assert f["len"]==20
    assert f["data"]==bytes(range(20))

