import datetime
from sqlalchemy import String, Boolean, Text, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from eralchemy2 import render_er

# Base declarativa de SQLAlchemy 2.0
class Base(DeclarativeBase):
    pass

# Modelos

class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(200), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False, default=True)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, default=datetime.datetime.utcnow, nullable=False
    )

    # relaciones
    favorite_planets: Mapped[list["FavoritePlanet"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    favorite_characters: Mapped[list["FavoriteCharacter"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class Planet(Base):
    __tablename__ = "planet"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    climate: Mapped[str | None] = mapped_column(String(120))
    terrain: Mapped[str | None] = mapped_column(String(120))
    population: Mapped[str | None] = mapped_column(String(50))  # puede ser "unknown"

    favorited_by: Mapped[list["FavoritePlanet"]] = relationship(
        back_populates="planet", cascade="all, delete-orphan"
    )


class Character(Base):
    __tablename__ = "character"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    gender: Mapped[str | None] = mapped_column(String(20))
    birth_year: Mapped[str | None] = mapped_column(String(20))  # ej: "19BBY"
    height: Mapped[str | None] = mapped_column(String(10))

    favorited_by: Mapped[list["FavoriteCharacter"]] = relationship(
        back_populates="character", cascade="all, delete-orphan"
    )


class FavoritePlanet(Base):
    __tablename__ = "favorite_planet"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False, index=True)
    planet_id: Mapped[int] = mapped_column(ForeignKey("planet.id"), nullable=False, index=True)

    user: Mapped["User"] = relationship(back_populates="favorite_planets")
    planet: Mapped["Planet"] = relationship(back_populates="favorited_by")

    __table_args__ = (
        UniqueConstraint("user_id", "planet_id", name="uq_user_planet_fav"),
    )


class FavoriteCharacter(Base):
    __tablename__ = "favorite_character"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False, index=True)
    character_id: Mapped[int] = mapped_column(ForeignKey("character.id"), nullable=False, index=True)

    user: Mapped["User"] = relationship(back_populates="favorite_characters")
    character: Mapped["Character"] = relationship(back_populates="favorited_by")

    __table_args__ = (
        UniqueConstraint("user_id", "character_id", name="uq_user_character_fav"),
    )


# Generación del diagrama
if __name__ == "__main__":
    render_er(Base, "diagram.png")
    print("✅ Diagrama generado: diagram.png")