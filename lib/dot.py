from math import cos, pi, radians, sin
from random import randint


class Dot:
    """A Dot."""

    def __init__(self, quantisation, max_distance, size, fade_rate):
        """Construct."""
        self.quantisation = quantisation
        self.max_distance = max_distance
        self.size = size / 2
        self.fade_rate = fade_rate

        self.angle = randint(0, int(360 / self.quantisation) - 1) * self.quantisation
        self.distance = randint(20, self.max_distance)
        self.opacity = 1.0
        self.colour = (255, 255, 255)

        self.x = self.distance * cos(radians(self.angle))
        self.y = -self.distance * sin(radians(self.angle))

        self.drawable = False

        self.life_count = 200

    def draw(self, ctx):
        """Draw."""
        if self.drawable:
            ctx.rgba(*self.colour, self.opacity)
            ctx.arc(
                self.x,
                self.y,
                self.size,
                0,
                pi * 2,
                True,  # noqa: FBT003
            )
            ctx.fill()

    def fade(self):
        """Fade."""
        self.life_count -= 1
        if self.drawable:
            self.opacity -= self.fade_rate

    @property
    def expired(self):
        """Have we faded away?"""
        return self.opacity > 0 or self.life_count == 0
