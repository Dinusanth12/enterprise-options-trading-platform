"""
Greeks calculation API endpoint for the Options Simulator Pro.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Literal, Dict
from ..core.models import OptionPricer
from ..utils.validation import OptionInput

router = APIRouter()


class GreeksRequest(BaseModel):
    """Request model for Greeks calculation."""
    option_type: Literal["call", "put"]
    model: Literal["black_scholes", "binomial", "monte_carlo"]
    spot_price: float
    strike_price: float
    time_to_expiry: float
    volatility: float
    risk_free_rate: float
    steps: Optional[int] = 100
    simulations: Optional[int] = 10000
    is_american: Optional[bool] = False
    use_antithetic: Optional[bool] = True


class GreeksResponse(BaseModel):
    """Response model for Greeks calculation."""
    greeks: Dict[str, float]
    model: str
    option_type: str
    parameters: dict


@router.post("/greeks", response_model=GreeksResponse)
async def calculate_greeks(request: GreeksRequest):
    """
    Calculate all Greeks for the option using specified model.
    
    Args:
        request: Greeks calculation request
        
    Returns:
        All Greeks (delta, gamma, vega, theta, rho) and calculation details
        
    Raises:
        HTTPException: If calculation fails
    """
    try:
        # Validate inputs
        option_input = OptionInput(
            option_type=request.option_type,
            model=request.model,
            spot_price=request.spot_price,
            strike_price=request.strike_price,
            time_to_expiry=request.time_to_expiry,
            volatility=request.volatility,
            risk_free_rate=request.risk_free_rate,
            steps=request.steps,
            simulations=request.simulations
        )
        
        # Calculate Greeks
        kwargs = {}
        if request.model == "binomial":
            kwargs["steps"] = request.steps
            kwargs["is_american"] = request.is_american
        elif request.model == "monte_carlo":
            kwargs["simulations"] = request.simulations
            kwargs["use_antithetic"] = request.use_antithetic
        
        greeks = OptionPricer.greeks(
            spot=request.spot_price,
            strike=request.strike_price,
            time=request.time_to_expiry,
            volatility=request.volatility,
            risk_free_rate=request.risk_free_rate,
            option_type=request.option_type,
            model=request.model,
            **kwargs
        )
        
        return GreeksResponse(
            greeks=greeks,
            model=request.model,
            option_type=request.option_type,
            parameters={
                "spot_price": request.spot_price,
                "strike_price": request.strike_price,
                "time_to_expiry": request.time_to_expiry,
                "volatility": request.volatility,
                "risk_free_rate": request.risk_free_rate,
                "steps": request.steps,
                "simulations": request.simulations,
                "is_american": request.is_american,
                "use_antithetic": request.use_antithetic
            }
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Calculation error: {str(e)}")


@router.get("/greeks")
async def calculate_greeks_get(
    option_type: Literal["call", "put"],
    model: Literal["black_scholes", "binomial", "monte_carlo"],
    spot_price: float,
    strike_price: float,
    time_to_expiry: float,
    volatility: float,
    risk_free_rate: float,
    steps: Optional[int] = 100,
    simulations: Optional[int] = 10000,
    is_american: Optional[bool] = False,
    use_antithetic: Optional[bool] = True
):
    """
    Calculate all Greeks using GET request.
    
    Args:
        option_type: "call" or "put"
        model: Pricing model to use
        spot_price: Current spot price
        strike_price: Strike price
        time_to_expiry: Time to expiry (in years)
        volatility: Annualized volatility
        risk_free_rate: Risk-free interest rate
        steps: Number of steps for binomial tree
        simulations: Number of simulations for Monte Carlo
        is_american: Whether option is American (for binomial)
        use_antithetic: Whether to use antithetic variates (for Monte Carlo)
        
    Returns:
        All Greeks and calculation details
    """
    try:
        # Validate inputs
        option_input = OptionInput(
            option_type=option_type,
            model=model,
            spot_price=spot_price,
            strike_price=strike_price,
            time_to_expiry=time_to_expiry,
            volatility=volatility,
            risk_free_rate=risk_free_rate,
            steps=steps,
            simulations=simulations
        )
        
        # Calculate Greeks
        kwargs = {}
        if model == "binomial":
            kwargs["steps"] = steps
            kwargs["is_american"] = is_american
        elif model == "monte_carlo":
            kwargs["simulations"] = simulations
            kwargs["use_antithetic"] = use_antithetic
        
        greeks = OptionPricer.greeks(
            spot=spot_price,
            strike=strike_price,
            time=time_to_expiry,
            volatility=volatility,
            risk_free_rate=risk_free_rate,
            option_type=option_type,
            model=model,
            **kwargs
        )
        
        return {
            "greeks": greeks,
            "model": model,
            "option_type": option_type,
            "parameters": {
                "spot_price": spot_price,
                "strike_price": strike_price,
                "time_to_expiry": time_to_expiry,
                "volatility": volatility,
                "risk_free_rate": risk_free_rate,
                "steps": steps,
                "simulations": simulations,
                "is_american": is_american,
                "use_antithetic": use_antithetic
            }
        }
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Calculation error: {str(e)}")


@router.get("/greeks/{greek}")
async def calculate_single_greek(
    greek: Literal["delta", "gamma", "vega", "theta", "rho"],
    option_type: Literal["call", "put"],
    model: Literal["black_scholes", "binomial", "monte_carlo"],
    spot_price: float,
    strike_price: float,
    time_to_expiry: float,
    volatility: float,
    risk_free_rate: float,
    steps: Optional[int] = 100,
    simulations: Optional[int] = 10000,
    is_american: Optional[bool] = False,
    use_antithetic: Optional[bool] = True
):
    """
    Calculate a specific Greek using GET request.
    
    Args:
        greek: Specific Greek to calculate
        option_type: "call" or "put"
        model: Pricing model to use
        spot_price: Current spot price
        strike_price: Strike price
        time_to_expiry: Time to expiry (in years)
        volatility: Annualized volatility
        risk_free_rate: Risk-free interest rate
        steps: Number of steps for binomial tree
        simulations: Number of simulations for Monte Carlo
        is_american: Whether option is American (for binomial)
        use_antithetic: Whether to use antithetic variates (for Monte Carlo)
        
    Returns:
        Specific Greek value and calculation details
    """
    try:
        # Validate inputs
        option_input = OptionInput(
            option_type=option_type,
            model=model,
            spot_price=spot_price,
            strike_price=strike_price,
            time_to_expiry=time_to_expiry,
            volatility=volatility,
            risk_free_rate=risk_free_rate,
            steps=steps,
            simulations=simulations
        )
        
        # Calculate all Greeks
        kwargs = {}
        if model == "binomial":
            kwargs["steps"] = steps
            kwargs["is_american"] = is_american
        elif model == "monte_carlo":
            kwargs["simulations"] = simulations
            kwargs["use_antithetic"] = use_antithetic
        
        greeks = OptionPricer.greeks(
            spot=spot_price,
            strike=strike_price,
            time=time_to_expiry,
            volatility=volatility,
            risk_free_rate=risk_free_rate,
            option_type=option_type,
            model=model,
            **kwargs
        )
        
        if greek not in greeks:
            raise HTTPException(status_code=400, detail=f"Greek '{greek}' not available")
        
        return {
            "greek": greek,
            "value": greeks[greek],
            "model": model,
            "option_type": option_type,
            "parameters": {
                "spot_price": spot_price,
                "strike_price": strike_price,
                "time_to_expiry": time_to_expiry,
                "volatility": volatility,
                "risk_free_rate": risk_free_rate,
                "steps": steps,
                "simulations": simulations,
                "is_american": is_american,
                "use_antithetic": use_antithetic
            }
        }
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Calculation error: {str(e)}")
