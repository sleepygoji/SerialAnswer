from src.protocol import crc16

def test_crc16():
    assert crc16(b"123456789") == 0x29B1
