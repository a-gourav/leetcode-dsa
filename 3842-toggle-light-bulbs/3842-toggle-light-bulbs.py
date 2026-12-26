class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # Track the on/off state of each bulb index (0 = off, 1 = on).
        # Size 101 covers bulb indices in the range [0, 100].
        bulb_states = [0] * 101

        # Each occurrence of an index toggles that bulb's state.
        for index in bulbs:
            bulb_states[index] ^= 1

        # Collect indices whose final state is "on" (value 1).
        return [index for index, state in enumerate(bulb_states) if state]
