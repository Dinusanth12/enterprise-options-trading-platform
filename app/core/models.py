"""
Unified option pricing models and Greeks calculation.

This module provides a unified interface for all option pricing models
(Black-Scholes, Binomial Tree, Monte Carlo) with complete Greeks calculation.
"""

from typing import Literal, Dict, Any, Optional
from .black_scholes import BlackScholes
from .binomial_tree import BinomialTree
from .monte_carlo import MonteCarlo
import numpy as np


class OptionPricer:
    """
    Unified option pricing engine supporting multiple models.
    
    This class provides a clean interface for pricing options using
    different models (Black-Scholes, Binomial Tree, Monte Carlo) with
    complete Greeks calculation.
    """
    
    @staticmethod
    def price(spot: float, strike: float, time: float, volatility: float, 
              risk_free_rate: float, option_type: Literal["call", "put"], 
              model: Literal["black_scholes", "binomial", "monte_carlo"] = "black_scholes",
              **kwargs) -> float:
        """
        Calculate option price using specified model.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            model: Pricing model to use
            **kwargs: Additional model-specific parameters
                - steps: Number of steps for binomial tree
                - simulations: Number of simulations for Monte Carlo
                - is_american: Whether option is American (for binomial)
                - use_antithetic: Whether to use antithetic variates (for Monte Carlo)
            
        Returns:
            Option price
            
        Raises:
            ValueError: If model is not supported
        """
        if model == "black_scholes":
            return BlackScholes.price(spot, strike, time, volatility, risk_free_rate, option_type)
        
        elif model == "binomial":
            steps = kwargs.get("steps", 100)
            is_american = kwargs.get("is_american", False)
            return BinomialTree.price(spot, strike, time, volatility, risk_free_rate, 
                                    option_type, steps, is_american)
        
        elif model == "monte_carlo":
            simulations = kwargs.get("simulations", 10000)
            use_antithetic = kwargs.get("use_antithetic", True)
            return MonteCarlo.price(spot, strike, time, volatility, risk_free_rate, 
                                  option_type, simulations, use_antithetic)
        
        else:
            raise ValueError(f"Unsupported model: {model}")
    
    @staticmethod
    def greeks(spot: float, strike: float, time: float, volatility: float, 
               risk_free_rate: float, option_type: Literal["call", "put"], 
               model: Literal["black_scholes", "binomial", "monte_carlo"] = "black_scholes",
               **kwargs) -> Dict[str, float]:
        """
        Calculate all Greeks for the option using specified model.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            model: Pricing model to use
            **kwargs: Additional model-specific parameters
                - steps: Number of steps for binomial tree
                - simulations: Number of simulations for Monte Carlo
                - is_american: Whether option is American (for binomial)
                - use_antithetic: Whether to use antithetic variates (for Monte Carlo)
            
        Returns:
            Dictionary containing all Greeks (delta, gamma, vega, theta, rho)
            
        Raises:
            ValueError: If model is not supported
        """
        if model == "black_scholes":
            return BlackScholes.all_greeks(spot, strike, time, volatility, risk_free_rate, option_type)
        
        elif model == "binomial":
            steps = kwargs.get("steps", 100)
            is_american = kwargs.get("is_american", False)
            return BinomialTree.all_greeks(spot, strike, time, volatility, risk_free_rate, 
                                         option_type, steps, is_american)
        
        elif model == "monte_carlo":
            simulations = kwargs.get("simulations", 10000)
            use_antithetic = kwargs.get("use_antithetic", True)
            return MonteCarlo.all_greeks(spot, strike, time, volatility, risk_free_rate, 
                                       option_type, simulations, use_antithetic)
        
        else:
            raise ValueError(f"Unsupported model: {model}")
    
    @staticmethod
    def price_and_greeks(spot: float, strike: float, time: float, volatility: float, 
                         risk_free_rate: float, option_type: Literal["call", "put"], 
                         model: Literal["black_scholes", "binomial", "monte_carlo"] = "black_scholes",
                         **kwargs) -> Dict[str, Any]:
        """
        Calculate both option price and all Greeks using specified model.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            model: Pricing model to use
            **kwargs: Additional model-specific parameters
            
        Returns:
            Dictionary containing price and all Greeks
        """
        price = OptionPricer.price(spot, strike, time, volatility, risk_free_rate, 
                                  option_type, model, **kwargs)
        greeks = OptionPricer.greeks(spot, strike, time, volatility, risk_free_rate, 
                                    option_type, model, **kwargs)
        
        return {
            "price": price,
            "greeks": greeks,
            "model": model,
            "parameters": {
                "spot": spot,
                "strike": strike,
                "time": time,
                "volatility": volatility,
                "risk_free_rate": risk_free_rate,
                "option_type": option_type,
                **kwargs
            }
        }
    
    @staticmethod
    def compare_models(spot: float, strike: float, time: float, volatility: float, 
                       risk_free_rate: float, option_type: Literal["call", "put"],
                       models: list = None, **kwargs) -> Dict[str, Any]:
        """
        Compare option prices and Greeks across different models.
        
        Args:
            spot: Current spot price
            strike: Strike price
            time: Time to expiry (in years)
            volatility: Annualized volatility
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            models: List of models to compare (default: all models)
            **kwargs: Additional model-specific parameters
            
        Returns:
            Dictionary containing results for each model
        """
        if models is None:
            models = ["black_scholes", "binomial", "monte_carlo"]
        
        results = {}
        
        for model in models:
            try:
                results[model] = OptionPricer.price_and_greeks(
                    spot, strike, time, volatility, risk_free_rate, 
                    option_type, model, **kwargs
                )
            except Exception as e:
                results[model] = {"error": str(e)}
        
        return results


