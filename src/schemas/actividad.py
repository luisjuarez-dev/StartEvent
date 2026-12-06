"""Modelo que representa una actividad académica dentro de un evento.

Note:
    Este modelo define la estructura de la tabla `actividad`
    en la base de datos, incluyendo sus columnas y relaciones
    con otros modelos.

"""

from sqlalchemy import ForeignKey, SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.enums import CarrerasUACM, EstadoActividad, TipoActividad
from src.inicializacion.extenciones import db


class Actividad(db.Model):
    """Schema de una actividad académica dentro de un evento.

    Cada actividad está asociada a un evento académico y puede tener
    múltiples agendas, documentos, participantes y otros elementos
    relacionados. La relación es de uno a muchos
    (``EventoAcademico`` → ``Actividad``) con borrado en cascada:
    al eliminar un evento, sus actividades se eliminan automáticamente.

    Attributes:
        id_actividad (int): Clave primaria.
        id_evento_academico (int):FK al evento académico al que pertenece la
            actividad
        tipo_actividad (TipoActividad): La clasificación del tipo de actividad
            impartida
        titulo (str): Título de la actividad.
        descripcion (str): Descripción de la actividad.
        carrera_asociada (CarrerasUACM | None): Carrera de la UACM con la que
            se relaciona principalmente la actividad
        estado_actividad (EstadoActividad): Especifica el paso específico de
            todo el ciclo de vida de la actividad en el que se encuentra
        numero_dias (int): Número de días que se imparte la actividad
        link_reunion (str | None):  Link de la reunión para las actividades con
            llamadas virtuales
        token (str): Un identificador único y público de la actividad para ser
            enviado en enlaces por correo.
        cupo_maximo (int | None): La capacidad máxima de personas que pueden
            asistir a esta actividad. Si la tiene
        referencias (str | None): Las referencias bibliográficas de las cuale
            se sacó la información de la que trata la ponencia.

        evento_academico (EventoAcademico): Evento propietario de la actividad.
        agendas (list[Agenda]): Agendas en las que se encuentra la actividad
        actividades_compartidas (list[ActividadCompartida]): registros de las
            veces que se ha compartido la actividad
        asistencias (list[Asistencia]): Asistencias asociadas a la actividad.
        horarios_actividad (list[HorarioActividad]): Horarios asociados
            a la actividad.
        documentos_evento (list[DocumentoEvento]): Documentos asociados
            a la actividad.
        participantes (list[Participante]):
            Participantes asociados a la actividad.
        fechas_preferenciales (list[FechaPreferencial]): Fechas
            preferenciales asociadas a la actividad.
        palabras_clave_actividad (list[PalabraClaveActividad]): Palabras
            clave asociadas a la actividad.

    """

    __tablename__ = "actividad"

    id_actividad: Mapped[int] = mapped_column(primary_key=True)
    id_evento_academico: Mapped[int] = mapped_column(
        ForeignKey("evento_academico.id_evento_academico", ondelete="CASCADE")
    )
    tipo_actividad: Mapped[TipoActividad]
    titulo: Mapped[str] = mapped_column(String(200))
    descripcion: Mapped[str] = mapped_column(String(1500))
    carrera_asociada: Mapped[CarrerasUACM | None]
    estado_actividad: Mapped[EstadoActividad]
    numero_dias: Mapped[int] = mapped_column(SmallInteger)
    link_reunion: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )
    token: Mapped[str] = mapped_column(String(64), nullable=True)
    cupo_maximo: Mapped[int | None] = mapped_column(
        SmallInteger, nullable=True
    )
    referencias: Mapped[str | None] = mapped_column(
        String(5000), nullable=True
    )

    # Relaciones
    evento_academico: Mapped["EventoAcademico"] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividades"
    )
    agendas: Mapped[list["Agenda"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividad",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    actividades_compartidas: Mapped[list["ActividadCompartida"]] = (  # pyright: ignore[reportUndefinedVariable]
        relationship(
            back_populates="actividad",
            cascade="all, delete-orphan",
            passive_deletes=True,
        )
    )
    asistencias: Mapped[list["Asistencia"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividad",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    horarios_actividad: Mapped[list["HorarioActividad"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividad",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    documentos_evento: Mapped[list["DocumentoEvento"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividad",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    participantes: Mapped[list["Participante"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividad",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    fechas_preferenciales: Mapped[list["FechaPreferencial"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="actividad",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    palabras_clave_actividad: Mapped[list["PalabraClaveActividad"]] = (  # pyright: ignore[reportUndefinedVariable]
        relationship(
            back_populates="actividad",
            cascade="all, delete-orphan",
            passive_deletes=True,
        )
    )
