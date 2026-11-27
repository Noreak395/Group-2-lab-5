
import time
import os

class SDCard:
    CMD_TIMEOUT = 1000

    def __init__(self, spi, cs):
        self.spi = spi
        self.cs = cs
        self.cs.value(1)

        self.init_card()

    def init_card(self):
        self.cs.value(1)

        # Send initial clock pulses
        for _ in range(10):
            self.spi.write(b'\xff')

        self.cs.value(0)

        # Reset card
        self.cmd(0, 0, 0x95)

        # Initialize card
        for _ in range(100):
            if self.cmd(1, 0, 0xff) == 0:
                break
            time.sleep_ms(10)

        # Check card type
        self.cmd(58, 0, 0xff)
        self.spi.read(4, 0xff)

        # Enable block addressing
        self.cmd(16, 512, 0xff)

        self.cs.value(1)

    def cmd(self, cmd, arg, crc):
        self.cs.value(0)

        self.spi.write(bytes([0x40 | cmd]))
        self.spi.write(arg.to_bytes(4, 'big'))
        self.spi.write(bytes([crc]))

        for _ in range(self.CMD_TIMEOUT):
            response = self.spi.read(1, 0xff)
            if response and response[0] & 0x80 == 0:
                return response[0]

        return 0xff

    def readblocks(self, block_num, buf):
        self.cmd(17, block_num, 0xff)

        while self.spi.read(1, 0xff)[0] != 0xfe:
            pass

        self.spi.readinto(buf)
        self.spi.read(2, 0xff)

        self.cs.value(1)

    def writeblocks(self, block_num, buf):
        self.cmd(24, block_num, 0xff)

        self.spi.write(b'\xfe')
        self.spi.write(buf)
        self.spi.write(b'\xff\xff')

        response = self.spi.read(1, 0xff)
        self.cs.value(1)

    def ioctl(self, op, arg):
        if op == 4:
            return 512
        if op == 5:
            return 0
        if op == 6:
            return 0
        return None