class SurfaceGenerator:
    """
    Generate surface plot data for option pricing visualization.
    """
    
    @staticmethod
    def price_surface(spot: float, time: float, risk_free_rate: float, 
                     option_type: Literal["call", "put"],
                     model: Literal["black_scholes", "binomial", "monte_carlo"] = "black_scholes",
                     strike_range: tuple = (50, 150, 50),
                     volatility_range: tuple = (0.1, 0.5, 20),
                     **kwargs) -> Dict[str, Any]:
        """
        Generate price surface data for visualization.
        
        Args:
            spot: Current spot price
            time: Time to expiry (in years)
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            model: Pricing model to use
            strike_range: (min_strike, max_strike, steps)
            volatility_range: (min_vol, max_vol, steps)
            **kwargs: Additional model-specific parameters
            
        Returns:
            Dictionary containing surface data for plotting
        """
        min_strike, max_strike, strike_steps = strike_range
        min_vol, max_vol, vol_steps = volatility_range
        
        strikes = np.linspace(min_strike, max_strike, strike_steps)
        volatilities = np.linspace(min_vol, max_vol, vol_steps)
        
        prices = np.zeros((vol_steps, strike_steps))
        
        for i, vol in enumerate(volatilities):
            for j, strike in enumerate(strikes):
                try:
                    prices[i, j] = OptionPricer.price(
                        spot, strike, time, vol, risk_free_rate, 
                        option_type, model, **kwargs
                    )
                except:
                    prices[i, j] = np.nan
        
        return {
            "strikes": strikes,
            "volatilities": volatilities,
            "prices": prices,
            "model": model,
            "option_type": option_type
        }
    
    @staticmethod
    def greek_surface(spot: float, time: float, risk_free_rate: float, 
                     option_type: Literal["call", "put"], greek: str,
                     model: Literal["black_scholes", "binomial", "monte_carlo"] = "black_scholes",
                     strike_range: tuple = (50, 150, 50),
                     volatility_range: tuple = (0.1, 0.5, 20),
                     **kwargs) -> Dict[str, Any]:
        """
        Generate Greek surface data for visualization.
        
        Args:
            spot: Current spot price
            time: Time to expiry (in years)
            risk_free_rate: Risk-free interest rate
            option_type: "call" or "put"
            greek: Greek to calculate ("delta", "gamma", "vega", "theta", "rho")
            model: Pricing model to use
            strike_range: (min_strike, max_strike, steps)
            volatility_range: (min_vol, max_vol, steps)
            **kwargs: Additional model-specific parameters
            
        Returns:
            Dictionary containing surface data for plotting
        """
        min_strike, max_strike, strike_steps = strike_range
        min_vol, max_vol, vol_steps = volatility_range
        
        strikes = np.linspace(min_strike, max_strike, strike_steps)
        volatilities = np.linspace(min_vol, max_vol, vol_steps)
        
        greek_values = np.zeros((vol_steps, strike_steps))
        
        for i, vol in enumerate(volatilities):
            for j, strike in enumerate(strikes):
                try:
                    greeks = OptionPricer.greeks(
                        spot, strike, time, vol, risk_free_rate, 
                        option_type, model, **kwargs
                    )
                    greek_values[i, j] = greeks[greek]
                except:
                    greek_values[i, j] = np.nan
        
        return {
            "strikes": strikes,
            "volatilities": volatilities,
            "greek_values": greek_values,
            "greek": greek,
            "model": model,
            "option_type": option_type
        }
