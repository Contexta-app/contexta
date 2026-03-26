import enum

from pgvector.sqlalchemy import Vector
from sqlalchemy import DECIMAL, Column, DateTime, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class RoleEnum(str, enum.Enum):
    ADMIN = "Admin"
    EDITOR = "Editor"
    READER = "Reader"


class Tier(Base):
    __tablename__ = "tiers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    description = Column(String)
    documents_limit = Column(Integer)
    storage_limit_mb = Column(Integer)
    price = Column(DECIMAL(10, 2))


class Organization(Base):
    __tablename__ = "organizations"
    id = Column(Integer, primary_key=True, index=True)
    clerk_organization_id = Column(String, unique=True, index=True)
    name = Column(String)
    tier_id = Column(Integer, ForeignKey("tiers.id"))
    subscription_status = Column(String)


class User(Base):
    __tablename__ = "users"
    clerk_user_id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)


class Workspace(Base):
    __tablename__ = "workspaces"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    organization_id = Column(Integer, ForeignKey("organizations.id"))


class WorkspaceMember(Base):
    __tablename__ = "workspace_members"
    workspace_id = Column(Integer, ForeignKey("workspaces.id"))
    user_id = Column(String, ForeignKey("users.clerk_user_id"))
    role = Column(Enum(RoleEnum))


class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    workspace_id = Column(Integer, ForeignKey("workspaces.id"))
    organization_id = Column(Integer, ForeignKey("organizations.id"))
    filename = Column(String)
    storage_url = Column(String)
    size_mb = Column(DECIMAL(10, 2))
    status = Column(String)
    chunks = relationship("DocumentChunk", cascade="all, delete-orphan", back_populates="document")


class DocumentChunk(Base):
    __tablename__ = "document_chunks"
    id = Column(Integer, primary_key=True)
    document_id = Column(Integer, ForeignKey("documents.id"))
    content = Column(Text)
    embedding = Column(Vector(1536))
    document = relationship("Document", back_populates="chunks")


class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.clerk_user_id"))
    creation_date = Column(DateTime(timezone=True), default=func.now())
    title = Column(String)


class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, ForeignKey("sessions.id"))
    timestamp = Column(DateTime(timezone=True), default=func.now())
    sender_role = Column(String)  # User or model (AI)
    content = Column(String)
