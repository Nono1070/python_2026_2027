from django.db import models
from .representation import Representation
from .reservation import Reservation
from .price import Price


class RepresentationReservation(models.Model):
    representation = models.ForeignKey(
        Representation,
        on_delete=models.RESTRICT,
        null=False,
        related_name='representationReservations',
    )
    reservation = models.ForeignKey(
        Reservation,
        on_delete=models.CASCADE,
        null=False,
        related_name='representationReservations',
    )
    price = models.ForeignKey(
        Price,
        on_delete=models.RESTRICT,
        null=False,
        related_name='representationReservations',
    )
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.price.type} - {self.representation}"

    class Meta:
        db_table = "representation_reservation"
        unique_together = ("representation", "reservation", "price")