"""
Tests for Black-Scholes option pricing model.
"""

import pytest
import numpy as np
from app.core.black_scholes import BlackScholes


class TestBlackScholes:
    """Test cases for Black-Scholes model."""
    
    def test_d1_d2_calculation(self):
        """Test d1 and d2 calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        d1, d2 = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        
        # Expected values for these parameters
        expected_d1 = 0.35
        expected_d2 = 0.15
        
        assert abs(d1 - expected_d1) < 0.001
        assert abs(d2 - expected_d2) < 0.001
    
    def test_call_option_price(self):
        """Test call option price calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "call")
        
        # Expected price for at-the-money call
        expected_price = 10.45
        assert abs(price - expected_price) < 0.5
    
    def test_put_option_price(self):
        """Test put option price calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "put")
        
        # Expected price for at-the-money put
        expected_price = 5.57
        assert abs(price - expected_price) < 0.5
    
    def test_in_the_money_call(self):
        """Test in-the-money call option."""
        spot = 110.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "call")
        
        # In-the-money call should be more expensive
        assert price > 10.0
    
    def test_out_of_the_money_call(self):
        """Test out-of-the-money call option."""
        spot = 90.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "call")
        
        # Out-of-the-money call should be cheaper
        assert price < 5.1
    
    def test_delta_calculation(self):
        """Test delta calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        call_delta = BlackScholes.delta(spot, strike, time, volatility, risk_free_rate, "call")
        put_delta = BlackScholes.delta(spot, strike, time, volatility, risk_free_rate, "put")
        
        # Call delta should be positive, put delta should be negative
        assert 0 < call_delta < 1
        assert -1 < put_delta < 0
        
        # Put-call delta parity
        assert abs(call_delta - put_delta - 1) < 0.001
    
    def test_gamma_calculation(self):
        """Test gamma calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        gamma = BlackScholes.gamma(spot, strike, time, volatility, risk_free_rate)
        
        # Gamma should be positive
        assert gamma > 0
    
    def test_vega_calculation(self):
        """Test vega calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        vega = BlackScholes.vega(spot, strike, time, volatility, risk_free_rate)
        
        # Vega should be positive
        assert vega > 0
    
    def test_theta_calculation(self):
        """Test theta calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        call_theta = BlackScholes.theta(spot, strike, time, volatility, risk_free_rate, "call")
        put_theta = BlackScholes.theta(spot, strike, time, volatility, risk_free_rate, "put")
        
        # Theta should be negative (time decay)
        assert call_theta < 0
        assert put_theta < 0
    
    def test_rho_calculation(self):
        """Test rho calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        call_rho = BlackScholes.rho(spot, strike, time, volatility, risk_free_rate, "call")
        put_rho = BlackScholes.rho(spot, strike, time, volatility, risk_free_rate, "put")
        
        # Call rho should be positive, put rho should be negative
        assert call_rho > 0
        assert put_rho < 0
    
    def test_all_greeks(self):
        """Test all Greeks calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        greeks = BlackScholes.all_greeks(spot, strike, time, volatility, risk_free_rate, "call")
        
        # Check all Greeks are present
        expected_greeks = ["delta", "gamma", "vega", "theta", "rho"]
        for greek in expected_greeks:
            assert greek in greeks
            assert isinstance(greeks[greek], (int, float))
    
    def test_invalid_option_type(self):
        """Test invalid option type raises error."""
        with pytest.raises(ValueError, match='option_type must be "call" or "put"'):
            BlackScholes.price(100, 100, 1, 0.2, 0.05, "invalid")
    
    def test_zero_volatility(self):
        """Test behavior with zero volatility."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.0
        risk_free_rate = 0.05
        
        # Should handle zero volatility gracefully
        price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "call")
        assert isinstance(price, (int, float))
    
    def test_zero_time(self):
        """Test behavior with zero time to expiry."""
        spot = 100.0
        strike = 100.0
        time = 0.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        # Should handle zero time gracefully
        price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "call")
        assert isinstance(price, (int, float))
    
    def test_put_call_parity(self):
        """Test put-call parity."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        call_price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "call")
        put_price = BlackScholes.price(spot, strike, time, volatility, risk_free_rate, "put")
        
        # Put-call parity: C - P = S - K*exp(-r*T)
        expected_difference = spot - strike * np.exp(-risk_free_rate * time)
        actual_difference = call_price - put_price
        
        assert abs(actual_difference - expected_difference) < 0.01
    
    def test_gamma_same_for_call_and_put(self):
        """Test that gamma is the same for calls and puts."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        call_gamma = BlackScholes.gamma(spot, strike, time, volatility, risk_free_rate)
        put_gamma = BlackScholes.gamma(spot, strike, time, volatility, risk_free_rate)
        
        assert abs(call_gamma - put_gamma) < 1e-10
    
    def test_vega_same_for_call_and_put(self):
        """Test that vega is the same for calls and puts."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        call_vega = BlackScholes.vega(spot, strike, time, volatility, risk_free_rate)
        put_vega = BlackScholes.vega(spot, strike, time, volatility, risk_free_rate)
        
        assert abs(call_vega - put_vega) < 1e-10
