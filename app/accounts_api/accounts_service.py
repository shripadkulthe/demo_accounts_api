from typing import List, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    id: int
    email: str
    password: str
    created_at: datetime


class AccountsService:
    def __init__(self):
        self.users: List[User] = []
        self._id_counter = 1

    def register(self, email: str, password: str) -> Optional[User]:
        # check if user exists
        if any(user.email == email for user in self.users):
            return None

        user = User(
            id=self._id_counter,
            email=email,
            password=password,  # plain text for now
            created_at=datetime.utcnow(),
        )

        self._id_counter += 1
        self.users.append(user)

        return user

    def login(self, email: str, password: str) -> Optional[User]:
        user = next((u for u in self.users if u.email == email), None)

        if not user:
            return None

        if user.password != password:
            return None

        return user


accounts_service = AccountsService()