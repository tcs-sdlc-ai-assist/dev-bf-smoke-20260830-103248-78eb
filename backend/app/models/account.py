"""Define account, subscription, and profile persistence models."""

import datetime
import enum
import uuid

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class SubscriptionTier(str, enum.Enum):
    """Enumerate account subscription tiers."""

    BASIC = "BASIC"
    STANDARD = "STANDARD"
    PREMIUM = "PREMIUM"


class SubscriptionStatus(str, enum.Enum):
    """Enumerate subscription entitlement states."""

    ACTIVE = "ACTIVE"
    PAST_DUE = "PAST_DUE"
    CANCELED = "CANCELED"
    INCOMPLETE = "INCOMPLETE"


class Account(Base):
    """Persist a streaming account that owns profiles and subscriptions."""

    __tablename__ = "accounts"

    account_id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    phone_number: Mapped[str | None] = mapped_column(String(32), nullable=True)
    is_email_verified: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.datetime.now(datetime.UTC), nullable=False)
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.datetime.now(datetime.UTC), onupdate=lambda: datetime.datetime.now(datetime.UTC), nullable=False)
    subscriptions: Mapped[list["Subscription"]] = relationship(back_populates="account", lazy="selectin", cascade="all, delete-orphan")
    profiles: Mapped[list["Profile"]] = relationship(back_populates="account", lazy="selectin", cascade="all, delete-orphan")


class Subscription(Base):
    """Persist a subscription entitlement and concurrent-stream allowance."""

    __tablename__ = "subscriptions"

    subscription_id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("accounts.account_id", ondelete="CASCADE"), nullable=False, index=True)
    tier: Mapped[SubscriptionTier] = mapped_column(Enum(SubscriptionTier), default=SubscriptionTier.STANDARD, nullable=False)
    status: Mapped[SubscriptionStatus] = mapped_column(Enum(SubscriptionStatus), default=SubscriptionStatus.ACTIVE, nullable=False)
    current_period_start: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    current_period_end: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    max_concurrent_streams: Mapped[int] = mapped_column(Integer, default=2, nullable=False)
    max_resolution: Mapped[str] = mapped_column(String(8), default="1080p", nullable=False)
    account: Mapped[Account] = relationship(back_populates="subscriptions", lazy="selectin")


class Profile(Base):
    """Persist an account-scoped playback profile and maturity ceiling."""

    __tablename__ = "profiles"

    profile_id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("accounts.account_id", ondelete="CASCADE"), nullable=False, index=True)
    profile_name: Mapped[str] = mapped_column(String(64), nullable=False)
    avatar_url: Mapped[str] = mapped_column(String, nullable=False)
    is_kids_profile: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    maturity_rating_ceiling: Mapped[str] = mapped_column(String(16), default="TV-MA", nullable=False)
    pin_hash: Mapped[str | None] = mapped_column(String(60), nullable=True)
    language_preference: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    account: Mapped[Account] = relationship(back_populates="profiles", lazy="selectin")
