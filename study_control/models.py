from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Session:
    id: int
    topic: str
    minutes: int
    session_date: str


@dataclass(frozen=True)
class Goal:
    id: int
    title: str
    target_minutes: int
    due_date: Optional[str]
    created_at: str


@dataclass(frozen=True)
class Topic:
    id: int
    name: str
    notes: Optional[str]


@dataclass(frozen=True)
class Book:
    id: int
    title: str
    author: Optional[str]
    status: str
    pages_total: Optional[int]
    pages_read: Optional[int]
    topic: Optional[str]
