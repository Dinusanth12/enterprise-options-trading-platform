"""
Database Models for Enterprise Options Trading Platform.

This module defines SQLAlchemy models for user management,
portfolio tracking, trading history, and risk metrics.
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
from typing import Optional, Dict, Any
import uuid

Base = declarative_base()

class User(Base):
    """User model for authentication and profile management."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    portfolios = relationship("Portfolio", back_populates="user")
    trades = relationship("Trade", back_populates="user")
    risk_metrics = relationship("RiskMetric", back_populates="user")
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"

class Portfolio(Base):
    """Portfolio model for tracking user portfolios."""
    __tablename__ = "portfolios"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    initial_balance = Column(Float, nullable=False, default=0.0)
    current_balance = Column(Float, nullable=False, default=0.0)
    total_pnl = Column(Float, default=0.0)
    total_pnl_percent = Column(Float, default=0.0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="portfolios")
    positions = relationship("Position", back_populates="portfolio")
    
    def __repr__(self):
        return f"<Portfolio(id={self.id}, name='{self.name}', balance={self.current_balance})>"

class Position(Base):
    """Position model for tracking individual positions."""
    __tablename__ = "positions"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"), nullable=False)
    symbol = Column(String(20), nullable=False)
    position_type = Column(String(10), nullable=False)  # 'stock', 'option', 'future'
    option_type = Column(String(10))  # 'call', 'put' for options
    strike_price = Column(Float)  # For options
    expiry_date = Column(DateTime)  # For options
    quantity = Column(Integer, nullable=False)
    average_price = Column(Float, nullable=False)
    current_price = Column(Float)
    market_value = Column(Float)
    unrealized_pnl = Column(Float, default=0.0)
    realized_pnl = Column(Float, default=0.0)
    
    # Greeks for options
    delta = Column(Float)
    gamma = Column(Float)
    vega = Column(Float)
    theta = Column(Float)
    rho = Column(Float)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="positions")
    
    def __repr__(self):
        return f"<Position(id={self.id}, symbol='{self.symbol}', quantity={self.quantity})>"

class Trade(Base):
    """Trade model for tracking all trading activity."""
    __tablename__ = "trades"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symbol = Column(String(20), nullable=False)
    trade_type = Column(String(10), nullable=False)  # 'buy', 'sell'
    position_type = Column(String(10), nullable=False)  # 'stock', 'option', 'future'
    option_type = Column(String(10))  # 'call', 'put' for options
    strike_price = Column(Float)  # For options
    expiry_date = Column(DateTime)  # For options
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    total_value = Column(Float, nullable=False)
    commission = Column(Float, default=0.0)
    trade_date = Column(DateTime(timezone=True), server_default=func.now())
    
    # Order details
    order_id = Column(String(50), unique=True, index=True)
    order_type = Column(String(20))  # 'market', 'limit', 'stop'
    order_status = Column(String(20))  # 'filled', 'cancelled', 'pending'
    
    # Relationships
    user = relationship("User", back_populates="trades")
    
    def __repr__(self):
        return f"<Trade(id={self.id}, symbol='{self.symbol}', type='{self.trade_type}', quantity={self.quantity})>"

class RiskMetric(Base):
    """Risk metrics model for tracking portfolio risk."""
    __tablename__ = "risk_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    metric_date = Column(DateTime(timezone=True), server_default=func.now())
    
    # Portfolio metrics
    total_value = Column(Float, nullable=False)
    total_pnl = Column(Float, default=0.0)
    total_pnl_percent = Column(Float, default=0.0)
    
    # Risk metrics
    var_95 = Column(Float)  # Value at Risk 95%
    var_99 = Column(Float)  # Value at Risk 99%
    expected_shortfall = Column(Float)
    sharpe_ratio = Column(Float)
    sortino_ratio = Column(Float)
    max_drawdown = Column(Float)
    volatility = Column(Float)
    beta = Column(Float)
    
    # Greeks (portfolio level)
    net_delta = Column(Float)
    net_gamma = Column(Float)
    net_vega = Column(Float)
    net_theta = Column(Float)
    net_rho = Column(Float)
    
    # Stress test results
    stress_test_results = Column(JSON)  # Store stress test scenarios
    
    # Relationships
    user = relationship("User", back_populates="risk_metrics")
    
    def __repr__(self):
        return f"<RiskMetric(id={self.id}, date={self.metric_date}, var_95={self.var_95})>"

