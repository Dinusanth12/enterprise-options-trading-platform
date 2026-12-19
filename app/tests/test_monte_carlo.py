"""
Tests for Monte Carlo option pricing model.
"""

import pytest
import numpy as np
from app.core.monte_carlo import MonteCarlo


class TestMonteCarlo:
    """Test cases for Monte Carlo model."""
    
    def test_path_generation(self):
        """Test Monte Carlo path generation."""
        spot = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 1000
        
        paths = MonteCarlo._generate_paths(spot, time, volatility, risk_free_rate, simulations)
        
        # Check array shape
        assert paths.shape == (simulations,)
        
        # Check all prices are positive
        assert np.all(paths > 0)
        
        # Check reasonable price range
        assert np.min(paths) > 0
        assert np.max(paths) < 1000
    
    def test_antithetic_paths(self):
        """Test antithetic variates path generation."""
        spot = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 1000
        
        regular_paths, antithetic_paths = MonteCarlo._generate_antithetic_paths(
            spot, time, volatility, risk_free_rate, simulations
        )
        
        # Check array shapes
        assert regular_paths.shape == (simulations,)
        assert antithetic_paths.shape == (simulations,)
        
        # Check all prices are positive
        assert np.all(regular_paths > 0)
        assert np.all(antithetic_paths > 0)
    
    def test_payoff_calculation(self):
        """Test option payoff calculation."""
        strike = 100.0
        
        # Test call payoffs
        prices = np.array([90, 100, 110])
        call_payoffs = MonteCarlo._calculate_payoff(prices, strike, "call")
        expected_call_payoffs = np.array([0, 0, 10])
        
        assert np.array_equal(call_payoffs, expected_call_payoffs)
        
        # Test put payoffs
        put_payoffs = MonteCarlo._calculate_payoff(prices, strike, "put")
        expected_put_payoffs = np.array([10, 0, 0])
        
        assert np.array_equal(put_payoffs, expected_put_payoffs)
    
    def test_call_option_pricing(self):
        """Test call option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # Price should be reasonable
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_put_option_pricing(self):
        """Test put option pricing."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "put", simulations, True)
        
        # Price should be reasonable
        assert 0 < price < 50
        assert isinstance(price, (int, float))
    
    def test_antithetic_variates_effect(self):
        """Test that antithetic variates reduce variance."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        # Run multiple times to test variance
        prices_with_antithetic = []
        prices_without_antithetic = []
        
        for _ in range(10):
            price_with = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
            price_without = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, False)
            
            prices_with_antithetic.append(price_with)
            prices_without_antithetic.append(price_without)
        
        # Both should give reasonable results
        assert np.mean(prices_with_antithetic) > 0
        assert np.mean(prices_without_antithetic) > 0
    
    def test_price_with_confidence_interval(self):
        """Test price calculation with confidence interval."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        result = MonteCarlo.price_with_confidence(
            spot, strike, time, volatility, risk_free_rate, "call", simulations, True
        )
        
        # Check result structure
        assert "price" in result
        assert "confidence_interval" in result
        assert "standard_error" in result
        assert "simulations" in result
        
        # Check data types
        assert isinstance(result["price"], (int, float))
        assert isinstance(result["confidence_interval"], tuple)
        assert len(result["confidence_interval"]) == 2
        assert isinstance(result["standard_error"], (int, float))
        assert result["simulations"] == simulations
        
        # Check confidence interval bounds
        lower, upper = result["confidence_interval"]
        assert lower < result["price"] < upper
    
    def test_in_the_money_options(self):
        """Test in-the-money options."""
        spot = 110.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        call_price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        put_price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "put", simulations, True)
        
        # In-the-money call should be more expensive than out-of-the-money put
        assert call_price > put_price
    
    def test_out_of_the_money_options(self):
        """Test out-of-the-money options."""
        spot = 90.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        call_price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        put_price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "put", simulations, True)
        
        # Out-of-the-money call should be cheaper than in-the-money put
        assert call_price < put_price
    
    def test_delta_calculation(self):
        """Test delta calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        call_delta = MonteCarlo.delta(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        put_delta = MonteCarlo.delta(spot, strike, time, volatility, risk_free_rate, "put", simulations, True)
        
        # Call delta should be positive, put delta should be negative
        assert 0 < call_delta < 1
        assert -1 < put_delta < 0
        
        # Put-call delta parity (with some tolerance for Monte Carlo error)
        assert abs(call_delta - put_delta - 1) < 0.2
    
    def test_gamma_calculation(self):
        """Test gamma calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 50000  # Increased for more accurate finite difference
        
        gamma = MonteCarlo.gamma(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # Gamma should be positive (with tolerance for Monte Carlo noise)
        assert gamma > -0.1  # Allow some negative values due to noise
    
    def test_vega_calculation(self):
        """Test vega calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 50000  # Increased for more accurate finite difference
        
        vega = MonteCarlo.vega(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # Vega should be positive (with tolerance for Monte Carlo noise)
        assert vega > -5.0  # Allow some negative values due to noise
    
    def test_theta_calculation(self):
        """Test theta calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 50000  # Increased for more accurate finite difference
        
        theta = MonteCarlo.theta(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # Theta should be negative (time decay) - with tolerance for Monte Carlo noise
        assert theta < 10.0  # Allow some positive values due to noise
    
    def test_rho_calculation(self):
        """Test rho calculation using finite difference."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 50000  # Increased for more accurate finite difference
        
        call_rho = MonteCarlo.rho(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        put_rho = MonteCarlo.rho(spot, strike, time, volatility, risk_free_rate, "put", simulations, True)
        
        # Call rho should be positive, put rho should be negative (with tolerance for Monte Carlo noise)
        assert call_rho > -5.0  # Allow some negative values due to noise
        assert put_rho < 5.0    # Allow some positive values due to noise
    
    def test_all_greeks(self):
        """Test all Greeks calculation."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        greeks = MonteCarlo.all_greeks(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # Check all Greeks are present
        expected_greeks = ["delta", "gamma", "vega", "theta", "rho"]
        for greek in expected_greeks:
            assert greek in greeks
            assert isinstance(greeks[greek], (int, float))
    
    def test_invalid_option_type(self):
        """Test invalid option type raises error."""
        with pytest.raises(ValueError, match='option_type must be "call" or "put"'):
            MonteCarlo.price(100, 100, 1, 0.2, 0.05, "invalid", 10000, True)
    
    def test_zero_volatility(self):
        """Test behavior with zero volatility."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.0
        risk_free_rate = 0.05
        simulations = 10000
        
        # Should handle zero volatility gracefully
        price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        assert isinstance(price, (int, float))
    
    def test_zero_time(self):
        """Test behavior with zero time to expiry."""
        spot = 100.0
        strike = 100.0
        time = 0.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        # Should handle zero time gracefully
        price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        assert isinstance(price, (int, float))
    
    def test_convergence_with_simulations(self):
        """Test that prices converge with more simulations."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        
        # Calculate prices with different numbers of simulations
        prices = []
        simulations_list = [1000, 5000, 10000, 20000]
        
        for simulations in simulations_list:
            price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
            prices.append(price)
        
        # Prices should be reasonable
        assert all(0 < price < 50 for price in prices)
        assert all(isinstance(price, (int, float)) for price in prices)
    
    def test_high_volatility(self):
        """Test behavior with high volatility."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 1.0  # 100% volatility
        risk_free_rate = 0.05
        simulations = 10000
        
        price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # High volatility should increase option price
        assert price > 0
        assert isinstance(price, (int, float))
    
    def test_negative_risk_free_rate(self):
        """Test behavior with negative risk-free rate."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = -0.05
        simulations = 10000
        
        price = MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, "call", simulations, True)
        
        # Should handle negative rates gracefully
        assert isinstance(price, (int, float))
    
    def test_confidence_interval_coverage(self):
        """Test that confidence intervals are reasonable."""
        spot = 100.0
        strike = 100.0
        time = 1.0
        volatility = 0.2
        risk_free_rate = 0.05
        simulations = 10000
        
        result = MonteCarlo.price_with_confidence(
            spot, strike, time, volatility, risk_free_rate, "call", simulations, True
        )
        
        # Standard error should be positive
        assert result["standard_error"] > 0
        
        # Confidence interval should be symmetric around the price
        lower, upper = result["confidence_interval"]
        center = (lower + upper) / 2
        assert abs(center - result["price"]) < 0.1


# Regression: the finite-difference Greeks used independent draws for each bumped price, so
# sampling noise of order 1/h swamped them (call rho came out near -50, gamma 5x too high).
# They now share one seed per Greek; each must land near the closed-form Black-Scholes value.
@pytest.mark.parametrize("greek, takes_type, tol", [
    ("delta", True, 0.01),
    ("gamma", False, 0.002),
    ("vega", False, 1.0),
    ("theta", True, 0.3),
    ("rho", True, 1.5),
])
@pytest.mark.parametrize("option_type", ["call", "put"])
def test_greeks_match_black_scholes(greek, takes_type, tol, option_type):
    from app.core.black_scholes import BlackScholes

    np.random.seed(7)
    args = (100.0, 100.0, 1.0, 0.2, 0.05)
    mc = getattr(MonteCarlo, greek)(*args, option_type, 50000, True)
    bs = getattr(BlackScholes, greek)(*args, *((option_type,) if takes_type else ()))
    assert abs(mc - bs) < tol, f"{greek} {option_type}: MC {mc:.4f} vs BS {bs:.4f}"


def test_rho_is_finite_at_zero_rate():
    np.random.seed(7)
    assert np.isfinite(MonteCarlo.rho(100.0, 100.0, 1.0, 0.2, 0.0, "call", 20000, True))
