"""
Binomial Tree option pricing model implementation.

This module provides the binomial tree solution for both European and American options
with early exercise capability for American options.
"""

import numpy as np
from typing import Literal, Tuple


class BinomialTree:
    """
    Binomial Tree option pricing model for European and American options.
    
    This class implements the N-step binomial tree model with support for
    early exercise for American options.
    """
    
    @staticmethod
    def _calculate_parameters(spot: float, strike: float, time: float, 
                            volatility: float, risk_free_rate: float, steps: int) -> Tuple[float, float, float, float]:
        """
        Calculate binomial tree parameters.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            steps: Number of time steps
            
        Returns:
            Tuple of (u, d, p, dt) parameters
        """
        dt = time / steps
        u = np.exp(volatility * np.sqrt(dt))
        d = 1 / u
        
        # Handle zero volatility case
        if abs(u - d) < 1e-10:
            p = 0.5  # Equal probability when no volatility
        else:
            p = (np.exp(risk_free_rate * dt) - d) / (u - d)
        
        return u, d, p, dt
    
    @staticmethod
    def _build_price_tree(spot: float, u: float, d: float, steps: int) -> np.ndarray:
        """
        Build the underlying asset price tree.
        
        Args:
            spot: Current spot price
            u: Up factor
            d: Down factor
            steps: Number of time steps
            
        Returns:
            2D array representing the price tree
        """
        tree = np.zeros((steps + 1, steps + 1))
        
        for i in range(steps + 1):
            for j in range(i + 1):
                tree[i, j] = spot * (u ** (i - j)) * (d ** j)
        
        return tree
    
    @staticmethod
    def _calculate_payoff(price: float, strike: float, option_type: Literal["call", "put"]) -> float:
        """
        Calculate option payoff at expiration.
        
        Args:
            price: Underlying asset price
            strike: Strike price
            option_type: "call" or "put"
            
        Returns:
            Option payoff
        """
        if option_type == "call":
            return max(price - strike, 0)
        else:  # put
            return max(strike - price, 0)
    
    @staticmethod
    def _build_option_tree(price_tree: np.ndarray, strike: float, 
                          option_type: Literal["call", "put"], 
                          is_american: bool, p: float, dt: float, 
                          risk_free_rate: float) -> np.ndarray:
        """
        Build the option price tree using backward induction.
        
        Args:
            price_tree: Underlying asset price tree
            strike: Strike price
            option_type: "call" or "put"
            is_american: Whether option is American (early exercise allowed)
            p: Risk-neutral probability
            dt: Time step
            risk_free_rate: Risk-free interest rate
            
        Returns:
            2D array representing the option price tree
        """
        steps = price_tree.shape[0] - 1
        option_tree = np.zeros((steps + 1, steps + 1))
        
        # Calculate payoffs at expiration
        for j in range(steps + 1):
            option_tree[steps, j] = BinomialTree._calculate_payoff(
                price_tree[steps, j], strike, option_type
            )
        
        # Backward induction
        for i in range(steps - 1, -1, -1):
            for j in range(i + 1):
                # Risk-neutral expected value
                expected_value = (p * option_tree[i + 1, j] + 
                                (1 - p) * option_tree[i + 1, j + 1]) * np.exp(-risk_free_rate * dt)
                
                if is_american:
                    # Early exercise value
                    early_exercise = BinomialTree._calculate_payoff(
                        price_tree[i, j], strike, option_type
                    )
                    option_tree[i, j] = max(expected_value, early_exercise)
                else:
                    option_tree[i, j] = expected_value
        
        return option_tree
    
    @staticmethod
    def price(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              steps: int = 100, is_american: bool = False) -> float:
        """
        Calculate option price using binomial tree model.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Option price
            
        Raises:
            ValueError: If option_type is not "call" or "put"
        """
        if option_type not in ["call", "put"]:
            raise ValueError('option_type must be "call" or "put"')
        
        u, d, p, dt = BinomialTree._calculate_parameters(
            spot, strike, time, volatility, risk_free_rate, steps
        )
        
        price_tree = BinomialTree._build_price_tree(spot, u, d, steps)
        option_tree = BinomialTree._build_option_tree(
            price_tree, strike, option_type, is_american, p, dt, risk_free_rate
        )
        
        return option_tree[0, 0]
    
    @staticmethod
    def delta(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              steps: int = 100, is_american: bool = False) -> float:
        """
        Calculate option Delta using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Option Delta
        """
        h = spot * 0.01  # 1% change in spot price
        
        price_up = BinomialTree.price(
            spot + h, strike, time, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        price_down = BinomialTree.price(
            spot - h, strike, time, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        
        return (price_up - price_down) / (2 * h)
    
    @staticmethod
    def gamma(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              steps: int = 100, is_american: bool = False) -> float:
        """
        Calculate option Gamma using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Option Gamma
        """
        h = spot * 0.01  # 1% change in spot price
        
        price_up = BinomialTree.price(
            spot + h, strike, time, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        price_center = BinomialTree.price(
            spot, strike, time, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        price_down = BinomialTree.price(
            spot - h, strike, time, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        
        return (price_up - 2 * price_center + price_down) / (h ** 2)
    
    @staticmethod
    def vega(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              steps: int = 100, is_american: bool = False) -> float:
        """
        Calculate option Vega using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Option Vega
        """
        h = volatility * 0.01  # 1% change in volatility
        
        price_up = BinomialTree.price(
            spot, strike, time, volatility + h, risk_free_rate, 
            option_type, steps, is_american
        )
        price_down = BinomialTree.price(
            spot, strike, time, volatility - h, risk_free_rate, 
            option_type, steps, is_american
        )
        
        return (price_up - price_down) / (2 * h)
    
    @staticmethod
    def theta(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              steps: int = 100, is_american: bool = False) -> float:
        """
        Calculate option Theta using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Option Theta (per year)
        """
        h = max(time * 0.01, 0.001)  # 1% change in time, minimum 0.001
        
        # Use backward difference for theta (time decay)
        price_current = BinomialTree.price(
            spot, strike, time, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        price_future = BinomialTree.price(
            spot, strike, time + h, volatility, risk_free_rate, 
            option_type, steps, is_american
        )
        
        return (price_current - price_future) / h
    
    @staticmethod
    def rho(spot: float, strike: float, time: float, volatility: float, 
            risk_free_rate: float, option_type: Literal["call", "put"], 
            steps: int = 100, is_american: bool = False) -> float:
        """
        Calculate option Rho using finite difference.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Option Rho
        """
        h = risk_free_rate * 0.01  # 1% change in risk-free rate
        
        price_up = BinomialTree.price(
            spot, strike, time, volatility, risk_free_rate + h, 
            option_type, steps, is_american
        )
        price_down = BinomialTree.price(
            spot, strike, time, volatility, risk_free_rate - h, 
            option_type, steps, is_american
        )
        
        return (price_up - price_down) / (2 * h)
    
    @staticmethod
    def all_greeks(spot: float, strike: float, time: float, volatility: float, 
                   risk_free_rate: float, option_type: Literal["call", "put"], 
                   steps: int = 100, is_american: bool = False) -> dict:
        """
        Calculate all Greeks for the option.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            steps: Number of time steps in the tree
            is_american: Whether option is American (early exercise allowed)
            
        Returns:
            Dictionary containing all Greeks
        """
        return {
            "delta": BinomialTree.delta(spot, strike, time, volatility, risk_free_rate, 
                                       option_type, steps, is_american),
            "gamma": BinomialTree.gamma(spot, strike, time, volatility, risk_free_rate, 
                                       option_type, steps, is_american),
            "vega": BinomialTree.vega(spot, strike, time, volatility, risk_free_rate, 
                                      option_type, steps, is_american),
            "theta": BinomialTree.theta(spot, strike, time, volatility, risk_free_rate, 
                                       option_type, steps, is_american),
            "rho": BinomialTree.rho(spot, strike, time, volatility, risk_free_rate, 
                                   option_type, steps, is_american)
        }
