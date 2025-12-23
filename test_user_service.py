import pytest
from unittest.mock import Mock
from datetime import datetime

from services.user_service import UserService
from schemas.user_schema import UserCreate, UserUpdate
from models.user import User


class TestUserService:
    @pytest.fixture
    def user_service(self):
        mock_db = Mock()
        return UserService(mock_db)

    @pytest.fixture
    def sample_user(self):
        user = User(
            email="test@cinema.com",
            password="hashedpassword123",
            first_name="Test",
            last_name="User"
        )
        user.id = 1
        user.created_at = datetime.now()
        return user

    def test_find_all_should_return_all_users(self, user_service, sample_user):
        expected_users = [sample_user]
        user_service.user_repository.find_all = Mock(return_value=expected_users)
        actual_users = user_service.find_all()

        assert len(actual_users) == 1
        assert actual_users[0].email == "test@cinema.com"
        user_service.user_repository.find_all.assert_called_once()

    def test_find_by_id_when_user_exists_should_return_user(self, user_service, sample_user):
        user_service.user_repository.find_by_id = Mock(return_value=sample_user)
        result = user_service.find_by_id(1)
        assert result is not None
        assert result.email == "test@cinema.com"
        user_service.user_repository.find_by_id.assert_called_once_with(1)

    def test_save_should_return_saved_user(self, user_service, sample_user):
        user_create = UserCreate(
            email="test@cinema.com",
            password="password123",
            first_name="Test",
            last_name="User"
        )

        user_service.user_repository.save = Mock(return_value=sample_user)
        result = user_service.save(user_create)
        assert result.email == "test@cinema.com"
        user_service.user_repository.save.assert_called_once()

    def test_find_by_email_when_user_exists_should_return_user(self, user_service, sample_user):
        user_service.user_repository.find_by_email = Mock(return_value=sample_user)
        result = user_service.find_by_email("test@cinema.com")
        assert result is not None
        assert result.email == "test@cinema.com"
        user_service.user_repository.find_by_email.assert_called_once_with("test@cinema.com")

    def test_exists_by_email_when_user_exists_should_return_true(self, user_service):
        user_service.user_repository.exists_by_email = Mock(return_value=True)
        result = user_service.exists_by_email("test@cinema.com")
        assert result is True
        user_service.user_repository.exists_by_email.assert_called_once_with("test@cinema.com")

    def test_delete_by_id_should_call_repository(self, user_service):
        user_service.user_repository.delete_by_id = Mock(return_value=True)
        result = user_service.delete_by_id(1)
        assert result is True
        user_service.user_repository.delete_by_id.assert_called_once_with(1)

    def test_update_should_return_updated_user(self, user_service, sample_user):
        user_update = UserUpdate(first_name="Updated", last_name="Name")
        updated_user = sample_user
        updated_user.first_name = "Updated"
        updated_user.last_name = "Name"

        user_service.user_repository.update = Mock(return_value=updated_user)
        result = user_service.update(1, user_update)
        assert result.first_name == "Updated"
        assert result.last_name == "Name"
        user_service.user_repository.update.assert_called_once()

    def test_search_by_name_should_return_matching_users(self, user_service, sample_user):
        expected_users = [sample_user]
        user_service.user_repository.search_by_name = Mock(return_value=expected_users)
        result = user_service.search_by_name("Test")
        assert len(result) == 1
        assert result[0].first_name == "Test"
        user_service.user_repository.search_by_name.assert_called_once_with("Test")

    def test_find_users_with_active_rentals(self, user_service, sample_user):
        expected_users = [sample_user]
        user_service.user_repository.find_users_with_active_rentals = Mock(return_value=expected_users)
        result = user_service.find_users_with_active_rentals()
        assert len(result) == 1
        assert result[0].email == "test@cinema.com"
        user_service.user_repository.find_users_with_active_rentals.assert_called_once()

    def test_create_user_with_hashed_password(self, user_service, sample_user):
        user_create = UserCreate(
            email="test@cinema.com",
            password="plainpassword123",
            first_name="Test",
            last_name="User"
        )

        mock_auth_service = Mock()
        mock_auth_service.get_password_hash = Mock(return_value="hashed_password_123")
        user_service.user_repository.save = Mock(return_value=sample_user)

        # Монкируем импорт AuthService
        import sys
        original_import = __builtins__.__import__

        def mock_import(name, *args, **kwargs):
            if name == 'services.auth_service':
                mock_module = Mock()
                mock_module.AuthService = Mock(return_value=mock_auth_service)
                return mock_module
            return original_import(name, *args, **kwargs)

        __builtins__.__import__ = mock_import
        try:
            result = user_service.create_user_with_hashed_password(user_create)
            assert result.email == "test@cinema.com"
            mock_auth_service.get_password_hash.assert_called_once_with("plainpassword123")
            user_service.user_repository.save.assert_called_once()
        finally:
            __builtins__.__import__ = original_import