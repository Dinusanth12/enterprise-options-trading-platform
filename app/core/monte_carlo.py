"""
Monte Carlo option pricing model implementation.

This module provides Monte Carlo simulation for European options with
antithetic variates for variance reduction.
"""

import numpy as np
from typing import Literal, Tuple


class MonteCarlo:
    """
    Monte Carlo option pricing model for European options.
    
    This class implements Monte Carlo simulation with antithetic variates
    for variance reduction in European option pricing.
    """
    
    @staticmethod
    def _common_seed() -> int:
        """Seed shared by every price inside one finite-difference Greek.

        Independent draws for the bumped prices add sampling noise of order 1/h, which
        swamped rho (a 0.0005 bump turned call rho negative). Drawing the seed from the
        global generator keeps np.random.seed reproducibility.
        """
        return int(np.random.randint(0, 2**31 - 1))

    @staticmethod
    def _generate_paths(spot: float, time: float, volatility: float, 
                        risk_free_rate: float, simulations: int, rng=None) -> np.ndarray:
        """
        Generate Monte Carlo price paths using geometric Brownian motion.
        
        Args:
            spot: Current spot price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            simulations: Number of simulation paths
            
        Returns:
            Array of final prices for each simulation
        """
        # Drift and diffusion parameters
        drift = (risk_free_rate - 0.5 * volatility**2) * time
        diffusion = volatility * np.sqrt(time)
        
        # Generate random normal variates
        z = (np.random if rng is None else rng).standard_normal(simulations)
        
        # Calculate final prices
        final_prices = spot * np.exp(drift + diffusion * z)
        
        return final_prices
    
    @staticmethod
    def _generate_antithetic_paths(spot: float, time: float, volatility: float, 
                                  risk_free_rate: float, simulations: int, rng=None) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate Monte Carlo price paths with antithetic variates.
        
        Args:
            spot: Current spot price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            simulations: Number of simulation paths
            
        Returns:
            Tuple of (regular paths, antithetic paths)
        """
        # Drift and diffusion parameters
        drift = (risk_free_rate - 0.5 * volatility**2) * time
        diffusion = volatility * np.sqrt(time)
        
        # Generate random normal variates
        z = (np.random if rng is None else rng).standard_normal(simulations)
        
        # Regular paths
        final_prices = spot * np.exp(drift + diffusion * z)
        
        # Antithetic paths (using -z)
        antithetic_prices = spot * np.exp(drift + diffusion * (-z))
        
        return final_prices, antithetic_prices
    
    @staticmethod
    def _calculate_payoff(prices: np.ndarray, strike: float, 
                          option_type: Literal["call", "put"]) -> np.ndarray:
        """
        Calculate option payoffs for given final prices.
        
        Args:
            prices: Array of final prices
            strike: Strike price
            option_type: "call" or "put"
            
        Returns:
            Array of option payoffs
        """
        if option_type == "call":
            payoffs = np.maximum(prices - strike, 0)
        else:  # put
            payoffs = np.maximum(strike - prices, 0)
        
        return payoffs
    
    @staticmethod
    def price(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              simulations: int = 10000, use_antithetic: bool = True, rng=None) -> float:
        """
        Calculate option price using Monte Carlo simulation.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            rng: Optional numpy Generator. The Greeks pass generators built from one shared
                seed so every bumped price sees the same draws (common random numbers).
            
        Returns:
            Option price
            
        Raises:
            ValueError: If option_type is not "call" or "put"
        """
        if option_type not in ["call", "put"]:
            raise ValueError('option_type must be "call" or "put"')
        
        if use_antithetic:
            # Generate paths with antithetic variates
            final_prices, antithetic_prices = MonteCarlo._generate_antithetic_paths(
                spot, time, volatility, risk_free_rate, simulations, rng
            )
            
            # Calculate payoffs for both regular and antithetic paths
            payoffs = MonteCarlo._calculate_payoff(final_prices, strike, option_type)
            antithetic_payoffs = MonteCarlo._calculate_payoff(antithetic_prices, strike, option_type)
            
            # Average of regular and antithetic payoffs
            avg_payoffs = 0.5 * (payoffs + antithetic_payoffs)
        else:
            # Generate regular paths only
            final_prices = MonteCarlo._generate_paths(
                spot, time, volatility, risk_free_rate, simulations, rng
            )
            avg_payoffs = MonteCarlo._calculate_payoff(final_prices, strike, option_type)
        
        # Discount expected payoff
        price = np.exp(-risk_free_rate * time) * np.mean(avg_payoffs)
        
        return price
    
    @staticmethod
    def price_with_confidence(spot: float, strike: float, time: float, volatility: float, 
                             risk_free_rate: float, option_type: Literal["call", "put"], 
                             simulations: int = 10000, use_antithetic: bool = True, 
                             confidence_level: float = 0.95) -> dict:
        """
        Calculate option price with confidence interval.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            confidence_level: Confidence level for interval (e.g., 0.95 for 95%)
            
        Returns:
            Dictionary with price, confidence interval, and standard error
        """
        if option_type not in ["call", "put"]:
            raise ValueError('option_type must be "call" or "put"')
        
        if use_antithetic:
            # Generate paths with antithetic variates
            final_prices, antithetic_prices = MonteCarlo._generate_antithetic_paths(
                spot, time, volatility, risk_free_rate, simulations
            )
            
            # Calculate payoffs for both regular and antithetic paths
            payoffs = MonteCarlo._calculate_payoff(final_prices, strike, option_type)
            antithetic_payoffs = MonteCarlo._calculate_payoff(antithetic_prices, strike, option_type)
            
            # Average of regular and antithetic payoffs
            avg_payoffs = 0.5 * (payoffs + antithetic_payoffs)
        else:
            # Generate regular paths only
            final_prices = MonteCarlo._generate_paths(
                spot, time, volatility, risk_free_rate, simulations
            )
            avg_payoffs = MonteCarlo._calculate_payoff(final_prices, strike, option_type)
        
        # Calculate statistics
        discounted_payoffs = np.exp(-risk_free_rate * time) * avg_payoffs
        price = np.mean(discounted_payoffs)
        std_error = np.std(discounted_payoffs) / np.sqrt(simulations)
        
        # Calculate confidence interval
        z_score = 1.96  # 95% confidence level
        margin_of_error = z_score * std_error
        confidence_interval = (price - margin_of_error, price + margin_of_error)
        
        return {
            "price": price,
            "confidence_interval": confidence_interval,
            "standard_error": std_error,
            "simulations": simulations
        }
    
    @staticmethod
    def delta(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              simulations: int = 10000, use_antithetic: bool = True) -> float:
        """
        Calculate option Delta using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            
        Returns:
            Option Delta
        """
        h = spot * 0.01  # 1% change in spot price
        seed = MonteCarlo._common_seed()
        
        price_up = MonteCarlo.price(
            spot + h, strike, time, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        price_down = MonteCarlo.price(
            spot - h, strike, time, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        
        return (price_up - price_down) / (2 * h)
    
    @staticmethod
    def gamma(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              simulations: int = 10000, use_antithetic: bool = True) -> float:
        """
        Calculate option Gamma using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            
        Returns:
            Option Gamma
        """
        h = spot * 0.01  # 1% change in spot price
        seed = MonteCarlo._common_seed()
        
        price_up = MonteCarlo.price(
            spot + h, strike, time, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        price_center = MonteCarlo.price(
            spot, strike, time, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        price_down = MonteCarlo.price(
            spot - h, strike, time, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        
        return (price_up - 2 * price_center + price_down) / (h ** 2)
    
    @staticmethod
    def vega(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              simulations: int = 10000, use_antithetic: bool = True) -> float:
        """
        Calculate option Vega using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            
        Returns:
            Option Vega
        """
        h = volatility * 0.01  # 1% change in volatility
        seed = MonteCarlo._common_seed()
        
        price_up = MonteCarlo.price(
            spot, strike, time, volatility + h, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        price_down = MonteCarlo.price(
            spot, strike, time, volatility - h, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        
        return (price_up - price_down) / (2 * h)
    
    @staticmethod
    def theta(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              simulations: int = 10000, use_antithetic: bool = True) -> float:
        """
        Calculate option Theta using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            
        Returns:
            Option Theta (per year)
        """
        h = max(time * 0.01, 0.001)  # 1% change in time, minimum 0.001
        seed = MonteCarlo._common_seed()
        
        # Use backward difference for theta (time decay)
        price_current = MonteCarlo.price(
            spot, strike, time, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        price_future = MonteCarlo.price(
            spot, strike, time + h, volatility, risk_free_rate, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        
        return (price_current - price_future) / h
    
    @staticmethod
    def rho(spot: float, strike: float, time: float, volatility: float, 
            risk_free_rate: float, option_type: Literal["call", "put"], 
            simulations: int = 10000, use_antithetic: bool = True) -> float:
        """
        Calculate option Rho using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            
        Returns:
            Option Rho
        """
        h = 1e-4  # one basis point; a relative bump is zero when the rate is zero
        seed = MonteCarlo._common_seed()
        
        price_up = MonteCarlo.price(
            spot, strike, time, volatility, risk_free_rate + h, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        price_down = MonteCarlo.price(
            spot, strike, time, volatility, risk_free_rate - h, 
            option_type, simulations, use_antithetic, np.random.default_rng(seed)
        )
        
        return (price_up - price_down) / (2 * h)
    
    @staticmethod
    def all_greeks(spot: float, strike: float, time: float, volatility: float, 
                   risk_free_rate: float, option_type: Literal["call", "put"], 
                   simulations: int = 10000, use_antithetic: bool = True) -> dict:
        """
        Calculate all Greeks for the option.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            simulations: Number of simulation paths
            use_antithetic: Whether to use antithetic variates
            
        Returns:
            Dictionary containing all Greeks
        """
        return {
            "delta": MonteCarlo.delta(spot, strike, time, volatility, risk_free_rate, 
                                     option_type, simulations, use_antithetic),
            "gamma": MonteCarlo.gamma(spot, strike, time, volatility, risk_free_rate, 
                                     option_type, simulations, use_antithetic),
            "vega": MonteCarlo.vega(spot, strike, time, volatility, risk_free_rate, 
                                   option_type, simulations, use_antithetic),
            "theta": MonteCarlo.theta(spot, strike, time, volatility, risk_free_rate, 
                                     option_type, simulations, use_antithetic),
            "rho": MonteCarlo.rho(spot, strike, time, volatility, risk_free_rate, 
                                 option_type, simulations, use_antithetic)
        }
