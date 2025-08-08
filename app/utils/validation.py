"""
Input validation utilities for the Options Simulator Pro.
"""

from typing import Union, Optional
from pydantic import BaseModel, validator
import numpy as np


class OptionInput(BaseModel):
    """Input model for option pricing calculations."""
    
    option_type: str  # "call" or "put"
    model: str  # "black_scholes", "binomial", "monte_carlo"
    spot_price: float
    strike_price: float
    time_to_expiry: float
    volatility: float
    risk_free_rate: float
    steps: Optional[int] = 100  # For binomial tree
    simulations: Optional[int] = 10000  # For Monte Carlo
    
    @validator('option_type')
    def validate_option_type(cls, v):
        if v.lower() not in ['call', 'put']:
            raise ValueError('option_type must be "call" or "put"')
        return v.lower()
    
    @validator('model')
    def validate_model(cls, v):
        valid_models = ['black_scholes', 'binomial', 'monte_carlo']
        if v.lower() not in valid_models:
            raise ValueError(f'model must be one of {valid_models}')
        return v.lower()
    
    @validator('spot_price')
    def validate_spot_price(cls, v):
        if v <= 0:
            raise ValueError('spot_price must be positive')
        return v
    
    @validator('strike_price')
    def validate_strike_price(cls, v):
        if v <= 0:
            raise ValueError('strike_price must be positive')
        return v
    
    @validator('time_to_expiry')
    def validate_time_to_expiry(cls, v):
        if v <= 0:
            raise ValueError('time_to_expiry must be positive')
        return v
    
    @validator('volatility')
    def validate_volatility(cls, v):
        if v <= 0 or v > 5:  # Max 500% volatility
            raise ValueError('volatility must be between 0 and 5 (500%)')
        return v
    
    @validator('risk_free_rate')
    def validate_risk_free_rate(cls, v):
        if v < -0.5 or v > 2:  # Between -50% and 200%
            raise ValueError('risk_free_rate must be between -0.5 and 2')
        return v
    
    @validator('steps')
    def validate_steps(cls, v):
        if v is not None and (v < 1 or v > 1000):
            raise ValueError('steps must be between 1 and 1000')
        return v
    
    @validator('simulations')
    def validate_simulations(cls, v):
        if v is not None and (v < 100 or v > 1000000):
            raise ValueError('simulations must be between 100 and 1000000')
        return v


class SurfaceInput(BaseModel):
    """Input model for surface plot generation."""
    
    option_type: str
    model: str
    spot_price: float
    time_to_expiry: float
    risk_free_rate: float
    strike_range: tuple[float, float, int]  # (min, max, steps)
    volatility_range: tuple[float, float, int]  # (min, max, steps)
    
    @validator('option_type')
    def validate_option_type(cls, v):
        if v.lower() not in ['call', 'put']:
            raise ValueError('option_type must be "call" or "put"')
        return v.lower()
    
    @validator('model')
    def validate_model(cls, v):
        valid_models = ['black_scholes', 'binomial', 'monte_carlo']
        if v.lower() not in valid_models:
            raise ValueError(f'model must be one of {valid_models}')
        return v.lower()
    
    @validator('strike_range')
    def validate_strike_range(cls, v):
        min_strike, max_strike, steps = v
        if min_strike <= 0 or max_strike <= 0:
            raise ValueError('strike prices must be positive')
        if min_strike >= max_strike:
            raise ValueError('min_strike must be less than max_strike')
        if steps < 2 or steps > 100:
            raise ValueError('strike steps must be between 2 and 100')
        return v
    
    @validator('volatility_range')
    def validate_volatility_range(cls, v):
        min_vol, max_vol, steps = v
        if min_vol <= 0 or max_vol <= 0:
            raise ValueError('volatility must be positive')
        if min_vol >= max_vol:
            raise ValueError('min_volatility must be less than max_volatility')
        if steps < 2 or steps > 100:
            raise ValueError('volatility steps must be between 2 and 100')
        return v


def validate_greek_inputs(spot: float, strike: float, time: float, 
                         vol: float, rate: float) -> bool:
    """Validate inputs for Greek calculations."""
    try:
        if spot <= 0 or strike <= 0 or time <= 0 or vol <= 0:
            return False
        if vol > 5 or rate < -0.5 or rate > 2:
            return False
        return True
    except:
        return False


def generate_surface_grid(min_val: float, max_val: float, steps: int) -> np.ndarray:
    """Generate evenly spaced grid for surface plots."""
    return np.linspace(min_val, max_val, steps)
