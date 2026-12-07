from typing import Self

from pydantic import BaseModel, model_validator


class Subject(BaseModel):
    code: str
    name: str
    credits: int
    semester: int | None = None
    obligatoria: bool = True
    elective_bank: str | None = None
    prerequisites: list[str] = []
    corequisites: list[str] = []
    cursada: bool = False
    nota: float | None = None
    cursando: bool = False
    status: str = "locked"
    # Código de la otra forma de esta materia en el mismo pensum (Cursum trae
    # LECTOESCRITURA y ESPAÑOL ACADÉMICO juntas): con cursar una basta.
    equivalent_to: str | None = None


class EnrolledOutsidePensum(BaseModel):
    """Materia matriculada que no está en el pensum de la versión elegida."""

    code: str
    name: str | None


class ElectiveBank(BaseModel):
    name: str
    # None cuando el pensum oficial no dio el mínimo del banco para esta versión.
    credits_required: int | None
    credits_approved: int
    subject_codes: list[str]
    # Con aprobadas: llegó al mínimo, o completó otro banco de su grupo de énfasis.
    # None cuando no hay mínimo oficial para decidir.
    satisfied: bool | None = None


class AcademicRecord(BaseModel):
    student_name: str
    program_name: str
    program_code: str
    pensum_version: int
    version_actual: int
    enrolled_version: int | None = None  # versión asignada al estudiante
    versiones: list[int]
    total_credits: int
    completed_credits: int  # todos los créditos aprobados (puede superar total_credits)
    progress_credits: (
        int  # créditos que cuentan para el grado (electivas topadas), <= total_credits
    )
    in_progress_credits: int
    graduated: bool = False  # True si ya cumplió todos los créditos del grado
    subjects: list[Subject]
    elective_banks: list[ElectiveBank] = []
    # Matriculadas que el pensum no trae: otra versión, otro programa o fuera del catálogo.
    enrolled_outside_pensum: list[EnrolledOutsidePensum] = []

    @model_validator(mode="after")
    def _avance_dentro_del_total(self) -> Self:
        # El total es el del pensum (catálogo). Nada puede mostrar más avance que eso.
        if self.progress_credits > self.total_credits:
            raise ValueError("progress_credits no puede superar total_credits")
        return self