class MarketData(Base):
    """Market data model for storing historical market data."""
    __tablename__ = "market_data"
    
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String(20), nullable=False, index=True)
    data_type = Column(String(20), nullable=False)  # 'price', 'volume', 'option_chain'
    timestamp = Column(DateTime(timezone=True), nullable=False, index=True)
    
    # Price data
    open_price = Column(Float)
    high_price = Column(Float)
    low_price = Column(Float)
    close_price = Column(Float)
    volume = Column(Integer)
    
    # Option chain data
    option_data = Column(JSON)  # Store option chain as JSON
    
    # Additional market data
    implied_volatility = Column(Float)
    historical_volatility = Column(Float)
    vix = Column(Float)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<MarketData(id={self.id}, symbol='{self.symbol}', timestamp={self.timestamp})>"

class ModelPerformance(Base):
    """Model performance tracking for ML models."""
    __tablename__ = "model_performance"
    
    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(100), nullable=False)
    model_type = Column(String(50), nullable=False)  # 'volatility', 'pricing', 'risk'
    version = Column(String(20), nullable=False)
    
    # Performance metrics
    mse = Column(Float)  # Mean Squared Error
    mae = Column(Float)  # Mean Absolute Error
    r_squared = Column(Float)
    accuracy = Column(Float)
    
    # Training details
    training_date = Column(DateTime(timezone=True), server_default=func.now())
    training_duration = Column(Float)  # Training time in seconds
    dataset_size = Column(Integer)
    
    # Model parameters
    parameters = Column(JSON)  # Store model hyperparameters
    
    # Model file path
    model_path = Column(String(255))
    
    is_active = Column(Boolean, default=True)
    
    def __repr__(self):
        return f"<ModelPerformance(id={self.id}, model='{self.model_name}', version='{self.version}')>"

class Alert(Base):
    """Alert model for risk and trading alerts."""
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    alert_type = Column(String(50), nullable=False)  # 'risk', 'price', 'technical'
    alert_level = Column(String(20), nullable=False)  # 'info', 'warning', 'critical'
    
    # Alert details
    title = Column(String(200), nullable=False)
    message = Column(Text, nullable=False)
    symbol = Column(String(20))
    
    # Alert conditions
    condition_type = Column(String(50))  # 'price_above', 'price_below', 'var_breach'
    condition_value = Column(Float)
    current_value = Column(Float)
    
    # Alert status
    is_active = Column(Boolean, default=True)
    is_acknowledged = Column(Boolean, default=False)
    acknowledged_at = Column(DateTime(timezone=True))
    acknowledged_by = Column(Integer, ForeignKey("users.id"))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Alert(id={self.id}, type='{self.alert_type}', level='{self.alert_level}')>"

class BacktestResult(Base):
    """Backtest results model for strategy testing."""
    __tablename__ = "backtest_results"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    strategy_name = Column(String(100), nullable=False)
    strategy_type = Column(String(50), nullable=False)  # 'options', 'equity', 'multi_asset'
    
    # Backtest parameters
    start_date = Column(DateTime(timezone=True), nullable=False)
    end_date = Column(DateTime(timezone=True), nullable=False)
    initial_capital = Column(Float, nullable=False)
    
    # Performance metrics
    total_return = Column(Float)
    annualized_return = Column(Float)
    sharpe_ratio = Column(Float)
    sortino_ratio = Column(Float)
    max_drawdown = Column(Float)
    volatility = Column(Float)
    beta = Column(Float)
    alpha = Column(Float)
    
    # Trade statistics
    total_trades = Column(Integer)
    winning_trades = Column(Integer)
    losing_trades = Column(Integer)
    win_rate = Column(Float)
    avg_win = Column(Float)
    avg_loss = Column(Float)
    profit_factor = Column(Float)
    
    # Strategy parameters
    parameters = Column(JSON)  # Store strategy parameters
    
    # Results data
    equity_curve = Column(JSON)  # Store equity curve data
    trade_history = Column(JSON)  # Store detailed trade history
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<BacktestResult(id={self.id}, strategy='{self.strategy_name}', return={self.total_return})>"

# Database configuration
def get_database_url() -> str:
    """Get database URL from environment variables."""
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        # Default to SQLite for development
        database_url = "sqlite:///./trading_platform.db"
    
    return database_url

def create_tables(engine):
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)

def drop_tables(engine):
    """Drop all database tables."""
    Base.metadata.drop_all(bind=engine)
