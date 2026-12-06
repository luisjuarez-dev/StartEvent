"""Modelo para representar espacios físicos.

Note:
    Este modelo define la estructura de la tabla `espacio`
    en la base de datos, incluyendo sus columnas y relaciones
    con otros modelos.

"""

from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.inicializacion.extenciones import db


class Espacio(db.Model):
    """Schema de un espacio físico dentro de un plantel.

    Cada espacio pertenece a un único plantel y puede estar asociado
    a múltiples fechas y horarios de actividad. La  relacion es de
    uno a muchos (``Espacio`` → ``FechaEspacio`` y
    ``Espacio`` → ``HorarioActividad``) con borrado en cascada:
    al eliminar un espacio, sus fechas y horarios asociados
    se eliminan automáticamente.

    Attributes:
        id_espacio (int): Clave primaria.
        id_plantel (str): FK del plantel donde está el espacio
        ubicacion (str): Nombre del espacio o ubicación descriptiva y breve de
            donde se encuentra (máx. 50 caracteres).
        es_principal (bool): Indica si el espacio forma parte de la agenda de
            actividades principal del plantel

        plantel (Plantel): Plantel al que pertenece el espacio.
        fechas_espacio (list[FechaEspacio]): Fechas de disponibilidad del
            espacio.
        horarios_actividad (list[HorarioActividad]): Horarios de actividades
            programadas dentro del espacio.

    """

    __tablename__ = "espacio"

    id_espacio: Mapped[int] = mapped_column(primary_key=True)
    id_plantel: Mapped[str] = mapped_column(
        ForeignKey("plantel.abreviatura", ondelete="CASCADE")
    )
    ubicacion: Mapped[str] = mapped_column(String(50))
    es_principal: Mapped[bool] = mapped_column(Boolean)

    # Relaciones
    plantel: Mapped["Plantel"] = relationship(back_populates="espacios")  # pyright: ignore[reportUndefinedVariable]
    fechas_espacio: Mapped[list["FechaEspacio"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="espacio",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    horarios_actividad: Mapped[list["HorarioActividad"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="espacio",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
