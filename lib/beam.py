from math import radians


class Beam:
    """The sweeping line."""

    def __init__(
        self, colour=(255, 0, 0), opacity=0.7, rotation=0, width=10, length=100
    ):
        """Construct."""
        self.length = length
        self.tail_length = 0
        self.width = width
        self.colour = list(colour) + [opacity]
        self.rotation = radians(rotation)

    def draw(self, ctx):
        """Draw ourself."""
        ctx.rgba(*self.colour)
        ctx.rotate(self.rotation)

        ctx.round_rectangle(
            0,
            0 - (self.width) / 2,
            self.length,
            self.width,
            self.width,
        )

        ctx.fill()
