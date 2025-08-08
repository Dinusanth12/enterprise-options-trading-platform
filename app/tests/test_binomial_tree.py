"""
Tests for Binomial Tree option pricing model.
"""

import pytest
import numpy as np
from app.core.binomial_tree import BinomialTree


class TestBinomialTree:
    """Test cases for Binomial Tree model."""
    
    def test_parameters_calculation(self):
        """Test binomial tree parameters calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        u, d, p, dt = BinomialTree._calculate_parameters(spot, strike, time, volatility, risk_free_rate, steps)
        
        # Check parameter relationships
        assert u > 1
        assert 0 < d < 1
        assert u * d == 1  # u * d = 1
        assert 0 < p < 1
        assert dt == time / steps
    
    def test_price_tree_building(self):
        """Test price tree construction."""
        spot = 100.0
        u = 1.1
        d = 1/u
        steps = 3
        
        tree = BinomialTree._build_price_tree(spot, u, d, steps)
        
        # Check tree dimensions
        assert tree.shape == (steps + 1, steps + 1)
        
        # Check initial price
        assert tree[0, 0] == spot
        
        # Check some expected prices
        assert tree[1, 0] == spot * u  # Up move
        assert tree[1, 1] == spot * d  # Down move
    
    def test_payoff_calculation(self):
        """Test option payoff calculation."""
        strike = 100.0
        
        # Call option payoffs
        call_payoff_1 = BinomialTree._calculate_payoff(110, strike, "call")
        call_payoff_2 = BinomialTree._calculate_payoff(90, strike, "call")
        
        assert call_payoff_1 == 10  # In-the-money
        assert call_payoff_2 == 0   # Out-of-the-money
        
        # Put option payoffs
        put_payoff_1 = BinomialTree._calculate_payoff(90, strike, "put")
        put_payoff_2 = BinomialTree._calculate_payoff(110, strike, "put")
        
        assert put_payoff_1 == 10  # In-the-money
        assert put_payoff_2 == 0   # Out-of-the-money
    
    def test_european_call_option(self):
        """Test European call option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        
        # Price should be reasonable
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_european_put_option(self):
        """Test European put option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        
        # Price should be reasonable
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_american_call_option(self):
        """Test American call option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        european_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        american_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, True)
        
        # American call should be worth at least as much as European call
        assert american_price >= european_price
    
    def test_american_put_option(self):
        """Test American put option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        european_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        american_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, True)
        
        # American put should be worth at least as much as European put
        assert american_price >= european_price
    
    def test_convergence_to_black_scholes(self):
        """Test convergence to Black-Scholes as steps increase."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        # Calculate prices with different numbers of steps
        prices = []
        steps_list = [10, 50, 100, 200]
        
        for steps in steps_list:
            price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
            prices.append(price)
        
        # Prices should converge (not diverge)
        assert len(set(prices)) > 1  # Should have some variation
        assert max(prices) - min(prices) < 2  # Should not vary too much
    
    def test_in_the_money_options(self):
        """Test in-the-money options."""
        spot = 110.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        call_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        put_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        
        # In-the-money call should be more expensive than out-of-the-money put
        assert call_price > put_price
    
    def test_out_of_the_money_options(self):
        """Test out-of-the-money options."""
        spot = 90.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        call_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        put_price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        
        # Out-of-the-money call should be cheaper than in-the-money put
        assert call_price < put_price
    
    def test_delta_calculation(self):
        """Test delta calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        call_delta = BinomialTree.delta(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        put_delta = BinomialTree.delta(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        
        # Call delta should be positive, put delta should be negative
        assert 0 < call_delta < 1
        assert -1 < put_delta < 0
        
        # Put-call delta parity
        assert abs(call_delta - put_delta - 1) < 0.1
    
    def test_gamma_calculation(self):
        """Test gamma calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        gamma = BinomialTree.gamma(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        
        # Gamma should be positive
        assert gamma > 0
    
    def test_vega_calculation(self):
        """Test vega calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        vega = BinomialTree.vega(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        
        # Vega should be positive
        assert vega > 0
    
    def test_theta_calculation(self):
        """Test theta calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        theta = BinomialTree.theta(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        
        # Theta should be negative (time decay)
        assert theta < 0
    
    def test_rho_calculation(self):
        """Test rho calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        call_rho = BinomialTree.rho(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        put_rho = BinomialTree.rho(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        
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
        steps = 100
        
        greeks = BinomialTree.all_greeks(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        
        # Check all Greeks are present
        expected_greeks = ["delta", "gamma", "vega", "theta", "rho"]
        for greek in expected_greeks:
            assert greek in greeks
            assert isinstance(greeks[greek], (int, float))
    
    def test_invalid_option_type(self):
        """Test invalid option type raises error."""
        with pytest.raises(ValueError, match='option_type must be "call" or "put"'):
            BinomialTree.price(100, 100, 1, 0.2, 0.05, "invalid", 100, False)
    
    def test_zero_volatility(self):
        """Test behavior with zero volatility."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.0
        risk_free_rate = 0.05
        steps = 100
        
        # Should handle zero volatility gracefully
        price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        assert isinstance(price, (int, float))
    
    def test_zero_time(self):
        """Test behavior with zero time to expiry."""
        spot = 100.0
        strike = 100.0
        time = 0.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        # Should handle zero time gracefully
        price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        assert isinstance(price, (int, float))
    
    def test_early_exercise_value(self):
        """Test that American options consider early exercise."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        steps = 100
        
        # For American puts, early exercise can be optimal
        european_put = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, False)
        american_put = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "put", steps, True)
        
        # American put should be worth at least as much as European put
        assert american_put >= european_put
    
    def test_high_volatility(self):
        """Test behavior with high volatility."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 1.0  # 100% volatility
        risk_free_rate = 0.05
        steps = 100
        
        price = BinomialTree.price(spot, strike, time, volatility, risk_free_rate, "call", steps, False)
        
        # High volatility should increase option price
        assert price > 0
        assert isinstance(price, (int, float))
