"""
Surface plot data API endpoint for the Options Simulator Pro.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Literal, List, Tuple
from ..core.models import SurfaceGenerator
from ..utils.validation import SurfaceInput

router = APIRouter()


class SurfaceRequest(BaseModel):
    """Request model for surface data generation."""
    option_type: Literal["call", "put"]
    model: Literal["black_scholes", "binomial", "monte_carlo"]
    spot_price: float
    time_to_expiry: float
    risk_free_rate: float
    strike_range: Tuple[float, float, int]  # (min, max, steps)
    volatility_range: Tuple[float, float, int]  # (min, max, steps)
    steps: Optional[int] = 100
    simulations: Optional[int] = 10000
    is_american: Optional[bool] = False
    use_antithetic: Optional[bool] = True


class SurfaceResponse(BaseModel):
    """Response model for surface data generation."""
    strikes: List[float]
    volatilities: List[float]
    values: List[List[float]]
    model: str
    option_type: str
    surface_type: str
    parameters: dict


@router.post("/surface/price", response_model=SurfaceResponse)
async def generate_price_surface(request: SurfaceRequest):
    """
    Generate price surface data for visualization.
    
    Args:
        request: Surface data generation request
        
    Returns:
        Price surface data for plotting
        
    Raises:
        HTTPException: If calculation fails
    """
    try:
        # Validate inputs
        surface_input = SurfaceInput(
            option_type=request.option_type,
            model=request.model,
            spot_price=request.spot_price,
            time_to_expiry=request.time_to_expiry,
            risk_free_rate=request.risk_free_rate,
            strike_range=request.strike_range,
            volatility_range=request.volatility_range
        )
        
        # Generate surface data
        kwargs = {}
        if request.model == "binomial":
            kwargs["steps"] = request.steps
            kwargs["is_american"] = request.is_american
        elif request.model == "monte_carlo":
            kwargs["simulations"] = request.simulations
            kwargs["use_antithetic"] = request.use_antithetic
        
        surface_data = SurfaceGenerator.price_surface(
            spot=request.spot_price,
            time=request.time_to_expiry,
            risk_free_rate=request.risk_free_rate,
            option_type=request.option_type,
            model=request.model,
            strike_range=request.strike_range,
            volatility_range=request.volatility_range,
            **kwargs
        )
        
        return SurfaceResponse(
            strikes=surface_data["strikes"].tolist(),
            volatilities=surface_data["volatilities"].tolist(),
            values=surface_data["prices"].tolist(),
            model=request.model,
            option_type=request.option_type,
            surface_type="price",
            parameters={
                "spot_price": request.spot_price,
                "time_to_expiry": request.time_to_expiry,
                "risk_free_rate": request.risk_free_rate,
                "strike_range": request.strike_range,
                "volatility_range": request.volatility_range,
                "steps": request.steps,
                "simulations": request.simulations,
                "is_american": request.is_american,
                "use_antithetic": request.use_antithetic
            }
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Surface generation error: {str(e)}")


@router.post("/surface/greek/{greek}", response_model=SurfaceResponse)
async def generate_greek_surface(
    greek: Literal["delta", "gamma", "vega", "theta", "rho"],
    request: SurfaceRequest
):
    """
    Generate Greek surface data for visualization.
    
    Args:
        greek: Specific Greek to calculate
        request: Surface data generation request
        
    Returns:
        Greek surface data for plotting
        
    Raises:
        HTTPException: If calculation fails
    """
    try:
        # Validate inputs
        surface_input = SurfaceInput(
            option_type=request.option_type,
            model=request.model,
            spot_price=request.spot_price,
            time_to_expiry=request.time_to_expiry,
            risk_free_rate=request.risk_free_rate,
            strike_range=request.strike_range,
            volatility_range=request.volatility_range
        )
        
        # Generate surface data
        kwargs = {}
        if request.model == "binomial":
            kwargs["steps"] = request.steps
            kwargs["is_american"] = request.is_american
        elif request.model == "monte_carlo":
            kwargs["simulations"] = request.simulations
            kwargs["use_antithetic"] = request.use_antithetic
        
        surface_data = SurfaceGenerator.greek_surface(
            spot=request.spot_price,
            time=request.time_to_expiry,
            risk_free_rate=request.risk_free_rate,
            option_type=request.option_type,
            greek=greek,
            model=request.model,
            strike_range=request.strike_range,
            volatility_range=request.volatility_range,
            **kwargs
        )
        
        return SurfaceResponse(
            strikes=surface_data["strikes"].tolist(),
            volatilities=surface_data["volatilities"].tolist(),
            values=surface_data["greek_values"].tolist(),
            model=request.model,
            option_type=request.option_type,
            surface_type=f"{greek}_surface",
            parameters={
                "spot_price": request.spot_price,
                "time_to_expiry": request.time_to_expiry,
                "risk_free_rate": request.risk_free_rate,
                "strike_range": request.strike_range,
                "volatility_range": request.volatility_range,
                "steps": request.steps,
                "simulations": request.simulations,
                "is_american": request.is_american,
                "use_antithetic": request.use_antithetic
            }
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Surface generation error: {str(e)}")


@router.get("/surface/price")
async def generate_price_surface_get(
    option_type: Literal["call", "put"],
    model: Literal["black_scholes", "binomial", "monte_carlo"],
    spot_price: float,
    time_to_expiry: float,
    risk_free_rate: float,
    min_strike: float,
    max_strike: float,
    strike_steps: int = 50,
    min_volatility: float = 0.1,
    max_volatility: float = 0.5,
    volatility_steps: int = 20,
    steps: Optional[int] = 100,
    simulations: Optional[int] = 10000,
    is_american: Optional[bool] = False,
    use_antithetic: Optional[bool] = True
):
    """
    Generate price surface data using GET request.
    
    Args:
        option_type: "call" or "put"
        model: Pricing model to use
        spot_price: Current spot price
        time_to_expiry: Time to expiry (in years)
        risk_free_rate: Risk-free interest rate
        min_strike: Minimum strike price
        max_strike: Maximum strike price
        strike_steps: Number of strike price steps
        min_volatility: Minimum volatility
        max_volatility: Maximum volatility
        volatility_steps: Number of volatility steps
        steps: Number of steps for binomial tree
        simulations: Number of simulations for Monte Carlo
        is_american: Whether option is American (for binomial)
        use_antithetic: Whether to use antithetic variates (for Monte Carlo)
        
    Returns:
        Price surface data for plotting
    """
    try:
        strike_range = (min_strike, max_strike, strike_steps)
        volatility_range = (min_volatility, max_volatility, volatility_steps)
        
        # Validate inputs
        surface_input = SurfaceInput(
            option_type=option_type,
            model=model,
            spot_price=spot_price,
            time_to_expiry=time_to_expiry,
            risk_free_rate=risk_free_rate,
            strike_range=strike_range,
            volatility_range=volatility_range
        )
        
        # Generate surface data
        kwargs = {}
        if model == "binomial":
            kwargs["steps"] = steps
            kwargs["is_american"] = is_american
        elif model == "monte_carlo":
            kwargs["simulations"] = simulations
            kwargs["use_antithetic"] = use_antithetic
        
        surface_data = SurfaceGenerator.price_surface(
            spot=spot_price,
            time=time_to_expiry,
            risk_free_rate=risk_free_rate,
            option_type=option_type,
            model=model,
            strike_range=strike_range,
            volatility_range=volatility_range,
            **kwargs
        )
        
        return {
            "strikes": surface_data["strikes"].tolist(),
            "volatilities": surface_data["volatilities"].tolist(),
            "prices": surface_data["prices"].tolist(),
            "model": model,
            "option_type": option_type,
            "surface_type": "price",
            "parameters": {
                "spot_price": spot_price,
                "time_to_expiry": time_to_expiry,
                "risk_free_rate": risk_free_rate,
                "strike_range": strike_range,
                "volatility_range": volatility_range,
                "steps": steps,
                "simulations": simulations,
                "is_american": is_american,
                "use_antithetic": use_antithetic
            }
        }
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Surface generation error: {str(e)}")


@router.get("/surface/greek/{greek}")
async def generate_greek_surface_get(
    greek: Literal["delta", "gamma", "vega", "theta", "rho"],
    option_type: Literal["call", "put"],
    model: Literal["black_scholes", "binomial", "monte_carlo"],
    spot_price: float,
    time_to_expiry: float,
    risk_free_rate: float,
    min_strike: float,
    max_strike: float,
    strike_steps: int = 50,
    min_volatility: float = 0.1,
    max_volatility: float = 0.5,
    volatility_steps: int = 20,
    steps: Optional[int] = 100,
    simulations: Optional[int] = 10000,
    is_american: Optional[bool] = False,
    use_antithetic: Optional[bool] = True
):
    """
    Generate Greek surface data using GET request.
    
    Args:
        greek: Specific Greek to calculate
        option_type: "call" or "put"
        model: Pricing model to use
        spot_price: Current spot price
        time_to_expiry: Time to expiry (in years)
        risk_free_rate: Risk-free interest rate
        min_strike: Minimum strike price
        max_strike: Maximum strike price
        strike_steps: Number of strike price steps
        min_volatility: Minimum volatility
        max_volatility: Maximum volatility
        volatility_steps: Number of volatility steps
        steps: Number of steps for binomial tree
        simulations: Number of simulations for Monte Carlo
        is_american: Whether option is American (for binomial)
        use_antithetic: Whether to use antithetic variates (for Monte Carlo)
        
    Returns:
        Greek surface data for plotting
    """
    try:
        strike_range = (min_strike, max_strike, strike_steps)
        volatility_range = (min_volatility, max_volatility, volatility_steps)
        
        # Validate inputs
        surface_input = SurfaceInput(
            option_type=option_type,
            model=model,
            spot_price=spot_price,
            time_to_expiry=time_to_expiry,
            risk_free_rate=risk_free_rate,
            strike_range=strike_range,
            volatility_range=volatility_range
        )
        
        # Generate surface data
        kwargs = {}
        if model == "binomial":
            kwargs["steps"] = steps
            kwargs["is_american"] = is_american
        elif model == "monte_carlo":
            kwargs["simulations"] = simulations
            kwargs["use_antithetic"] = use_antithetic
        
        surface_data = SurfaceGenerator.greek_surface(
            spot=spot_price,
            time=time_to_expiry,
            risk_free_rate=risk_free_rate,
            option_type=option_type,
            greek=greek,
            model=model,
            strike_range=strike_range,
            volatility_range=volatility_range,
            **kwargs
        )
        
        return {
            "strikes": surface_data["strikes"].tolist(),
            "volatilities": surface_data["volatilities"].tolist(),
            "greek_values": surface_data["greek_values"].tolist(),
            "greek": greek,
            "model": model,
            "option_type": option_type,
            "surface_type": f"{greek}_surface",
            "parameters": {
                "spot_price": spot_price,
                "time_to_expiry": time_to_expiry,
                "risk_free_rate": risk_free_rate,
                "strike_range": strike_range,
                "volatility_range": volatility_range,
                "steps": steps,
                "simulations": simulations,
                "is_american": is_american,
                "use_antithetic": use_antithetic
            }
        }
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Surface generation error: {str(e)}")
