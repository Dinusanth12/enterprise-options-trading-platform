"""
Price calculation API endpoint for the Options Simulator Pro.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Literal
from ..core.models import OptionPricer
from ..utils.validation import OptionInput

router = APIRouter()


class PriceRequest(BaseModel):
    """Request model for price calculation."""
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


class PriceResponse(BaseModel):
    """Response model for price calculation."""
    price: float
    model: str
    option_type: str
    parameters: dict


@router.post("/price", response_model=PriceResponse)
async def calculate_price(request: PriceRequest):
    """
    Calculate option price using specified model.
    
    Args:
        request: Price calculation request
        
    Returns:
        Option price and calculation details
        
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
        
        # Calculate price
        kwargs = {}
        if request.model == "binomial":
            kwargs["steps"] = request.steps
            kwargs["is_american"] = request.is_american
        elif request.model == "monte_carlo":
            kwargs["simulations"] = request.simulations
            kwargs["use_antithetic"] = request.use_antithetic
        
        price = OptionPricer.price(
            spot=request.spot_price,
            strike=request.strike_price,
            time=request.time_to_expiry,
            volatility=request.volatility,
            risk_free_rate=request.risk_free_rate,
            option_type=request.option_type,
            model=request.model,
            **kwargs
        )
        
        return PriceResponse(
            price=price,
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


@router.get("/price")
async def calculate_price_get(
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
    Calculate option price using GET request.
    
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
        Option price and calculation details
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
        
        # Calculate price
        kwargs = {}
        if model == "binomial":
            kwargs["steps"] = steps
            kwargs["is_american"] = is_american
        elif model == "monte_carlo":
            kwargs["simulations"] = simulations
            kwargs["use_antithetic"] = use_antithetic
        
        price = OptionPricer.price(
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
            "price": price,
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
