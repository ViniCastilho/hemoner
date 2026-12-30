class BitMask:
    def __init__(self, length: int):
        self.mask = bytearray(length)
    #def:

    def paint(self, index: int, length: int):
        if index < 0 or length < 0:
            raise ValueError("Index and length must be non-negative")
        #if:

        for bit in range(index, index + length):
            byte_index = bit // 8
            bit_index = bit % 8

            if byte_index >= len(self.mask):
                raise IndexError("Bit range exceeds mask capacity")
            #if:

            self.mask[byte_index] |= 1 << bit_index
        #for:
    #def:
    
    def __bool__(self):
        return any(self.mask)
    #def:

    def __and__(self, other):
        if len(self.mask) != len(other.mask):
            raise ValueError("Masks must have the same length")
        #if:

        result = BitMask(len(self.mask))
        result.mask = bytearray(
            a & b for a, b in zip(self.mask, other.mask)
        )
        return result
    #def:

    def __bytes__(self):
        return bytes(self.mask)
    #def:

    def __str__(self):
        return ''.join(
            str((byte >> bit) & 1)
            for byte in self.mask
            for bit in range(8)
        )[0:len(self.mask)]
    #def:

    def __repr__(self):
        return repr(bytes(self.mask))
    #def:
#class: