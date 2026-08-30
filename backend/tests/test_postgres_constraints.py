"""Verify relational constraints against the configured PostgreSQL test database."""

import datetime
from uuid import uuid4

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.account import Account, Profile, Subscription, SubscriptionStatus, SubscriptionTier


async def test_account_email_is_unique_and_required_in_postgres(session_factory) -> None:
    """Ensure PostgreSQL enforces the account email uniqueness and required fields.

    Args:
        session_factory: Factory connected to the configured PostgreSQL test database.
    """
    async with session_factory() as session:
        session.add(Account(email="unique@example.com", password_hash="one"))
        await session.commit()
        session.add(Account(email="unique@example.com", password_hash="two"))
        with pytest.raises(IntegrityError):
            await session.commit()
        await session.rollback()
        session.add(Account(email=None, password_hash="missing-email"))  # type: ignore[arg-type]
        with pytest.raises(IntegrityError):
            await session.commit()
        await session.rollback()


async def test_account_delete_cascades_profiles_and_subscriptions_in_postgres(session_factory) -> None:
    """Ensure account deletion removes the dependent LLD profile and subscription rows.

    Args:
        session_factory: Factory connected to the configured PostgreSQL test database.
    """
    account_id = uuid4()
    async with session_factory() as session:
        account = Account(account_id=account_id, email="cascade@example.com", password_hash="test")
        account.profiles.append(Profile(profile_name="Cascade", avatar_url="https://example.com/avatar.png"))
        account.subscriptions.append(
            Subscription(
                tier=SubscriptionTier.STANDARD,
                status=SubscriptionStatus.ACTIVE,
                current_period_start=datetime.datetime.now(datetime.UTC),
                current_period_end=datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=1),
                max_concurrent_streams=2,
                max_resolution="1080p",
            )
        )
        session.add(account)
        await session.commit()
        profile_id = account.profiles[0].profile_id
        subscription_id = account.subscriptions[0].subscription_id
        await session.delete(account)
        await session.commit()
        assert await session.get(Profile, profile_id) is None
        assert await session.get(Subscription, subscription_id) is None
