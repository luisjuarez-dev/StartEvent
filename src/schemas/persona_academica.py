"""Modelo de datos para la tabla persona_academica.

Note:
    Este modelo define la estructura de la tabla `persona_academica`
    en la base de datos, incluyendo sus columnas y relaciones
    con otros modelos.

"""

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.enums import EstadoActivo, NivelEstudios
from src.inicializacion.extenciones import db


class PersonaAcademica(db.Model):
    """Schema de una persona académica relacionada con los eventos.

    Cada persona académica puede tener múltiples relaciones con otros modelos,
    como teléfonos, autoridades, comités de eventos, documentos de eventos,
    actividades compartidas, asistencias, automóviles, clasificaciones
    de persona, códigos de contraseña y participantes. La relación es
    de uno a muchos con borrado en cascada: al eliminar una persona
    académica, sus relaciones se eliminan automáticamente.

    Attributes:
        id_persona_academica (int): Clave primaria.
        nombres (str): Nombre o nombres de la persona (máx. 50 caracteres).
        apellido_paterno (str): Primer apellido de la persona (máx. 50
            caracteres).
        apellido_materno (str | None): Segundo apellido de la persona (máx. 50
            caracteres).
        correo_contacto (str | None): Correo para contactar a la persona.
            Tambien para iniciar sesión (solo usuarios) (máx. 255 caracteres).
        estado_activo (EstadoActivo | None): Describe el estado de actividad
            de la persona académica
        contrasenia (str | None): Resultado del hash de la contraseña de los
            usuarios (máx. 64 caracteres).
        sal (str | None): Sal para hashear la contraseña (máx. 64 caracteres)
        es_administrador (bool | None): Indica si el usuario es administrador
        cubiculo (str | None): Cubículo dentro del plantel de la UACM del
            usuario
        ruta_foto_perfil (str): Ruta del directorio donde se almacena la foto
            de perfil del usuario (máx. 200 caracteres)
        nivel_estudios (NivelEstudios | None): Nivel de estudios máximos de la
            persona académica

        telefonos_persona (list[TelefonoPersona]): Lista de teléfonos
            asociados a la persona académica.
        autoridades (list[Autoridad]): Lista de autoridades asociadas
            a la persona académica.
        comites_evento (list[ComiteEvento]): Lista de comités de
            eventos asociados a la persona académica.
        documentos_evento (list[DocumentoEvento]): Lista de documentos
            de eventos asociados a la persona académica.
        actividades_compartidas_remitente (list[ActividadCompartida]):
            Lista de actividades compartidas donde la persona académica
            es remitente.
        actividades_compartidas_destinatario (list[ActividadCompartida]):
            Lista de actividades compartidas donde la persona académica
            es destinatario.
        asistencias (list[Asistencia]): Lista de asistencias asociadas
            a la persona académica.
        automovil (Automovil): Automóvil asociado a la persona académica.
        clasificaciones_persona (list[ClasificacionPersona]): Lista
            de clasificaciones de persona asociadas a la persona académica.
        codigos_contrasenia (list[CodigoContrasenia]): Lista de códigos
            de contraseña asociados a la persona académica.
        participantes (list[Participante]): Lista de participantes
            asociados a la persona académica.
        biografias_ponente (list[BiografiaPonente]): Lista de biografías
            de ponentes asociadas a la persona académica.

    """

    __tablename__ = "persona_academica"

    id_persona_academica: Mapped[int] = mapped_column(primary_key=True)
    nombres: Mapped[str] = mapped_column(String(50))
    apellido_paterno: Mapped[str] = mapped_column(String(50))
    apellido_materno: Mapped[str | None] = mapped_column(
        String(50), nullable=True
    )
    correo_contacto: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )
    estado_activo: Mapped[EstadoActivo | None]
    contrasenia: Mapped[str | None] = mapped_column(
        String(64), nullable=True
    )
    sal: Mapped[str | None] = mapped_column(
        String(64), nullable=True
    )
    es_administrador: Mapped[bool | None] = mapped_column(
        Boolean, nullable=True
    )
    cubiculo: Mapped[str | None] = mapped_column(String(10), nullable=True)
    ruta_foto_perfil: Mapped[str] = mapped_column(String(200), nullable=True)
    nivel_estudios: Mapped[NivelEstudios | None]

    # Relaciones
    telefonos_persona: Mapped[list["TelefonoPersona"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    autoridades: Mapped[list["Autoridad"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    comites_evento: Mapped[list["ComiteEvento"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    documentos_evento: Mapped[list["DocumentoEvento"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    actividades_compartidas_remitente: Mapped[list["ActividadCompartida"]] = (  # pyright: ignore[reportUndefinedVariable]
        relationship(
            foreign_keys="ActividadCompartida.id_remitente",
            back_populates="remitente",
            cascade="all, delete-orphan",
            passive_deletes=True,
        )
    )
    actividades_compartidas_destinatario: Mapped[
        list["ActividadCompartida"]  # pyright: ignore[reportUndefinedVariable]
    ] = relationship(
        foreign_keys="ActividadCompartida.id_destinatario",
        back_populates="destinatario",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    asistencias: Mapped[list["Asistencia"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    automovil: Mapped["Automovil"] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica"
    )
    clasificaciones_persona: Mapped[list["ClasificacionPersona"]] = (  # pyright: ignore[reportUndefinedVariable]
        relationship(
            back_populates="persona_academica",
            cascade="all, delete-orphan",
            passive_deletes=True,
        )
    )
    codigos_contrasenia: Mapped[list["CodigoContrasenia"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    participantes: Mapped[list["Participante"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    biografias_ponente: Mapped[list["BiografiaPonente"]] = relationship(  # pyright: ignore[reportUndefinedVariable]
        back_populates="persona_academica",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
