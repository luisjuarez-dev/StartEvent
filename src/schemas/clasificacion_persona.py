"""Modelo para representar la clasificación de una persona académica.

Note:
    Este modelo define la estructura de la tabla `clasificacion_persona`
    en la base de datos, incluyendo sus columnas y relaciones
    con otros modelos.

"""

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.enums import SubtipoPersona, TipoPersona
from src.inicializacion.extenciones import db


class ClasificacionPersona(db.Model):
    """Schema que distingue entre todos los tipos de personas almacenadas.

    Cada persona académica puede tener múltiples clasificaciones, y cada
    clasificación pertenece a una única persona académica. La relación
    es de uno a muchos (``PersonaAcademica`` → ``ClasificacionPersona``)
    con borrado en cascada: al eliminar una persona académica,
    sus clasificaciones se eliminan automáticamente.

    Attributes:
        id_clasificacion_persona (int): Clave primaria.
        id_persona_academica (int): FK de la persona académica asociada
        tipo_persona (TipoPersona): Clasificación general del tipo de persona
            académica
        subtipo_persona (SubtipoPersona): Tipo específico de persona académica

        persona_academica (PersonaAcademica): Persona académica asociada

    """

    __tablename__ = "clasificacion_persona"

    id_clasificacion_persona: Mapped[int] = mapped_column(primary_key=True)
    id_persona_academica: Mapped[int] = mapped_column(
        ForeignKey(
            "persona_academica.id_persona_academica", ondelete="CASCADE"
        )
    )
    tipo_persona: Mapped[TipoPersona]
    subtipo_persona: Mapped[SubtipoPersona]

    # Relaciones
    persona_academica: Mapped["PersonaAcademica"] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="clasificaciones_persona"
    )
