from src.protocol import crc16,build

def test_crc16():
    assert crc16(b"123456789") == 0x29B1

def hx(data):
    return " ".join(f"{b:02X}" for b in data) #辅助函数，变可读

def test_mingpai():
    assert hx(build(0x01,1)) == "A5 5A 03 01 01 00 1D 1B"

