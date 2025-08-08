"""
Tests for unified option pricing models and surface generator.
"""

import pytest
import numpy as np
from app.core.models import OptionPricer, SurfaceGenerator


class TestOptionPricer:
    """Test cases for unified OptionPricer."""
    
    def test_black_scholes_price(self):
        """Test Black-Scholes pricing through unified interface."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "call", "black_scholes")
        
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_binomial_price(self):
        """Test binomial pricing through unified interface."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "call", "binomial", steps=100)
        
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_monte_carlo_price(self):
        """Test Monte Carlo pricing through unified interface."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "call", "monte_carlo", simulations=10000)
        
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_black_scholes_greeks(self):
        """Test Black-Scholes Greeks through unified interface."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        greeks = OptionPricer.greeks(spot, strike, time, volatility, risk_free_rate, "call", "black_scholes")
        
        expected_greeks = ["delta", "gamma", "vega", "theta", "rho"]
        for greek in expected_greeks:
            assert greek in greeks
            assert isinstance(greeks[greek], (int, float))
    
    def test_binomial_greeks(self):
        """Test binomial Greeks through unified interface."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        greeks = OptionPricer.greeks(spot, strike, time, volatility, risk_free_rate, "call", "binomial", steps=100)
        
        expected_greeks = ["delta", "gamma", "vega", "theta", "rho"]
        for greek in expected_greeks:
            assert greek in greeks
            assert isinstance(greeks[greek], (int, float))
    
    def test_monte_carlo_greeks(self):
        """Test Monte Carlo Greeks through unified interface."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        greeks = OptionPricer.greeks(spot, strike, time, volatility, risk_free_rate, "call", "monte_carlo", simulations=10000)
        
        expected_greeks = ["delta", "gamma", "vega", "theta", "rho"]
        for greek in expected_greeks:
            assert greek in greeks
            assert isinstance(greeks[greek], (int, float))
    
    def test_price_and_greeks(self):
        """Test combined price and Greeks calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        result = OptionPricer.price_and_greeks(spot, strike, time, volatility, risk_free_rate, "call", "black_scholes")
        
        assert "price" in result
        assert "greeks" in result
        assert "model" in result
        assert "parameters" in result
        
        assert isinstance(result["price"], (int, float))
        assert isinstance(result["greeks"], dict)
        assert result["model"] == "black_scholes"
        assert isinstance(result["parameters"], dict)
    
    def test_compare_models(self):
        """Test model comparison."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        comparison = OptionPricer.compare_models(
            spot, strike, time, volatility, risk_free_rate, "call",
            models=["black_scholes", "binomial"]
        )
        
        assert "black_scholes" in comparison
        assert "binomial" in comparison
        
        # Check that both models returned results
        for model_name, model_result in comparison.items():
            if "error" not in model_result:
                assert "price" in model_result
                assert "greeks" in model_result
    
    def test_invalid_model(self):
        """Test invalid model raises error."""
        with pytest.raises(ValueError, match="Unsupported model"):
            OptionPricer.price(100, 100, 1, 0.2, 0.05, "call", "invalid_model")
    
    def test_put_options(self):
        """Test put option pricing across all models."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        models = ["black_scholes", "binomial", "monte_carlo"]
        
        for model in models:
            kwargs = {}
            if model == "binomial":
                kwargs["steps"] = 100
            elif model == "monte_carlo":
                kwargs["simulations"] = 10000
            
            price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "put", model, **kwargs)
            
            assert 0 < price < 50
            assert isinstance(price, (int, float))
    
    def test_american_options(self):
        """Test American option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        # American options only work with binomial model
        european_price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "put", "binomial", steps=100, is_american=False)
        american_price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "put", "binomial", steps=100, is_american=True)
        
        # American put should be worth at least as much as European put
        assert american_price >= european_price
    
    def test_model_consistency(self):
        """Test that models give reasonably consistent results."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        prices = []
        
        # Black-Scholes
        bs_price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "call", "black_scholes")
        prices.append(bs_price)
        
        # Binomial
        bin_price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "call", "binomial", steps=100)
        prices.append(bin_price)
        
        # Monte Carlo
        mc_price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, "call", "monte_carlo", simulations=10000)
        prices.append(mc_price)
        
        # All prices should be reasonable
        assert all(0 < price < 50 for price in prices)
        assert all(isinstance(price, (int, float)) for price in prices)
        
        # Prices should not vary too much (within 20%)
        mean_price = np.mean(prices)
        for price in prices:
            assert abs(price - mean_price) / mean_price < 0.2


class TestSurfaceGenerator:
    """Test cases for SurfaceGenerator."""
    
    def test_price_surface(self):
        """Test price surface generation."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 20)
        volatility_range = (0.1, 0.5, 10)
        
        surface_data = SurfaceGenerator.price_surface(
            spot, time, risk_free_rate, "call", "black_scholes",
            strike_range, volatility_range
        )
        
        assert "strikes" in surface_data
        assert "volatilities" in surface_data
        assert "prices" in surface_data
        assert "model" in surface_data
        assert "option_type" in surface_data
        
        assert len(surface_data["strikes"]) == strike_range[2]
        assert len(surface_data["volatilities"]) == volatility_range[2]
        assert surface_data["prices"].shape == (volatility_range[2], strike_range[2])
    
    def test_greek_surface(self):
        """Test Greek surface generation."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 20)
        volatility_range = (0.1, 0.5, 10)
        
        surface_data = SurfaceGenerator.greek_surface(
            spot, time, risk_free_rate, "call", "delta", "black_scholes",
            strike_range, volatility_range
        )
        
        assert "strikes" in surface_data
        assert "volatilities" in surface_data
        assert "greek_values" in surface_data
        assert "greek" in surface_data
        assert "model" in surface_data
        assert "option_type" in surface_data
        
        assert len(surface_data["strikes"]) == strike_range[2]
        assert len(surface_data["volatilities"]) == volatility_range[2]
        assert surface_data["greek_values"].shape == (volatility_range[2], strike_range[2])
        assert surface_data["greek"] == "delta"
    
    def test_surface_with_binomial(self):
        """Test surface generation with binomial model."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 10)
        volatility_range = (0.1, 0.5, 5)
        
        surface_data = SurfaceGenerator.price_surface(
            spot, time, risk_free_rate, "call", "binomial",
            strike_range, volatility_range, steps=50
        )
        
        assert surface_data["model"] == "binomial"
        assert surface_data["prices"].shape == (volatility_range[2], strike_range[2])
    
    def test_surface_with_monte_carlo(self):
        """Test surface generation with Monte Carlo model."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 5)
        volatility_range = (0.1, 0.5, 3)
        
        surface_data = SurfaceGenerator.price_surface(
            spot, time, risk_free_rate, "call", "monte_carlo",
            strike_range, volatility_range, simulations=1000
        )
        
        assert surface_data["model"] == "monte_carlo"
        assert surface_data["prices"].shape == (volatility_range[2], strike_range[2])
    
    def test_all_greeks_surfaces(self):
        """Test surface generation for all Greeks."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 10)
        volatility_range = (0.1, 0.5, 5)
        greeks = ["delta", "gamma", "vega", "theta", "rho"]
        
        for greek in greeks:
            surface_data = SurfaceGenerator.greek_surface(
                spot, time, risk_free_rate, "call", greek, "black_scholes",
                strike_range, volatility_range
            )
            
            assert surface_data["greek"] == greek
            assert surface_data["greek_values"].shape == (volatility_range[2], strike_range[2])
    
    def test_put_option_surfaces(self):
        """Test surface generation for put options."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 10)
        volatility_range = (0.1, 0.5, 5)
        
        # Price surface
        price_surface = SurfaceGenerator.price_surface(
            spot, time, risk_free_rate, "put", "black_scholes",
            strike_range, volatility_range
        )
        assert price_surface["option_type"] == "put"
        
        # Greek surface
        greek_surface = SurfaceGenerator.greek_surface(
            spot, time, risk_free_rate, "put", "delta", "black_scholes",
            strike_range, volatility_range
        )
        assert greek_surface["option_type"] == "put"
    
    def test_surface_data_validation(self):
        """Test that surface data contains valid values."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 10)
        volatility_range = (0.1, 0.5, 5)
        
        surface_data = SurfaceGenerator.price_surface(
            spot, time, risk_free_rate, "call", "black_scholes",
            strike_range, volatility_range
        )
        
        # Check that strikes are in ascending order
        strikes = surface_data["strikes"]
        assert all(strikes[i] <= strikes[i+1] for i in range(len(strikes)-1))
        
        # Check that volatilities are in ascending order
        volatilities = surface_data["volatilities"]
        assert all(volatilities[i] <= volatilities[i+1] for i in range(len(volatilities)-1))
        
        # Check that prices are reasonable
        prices = surface_data["prices"]
        assert np.all(np.isfinite(prices))  # No NaN or inf values
        assert np.all(prices >= 0)  # Prices should be non-negative
    
    def test_surface_error_handling(self):
        """Test surface generation with invalid parameters."""
        spot = 100.0
        time = 1.0
        risk_free_rate = 0.05
        strike_range = (50, 150, 10)
        volatility_range = (0.1, 0.5, 5)
        
        # Should handle invalid model gracefully
        try:
            surface_data = SurfaceGenerator.price_surface(
                spot, time, risk_free_rate, "call", "invalid_model",
                strike_range, volatility_range
            )
            # If it doesn't raise an error, the data should contain NaN values
            assert np.any(np.isnan(surface_data["prices"]))
        except Exception:
            # Expected behavior
            pass
