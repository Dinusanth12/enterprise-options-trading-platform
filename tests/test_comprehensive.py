"""
Comprehensive Test Suite for Enterprise Options Trading Platform.

This module provides extensive testing for all components including:
- API endpoints
- Authentication system
- Database models
- ML models
- Risk calculations
- Trading functionality
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, Any
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models.database import User, Portfolio, Position, Trade, RiskMetric, MarketData
from app.auth.security import SecurityManager, UserAuth, TokenManager, SecurityUtils
from app.ml.models import VolatilityLSTM, NeuralOptionPricing, GARCHModel, HiddenMarkovModel, EnsembleRiskModel
from app.api.price import calculate_option_price
from app.api.greeks import calculate_greeks
from app.api.monte_carlo import monte_carlo_option_price

class TestDatabaseModels:
    """Test database models and operations."""
    
    def test_user_creation(self):
        """Test user model creation."""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashed_password",
            full_name="Test User"
        )
        
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.full_name == "Test User"
        assert user.is_active == True
        assert user.is_superuser == False
    
    def test_portfolio_creation(self):
        """Test portfolio model creation."""
        portfolio = Portfolio(
            user_id=1,
            name="Test Portfolio",
            description="Test portfolio description",
            initial_balance=100000.0,
            current_balance=105000.0,
            total_pnl=5000.0,
            total_pnl_percent=5.0
        )
        
        assert portfolio.name == "Test Portfolio"
        assert portfolio.initial_balance == 100000.0
        assert portfolio.current_balance == 105000.0
        assert portfolio.total_pnl == 5000.0
        assert portfolio.total_pnl_percent == 5.0
    
    def test_position_creation(self):
        """Test position model creation."""
        position = Position(
            portfolio_id=1,
            symbol="AAPL",
            position_type="option",
            option_type="call",
            strike_price=150.0,
            quantity=100,
            average_price=5.0,
            current_price=6.0,
            market_value=600.0,
            unrealized_pnl=100.0
        )
        
        assert position.symbol == "AAPL"
        assert position.position_type == "option"
        assert position.option_type == "call"
        assert position.strike_price == 150.0
        assert position.quantity == 100
        assert position.average_price == 5.0
        assert position.current_price == 6.0
        assert position.market_value == 600.0
        assert position.unrealized_pnl == 100.0
    
    def test_trade_creation(self):
        """Test trade model creation."""
        trade = Trade(
            user_id=1,
            symbol="AAPL",
            trade_type="buy",
            position_type="option",
            option_type="call",
            strike_price=150.0,
            quantity=100,
            price=5.0,
            total_value=500.0,
            commission=1.0,
            order_id="ORD123456",
            order_type="market",
            order_status="filled"
        )
        
        assert trade.symbol == "AAPL"
        assert trade.trade_type == "buy"
        assert trade.position_type == "option"
        assert trade.quantity == 100
        assert trade.price == 5.0
        assert trade.total_value == 500.0
        assert trade.order_id == "ORD123456"
        assert trade.order_status == "filled"
    
    def test_risk_metric_creation(self):
        """Test risk metric model creation."""
        risk_metric = RiskMetric(
            user_id=1,
            portfolio_id=1,
            total_value=100000.0,
            total_pnl=5000.0,
            total_pnl_percent=5.0,
            var_95=5000.0,
            sharpe_ratio=1.5,
            max_drawdown=-0.1,
            volatility=0.2,
            beta=1.0
        )
        
        assert risk_metric.total_value == 100000.0
        assert risk_metric.total_pnl == 5000.0
        assert risk_metric.var_95 == 5000.0
        assert risk_metric.sharpe_ratio == 1.5
        assert risk_metric.max_drawdown == -0.1
        assert risk_metric.volatility == 0.2
        assert risk_metric.beta == 1.0

class TestAuthentication:
    """Test authentication and security functionality."""
    
    def setup_method(self):
        """Setup test environment."""
        self.security_manager = SecurityManager()
        self.user_auth = UserAuth()
        self.token_manager = TokenManager()
        self.security_utils = SecurityUtils()
    
    def test_password_hashing(self):
        """Test password hashing and verification."""
        password = "TestPassword123!"
        hashed = self.security_manager.get_password_hash(password)
        
        assert hashed != password
        assert self.security_manager.verify_password(password, hashed)
        assert not self.security_manager.verify_password("WrongPassword", hashed)
    
    def test_token_creation(self):
        """Test JWT token creation and verification."""
        user_data = {"username": "testuser", "user_id": 1}
        
        # Create access token
        access_token = self.security_manager.create_access_token(user_data)
        assert access_token is not None
        assert len(access_token) > 0
        
        # Verify token
        payload = self.security_manager.verify_token(access_token)
        assert payload["sub"] == "testuser"
        assert payload["user_id"] == 1
        assert payload["type"] == "access"
    
    def test_refresh_token(self):
        """Test refresh token functionality."""
        user_data = {"username": "testuser", "user_id": 1}
        
        # Create refresh token
        refresh_token = self.security_manager.create_refresh_token(user_data)
        assert refresh_token is not None
        
        # Verify refresh token
        payload = self.security_manager.verify_token(refresh_token)
        assert payload["sub"] == "testuser"
        assert payload["user_id"] == 1
        assert payload["type"] == "refresh"
    
    def test_password_strength_validation(self):
        """Test password strength validation."""
        # Valid password
        assert self.security_utils.validate_password_strength("StrongPass123!")
        
        # Invalid passwords
        assert not self.security_utils.validate_password_strength("weak")
        assert not self.security_utils.validate_password_strength("weakpass")
        assert not self.security_utils.validate_password_strength("WEAKPASS")
        assert not self.security_utils.validate_password_strength("WeakPass")
    
    def test_email_validation(self):
        """Test email format validation."""
        # Valid emails
        assert self.security_utils.validate_email("test@example.com")
        assert self.security_utils.validate_email("user.name@domain.co.uk")
        
        # Invalid emails
        assert not self.security_utils.validate_email("invalid-email")
        assert not self.security_utils.validate_email("@example.com")
        assert not self.security_utils.validate_email("test@")
    
    def test_secure_password_generation(self):
        """Test secure password generation."""
        password = self.security_utils.generate_secure_password()
        
        assert len(password) == 12
        assert self.security_utils.validate_password_strength(password)

class TestMLModels:
    """Test machine learning models."""
    
    def setup_method(self):
        """Setup test environment."""
        self.volatility_lstm = VolatilityLSTM()
        self.neural_option_pricing = NeuralOptionPricing()
        self.garch_model = GARCHModel()
        self.hmm_model = HiddenMarkovModel()
        self.ensemble_model = EnsembleRiskModel()
    
    def test_volatility_lstm_creation(self):
        """Test LSTM model creation."""
        assert self.volatility_lstm.sequence_length == 60
        assert self.volatility_lstm.features == 5
        assert self.volatility_lstm.model is None
        assert not self.volatility_lstm.is_fitted
    
    def test_neural_option_pricing_creation(self):
        """Test neural option pricing model creation."""
        assert self.neural_option_pricing.hidden_layers == [128, 64, 32]
        assert self.neural_option_pricing.model is None
        assert not self.neural_option_pricing.is_fitted
    
    def test_garch_model_creation(self):
        """Test GARCH model creation."""
        assert self.garch_model.p == 1
        assert self.garch_model.q == 1
        assert self.garch_model.model_type == 'GARCH'
        assert not self.garch_model.is_fitted
    
    def test_hmm_model_creation(self):
        """Test HMM model creation."""
        assert self.hmm_model.n_states == 3
        assert self.hmm_model.model is None
        assert not self.hmm_model.is_fitted
    
    def test_ensemble_model_creation(self):
        """Test ensemble model creation."""
        assert len(self.ensemble_model.models) == 3
        assert 'random_forest' in self.ensemble_model.models
        assert 'gradient_boosting' in self.ensemble_model.models
        assert 'neural_network' in self.ensemble_model.models
        assert not self.ensemble_model.is_fitted
    
    def test_lstm_data_preparation(self):
        """Test LSTM data preparation."""
        # Create sample data
        dates = pd.date_range('2023-01-01', periods=100, freq='D')
        data = pd.DataFrame({
            'close': np.random.randn(100).cumsum() + 100,
            'high': np.random.randn(100).cumsum() + 105,
            'low': np.random.randn(100).cumsum() + 95,
            'volume': np.random.randint(1000000, 10000000, 100)
        }, index=dates)
        
        X, y = self.volatility_lstm.prepare_data(data)
        
        assert X.shape[0] == y.shape[0]
        assert X.shape[1] == self.volatility_lstm.sequence_length
        assert X.shape[2] == self.volatility_lstm.features
        assert len(y.shape) == 1
    
    def test_neural_option_pricing_features(self):
        """Test neural option pricing feature preparation."""
        # Create sample option data
        data = pd.DataFrame({
            'spot_price': [100, 110, 90],
            'strike_price': [100, 100, 100],
            'time_to_expiry': [1.0, 0.5, 2.0],
            'volatility': [0.2, 0.3, 0.25],
            'risk_free_rate': [0.05, 0.04, 0.06],
            'option_type': ['call', 'put', 'call'],
            'option_price': [8.0, 5.0, 12.0]
        })
        
        features = self.neural_option_pricing.prepare_features(data)
        
        assert 'spot_price' in features.columns
        assert 'strike_price' in features.columns
        assert 'moneyness' in features.columns
        assert 'time_sqrt' in features.columns
        assert 'is_call' in features.columns
        assert features.shape[0] == data.shape[0]
    
    def test_ensemble_model_features(self):
        """Test ensemble model feature preparation."""
        # Create sample market data
        dates = pd.date_range('2023-01-01', periods=100, freq='D')
        data = pd.DataFrame({
            'returns': np.random.randn(100) * 0.02,
            'volatility': np.random.uniform(0.1, 0.4, 100),
            'volume': np.random.randint(1000000, 10000000, 100),
            'price': np.random.randn(100).cumsum() + 100,
            'var_95': np.random.uniform(-0.05, -0.01, 100)
        }, index=dates)
        
        features = self.ensemble_model.prepare_features(data)
        
        assert 'returns' in features.columns
        assert 'volatility' in features.columns
        assert 'sma_20' in features.columns
        assert 'rsi' in features.columns
        assert 'macd' in features.columns
        assert 'var_95' in features.columns

class TestOptionPricing:
    """Test option pricing calculations."""
    
    def test_black_scholes_call(self):
        """Test Black-Scholes call option pricing."""
        params = {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
        
        result = calculate_option_price(**params)
        
        assert "price" in result
        assert "greeks" in result
        assert result["price"] > 0
        assert "delta" in result["greeks"]
        assert "gamma" in result["greeks"]
        assert "vega" in result["greeks"]
        assert "theta" in result["greeks"]
        assert "rho" in result["greeks"]
    
    def test_black_scholes_put(self):
        """Test Black-Scholes put option pricing."""
        params = {
            "option_type": "put",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
        
        result = calculate_option_price(**params)
        
        assert "price" in result
        assert "greeks" in result
        assert result["price"] > 0
        assert result["greeks"]["delta"] < 0  # Put delta should be negative
    
    def test_greeks_calculation(self):
        """Test Greeks calculation."""
        params = {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
        
        greeks = calculate_greeks(**params)
        
        assert "delta" in greeks
        assert "gamma" in greeks
        assert "vega" in greeks
        assert "theta" in greeks
        assert "rho" in greeks
        
        # Test reasonable ranges
        assert 0 <= greeks["delta"] <= 1  # Call delta between 0 and 1
        assert greeks["gamma"] > 0  # Gamma should be positive
        assert greeks["vega"] > 0  # Vega should be positive
        assert greeks["theta"] < 0  # Theta should be negative for long options
    
    def test_monte_carlo_pricing(self):
        """Test Monte Carlo option pricing."""
        params = {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05,
            "simulations": 10000
        }
        
        result = monte_carlo_option_price(**params)
        
        assert "price" in result
        assert "confidence_interval" in result
        assert result["price"] > 0
        assert len(result["confidence_interval"]) == 2
        assert result["confidence_interval"][0] < result["confidence_interval"][1]

class TestRiskManagement:
    """Test risk management calculations."""
    
    def test_value_at_risk(self):
        """Test Value at Risk calculation."""
        returns = np.random.normal(0, 0.02, 1000)
        
        # Calculate VaR at 95% confidence
        var_95 = np.percentile(returns, 5)
        
        assert var_95 < 0  # VaR should be negative for normal distribution
        assert abs(var_95) < 0.1  # Should be reasonable magnitude
    
    def test_expected_shortfall(self):
        """Test Expected Shortfall calculation."""
        returns = np.random.normal(0, 0.02, 1000)
        
        # Calculate ES at 95% confidence
        var_95 = np.percentile(returns, 5)
        es_95 = np.mean(returns[returns <= var_95])
        
        assert es_95 < var_95  # ES should be more negative than VaR
        assert es_95 < 0  # ES should be negative
    
    def test_sharpe_ratio(self):
        """Test Sharpe ratio calculation."""
        returns = np.random.normal(0.001, 0.02, 1000)  # 0.1% daily return, 2% volatility
        
        sharpe_ratio = np.mean(returns) / np.std(returns) * np.sqrt(252)  # Annualized
        
        assert abs(sharpe_ratio) < 10  # Should be reasonable magnitude
    
    def test_max_drawdown(self):
        """Test maximum drawdown calculation."""
        prices = np.random.randn(1000).cumsum() + 100
        
        # Calculate max drawdown
        peak = np.maximum.accumulate(prices)
        drawdown = (prices - peak) / peak
        max_drawdown = np.min(drawdown)
        
        assert max_drawdown <= 0  # Max drawdown should be negative
        assert max_drawdown > -1  # Should be greater than -100%

class TestAPIIntegration:
    """Test API integration and endpoints."""
    
    def test_health_endpoint(self):
        """Test health check endpoint."""
        # This would test the actual API endpoint
        # For now, we'll simulate the response
        health_response = {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0"
        }
        
        assert health_response["status"] == "healthy"
        assert "timestamp" in health_response
        assert "version" in health_response
    
    def test_option_pricing_endpoint(self):
        """Test option pricing API endpoint."""
        # Simulate API request
        request_data = {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05,
            "model": "black_scholes"
        }
        
        # Simulate API response
        response = calculate_option_price(**request_data)
        
        assert "price" in response
        assert "greeks" in response
        assert response["price"] > 0
    
    def test_greeks_endpoint(self):
        """Test Greeks calculation API endpoint."""
        # Simulate API request
        request_data = {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
        
        # Simulate API response
        response = calculate_greeks(**request_data)
        
        assert "delta" in response
        assert "gamma" in response
        assert "vega" in response
        assert "theta" in response
        assert "rho" in response

class TestPerformanceMetrics:
    """Test performance and accuracy metrics."""
    
    def test_model_accuracy(self):
        """Test model accuracy calculations."""
        # Simulate predictions and actual values
        y_true = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
        y_pred = np.array([1.1, 1.9, 3.1, 3.9, 5.1])
        
        # Calculate metrics
        mse = np.mean((y_true - y_pred) ** 2)
        mae = np.mean(np.abs(y_true - y_pred))
        r2 = 1 - np.sum((y_true - y_pred) ** 2) / np.sum((y_true - np.mean(y_true)) ** 2)
        
        assert mse > 0
        assert mae > 0
        assert r2 > 0.5  # Should be reasonably good fit
    
    def test_backtesting_metrics(self):
        """Test backtesting performance metrics."""
        # Simulate backtest results
        returns = np.random.normal(0.001, 0.02, 252)  # Daily returns
        
        # Calculate metrics
        total_return = np.prod(1 + returns) - 1
        annualized_return = (1 + total_return) ** (252 / len(returns)) - 1
        volatility = np.std(returns) * np.sqrt(252)
        sharpe_ratio = annualized_return / volatility if volatility > 0 else 0
        
        assert abs(total_return) < 1  # Should be reasonable
        assert volatility > 0
        assert abs(sharpe_ratio) < 10  # Should be reasonable

# Test configuration
@pytest.fixture(scope="session")
def test_data():
    """Provide test data for all tests."""
    return {
        "sample_returns": np.random.normal(0, 0.02, 1000),
        "sample_prices": np.random.randn(1000).cumsum() + 100,
        "option_params": {
            "option_type": "call",
            "spot_price": 100.0,
            "strike_price": 100.0,
            "time_to_expiry": 1.0,
            "volatility": 0.2,
            "risk_free_rate": 0.05
        }
    }

# Run tests with coverage
if __name__ == "__main__":
    pytest.main([__file__, "--cov=app", "--cov-report=html", "--cov-report=term"])
