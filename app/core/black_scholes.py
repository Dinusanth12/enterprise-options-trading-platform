"""
Black-Scholes option pricing model implementation.

This module provides the closed-form Black-Scholes solution for European options
with complete Greeks calculation (Delta, Gamma, Vega, Theta, Rho).
"""

import numpy as np
from scipy.stats import norm
from typing import Tuple, Literal


class BlackScholes:
    """
    Black-Scholes option pricing model for European options.
    
    This class implements the closed-form Black-Scholes solution for pricing
    European call and put options, along with all Greeks calculations.
    """
    
    @staticmethod
    def _d1_d2(spot: float, strike: float, time: float, 
                volatility: float, risk_free_rate: float) -> Tuple[float, float]:
        """
        Calculate d1 and d2 parameters for Black-Scholes formula.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            
        Returns:
            Tuple of (d1, d2) parameters
        """
        # Handle edge cases
        if volatility <= 0 or time <= 0:
            # For zero volatility/time, return extreme values
            if spot > strike:
                return 10.0, 10.0  # Deep in-the-money
            elif spot < strike:
                return -10.0, -10.0  # Deep out-of-the-money
            else:
                return 0.0, 0.0  # At-the-money
        
        d1 = (np.log(spot / strike) + (risk_free_rate + 0.5 * volatility**2) * time) / (volatility * np.sqrt(time))
        d2 = d1 - volatility * np.sqrt(time)
        return d1, d2
    
    @staticmethod
    def price(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"]) -> float:
        """
        Calculate option price using Black-Scholes formula.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            
        Returns:
            Option price
            
        Raises:
            ValueError: If option_type is not "call" or "put"
        """
        if option_type not in ["call", "put"]:
            raise ValueError('option_type must be "call" or "put"')
        
        d1, d2 = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        
        if option_type == "call":
            price = spot * norm.cdf(d1) - strike * np.exp(-risk_free_rate * time) * norm.cdf(d2)
        else:  # put
            price = strike * np.exp(-risk_free_rate * time) * norm.cdf(-d2) - spot * norm.cdf(-d1)
        
        return price
    
    @staticmethod
    def delta(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"]) -> float:
        """
        Calculate option Delta (first derivative with respect to spot price).
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            
        Returns:
            Option Delta
        """
        d1, _ = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        
        if option_type == "call":
            delta = norm.cdf(d1)
        else:  # put
            delta = norm.cdf(d1) - 1
        
        return delta
    
    @staticmethod
    def gamma(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float) -> float:
        """
        Calculate option Gamma (second derivative with respect to spot price).
        
        Note: Gamma is the same for both calls and puts.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            
        Returns:
            Option Gamma
        """
        # Handle edge cases
        if volatility <= 0 or time <= 0 or spot <= 0:
            return 0.0
        
        d1, _ = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        gamma = norm.pdf(d1) / (spot * volatility * np.sqrt(time))
        return gamma
    
    @staticmethod
    def vega(spot: float, strike: float, time: float, volatility: float, 
             risk_free_rate: float) -> float:
        """
        Calculate option Vega (derivative with respect to volatility).
        
        Note: Vega is the same for both calls and puts.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            
        Returns:
            Option Vega
        """
        d1, _ = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        vega = spot * np.sqrt(time) * norm.pdf(d1)
        return vega
    
    @staticmethod
    def theta(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"]) -> float:
        """
        Calculate option Theta (derivative with respect to time).
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            
        Returns:
            Option Theta (per year)
        """
        d1, d2 = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        
        theta_term = -(spot * volatility * norm.pdf(d1)) / (2 * np.sqrt(time))
        
        if option_type == "call":
            theta = theta_term - risk_free_rate * strike * np.exp(-risk_free_rate * time) * norm.cdf(d2)
        else:  # put
            theta = theta_term + risk_free_rate * strike * np.exp(-risk_free_rate * time) * norm.cdf(-d2)
        
        return theta
    
    @staticmethod
    def rho(spot: float, strike: float, time: float, volatility: float, 
            risk_free_rate: float, option_type: Literal["call", "put"]) -> float:
        """
        Calculate option Rho (derivative with respect to risk-free rate).
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            
        Returns:
            Option Rho
        """
        _, d2 = BlackScholes._d1_d2(spot, strike, time, volatility, risk_free_rate)
        
        if option_type == "call":
            rho = strike * time * np.exp(-risk_free_rate * time) * norm.cdf(d2)
        else:  # put
            rho = -strike * time * np.exp(-risk_free_rate * time) * norm.cdf(-d2)
        
        return rho
    
    @staticmethod
    def all_greeks(spot: float, strike: float, time: float, volatility: float, 
                   risk_free_rate: float, option_type: Literal["call", "put"]) -> dict:
        """
        Calculate all Greeks for the option.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            
        Returns:
            Dictionary containing all Greeks
        """
        return {
            "delta": BlackScholes.delta(spot, strike, time, volatility, risk_free_rate, option_type),
            "gamma": BlackScholes.gamma(spot, strike, time, volatility, risk_free_rate),
            "vega": BlackScholes.vega(spot, strike, time, volatility, risk_free_rate),
            "theta": BlackScholes.theta(spot, strike, time, volatility, risk_free_rate, option_type),
            "rho": BlackScholes.rho(spot, strike, time, volatility, risk_free_rate, option_type)
        }
