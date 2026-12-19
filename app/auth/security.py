"""
Security and Authentication Module for Enterprise Options Trading Platform.

This module provides JWT-based authentication, password hashing,
and security utilities for the trading platform.
"""

from datetime import datetime, timedelta
from typing import Optional, Union, Any
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Security configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT token security
security = HTTPBearer()

class SecurityManager:
    """Security manager for authentication and authorization."""
    
    def __init__(self):
        self.secret_key = SECRET_KEY
        self.algorithm = ALGORITHM
        self.access_token_expire_minutes = ACCESS_TOKEN_EXPIRE_MINUTES
        self.refresh_token_expire_days = REFRESH_TOKEN_EXPIRE_DAYS
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a password against its hash."""
        return pwd_context.verify(plain_password, hashed_password)
    
    def get_password_hash(self, password: str) -> str:
        """Generate password hash."""
        return pwd_context.hash(password)
    
    def create_access_token(self, data: dict, expires_delta: Optional[timedelta] = None) -> str:
        """Create JWT access token."""
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        
        to_encode.update({"exp": expire, "type": "access"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def create_refresh_token(self, data: dict, expires_delta: Optional[timedelta] = None) -> str:
        """Create JWT refresh token."""
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(days=self.refresh_token_expire_days)
        
        to_encode.update({"exp": expire, "type": "refresh"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def verify_token(self, token: str) -> dict:
        """Verify and decode JWT token."""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
    
    def get_current_user(self, token: str = Depends(security)) -> dict:
        """Get current user from token."""
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
        try:
            payload = self.verify_token(token.credentials)
            username: str = payload.get("sub")
            if username is None:
                raise credentials_exception
            return payload
        except JWTError:
            raise credentials_exception
    
    def get_current_active_user(self, token: str = Depends(security)) -> dict:
        """Get current active user from token."""
        payload = self.get_current_user(token)
        if not payload.get("is_active", True):
            raise HTTPException(status_code=400, detail="Inactive user")
        return payload

# Create security manager instance
security_manager = SecurityManager()

class UserAuth:
    """User authentication utilities."""
    
    @staticmethod
    def authenticate_user(db: Session, username: str, password: str) -> Optional[dict]:
        """Authenticate user with username and password."""
        from app.models.database import User
        
        user = db.query(User).filter(User.username == username).first()
        if not user:
            return None
        if not security_manager.verify_password(password, user.hashed_password):
            return None
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "is_active": user.is_active,
            "is_superuser": user.is_superuser
        }
    
    @staticmethod
    def create_user(db: Session, username: str, email: str, password: str, 
                   full_name: Optional[str] = None) -> dict:
        """Create new user."""
        from app.models.database import User
        
        # Check if user already exists
        existing_user = db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username or email already registered"
            )
        
        # Create new user
        hashed_password = security_manager.get_password_hash(password)
        db_user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
            full_name=full_name
        )
        
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        
        return {
            "id": db_user.id,
            "username": db_user.username,
            "email": db_user.email,
            "full_name": db_user.full_name,
            "is_active": db_user.is_active,
            "is_superuser": db_user.is_superuser
        }
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[dict]:
        """Get user by ID."""
        from app.models.database import User
        
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "is_active": user.is_active,
            "is_superuser": user.is_superuser
        }
    
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[dict]:
        """Get user by username."""
        from app.models.database import User
        
        user = db.query(User).filter(User.username == username).first()
        if not user:
            return None
        
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "is_active": user.is_active,
            "is_superuser": user.is_superuser
        }

class TokenManager:
    """Token management utilities."""
    
    @staticmethod
    def create_tokens(user_data: dict) -> dict:
        """Create access and refresh tokens for user."""
        access_token_expires = timedelta(minutes=security_manager.access_token_expire_minutes)
        refresh_token_expires = timedelta(days=security_manager.refresh_token_expire_days)
        
        access_token = security_manager.create_access_token(
            data={"sub": user_data["username"], "user_id": user_data["id"]},
            expires_delta=access_token_expires
        )
        
        refresh_token = security_manager.create_refresh_token(
            data={"sub": user_data["username"], "user_id": user_data["id"]},
            expires_delta=refresh_token_expires
        )
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": security_manager.access_token_expire_minutes * 60
        }
    
    @staticmethod
    def refresh_access_token(refresh_token: str) -> dict:
        """Refresh access token using refresh token."""
        try:
            payload = security_manager.verify_token(refresh_token)
            if payload.get("type") != "refresh":
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token type"
                )
            
            username = payload.get("sub")
            user_id = payload.get("user_id")
            
            if username is None or user_id is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token"
                )
            
            access_token_expires = timedelta(minutes=security_manager.access_token_expire_minutes)
            access_token = security_manager.create_access_token(
                data={"sub": username, "user_id": user_id},
                expires_delta=access_token_expires
            )
            
            return {
                "access_token": access_token,
                "token_type": "bearer",
                "expires_in": security_manager.access_token_expire_minutes * 60
            }
            
        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )

class SecurityUtils:
    """Security utility functions."""
    
    @staticmethod
    def validate_password_strength(password: str) -> bool:
        """Validate password strength."""
        if len(password) < 8:
            return False
        
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
        
        return has_upper and has_lower and has_digit and has_special
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format."""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def generate_secure_password() -> str:
        """Generate a secure random password."""
        import secrets
        import string
        
        # One character from each class validate_password_strength requires, then fill and
        # shuffle. Drawing all 12 from the pooled alphabet failed its own check about 1 time in 6.
        classes = [string.ascii_uppercase, string.ascii_lowercase, string.digits, "!@#$%^&*"]
        chars = [secrets.choice(c) for c in classes]
        alphabet = "".join(classes)
        chars += [secrets.choice(alphabet) for _ in range(12 - len(chars))]
        secrets.SystemRandom().shuffle(chars)
        return "".join(chars)
    
    @staticmethod
    def rate_limit_check(user_id: int, action: str, limit: int = 100) -> bool:
        """Check rate limiting for user actions."""
        # This would typically use Redis or similar for rate limiting
        # For now, return True (no rate limiting)
        return True

# Dependency functions for FastAPI
def get_current_user(token: str = Depends(security)) -> dict:
    """Get current user from token."""
    return security_manager.get_current_user(token)

def get_current_active_user(token: str = Depends(security)) -> dict:
    """Get current active user from token."""
    return security_manager.get_current_active_user(token)

def require_superuser(current_user: dict = Depends(get_current_active_user)) -> dict:
    """Require superuser privileges."""
    if not current_user.get("is_superuser", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Superuser privileges required"
        )
    return current_user
