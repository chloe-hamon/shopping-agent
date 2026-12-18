"""Contrat partagé entre la partie Data & Web (A) et Agent & Produit (B).
Toute modification se décide à deux."""
from pydantic import BaseModel, Field


class UserCriteria(BaseModel):
    product: str = Field(description="Type de produit, ex. 'casque Bluetooth'")
    budget_max: float = Field(gt=0, description="Budget maximum en euros")
    must_have: list[str] = Field(default_factory=list, description="Ex. ['ANC', 'USB-C']")
    priorities: dict[str, float] = Field(
        default_factory=dict,
        description="Poids des critères, ex. {'son': 0.4, 'autonomie': 0.3, 'prix': 0.3}",
    )


class Product(BaseModel):
    name: str
    price: float | None = None  # None si le prix est introuvable
    url: str
    source: str = Field(description="Site d'origine, ex. 'fnac'")
    specs: dict[str, str] = Field(default_factory=dict)


class ReviewSummary(BaseModel):
    product_name: str
    rating: float | None = Field(default=None, ge=0, le=5)
    pros: list[str] = Field(default_factory=list)
    cons: list[str] = Field(default_factory=list)
    sources: list[str] = Field(default_factory=list)