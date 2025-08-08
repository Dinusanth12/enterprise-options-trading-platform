"""
Main FastAPI application for the Options Simulator Pro.

This module provides the main entry point for the FastAPI application
with all API endpoints for option pricing and Greeks calculation.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from typing import Dict, Any

from .api import price, greeks, surface
from .core.models import OptionPricer
from .utils.validation import OptionInput


# Create FastAPI app
app = FastAPI(
    title="Options Simulator Pro",
    description="""
    A comprehensive options pricing and Greeks simulator for traders and finance students.
    
    ## Features
    
    * **Multiple Pricing Models**: Black-Scholes, Binomial Tree, Monte Carlo
    * **Complete Greeks Calculation**: Delta, Gamma, Vega, Theta, Rho
    * **Surface Plot Generation**: 3D visualization data for prices and Greeks
    * **RESTful API**: Comprehensive endpoints for all calculations
    
    ## Models
    
    * **Black-Scholes**: Closed-form solution for European options
    * **Binomial Tree**: N-step tree with early exercise for American options
    * **Monte Carlo**: Simulation with antithetic variates for variance reduction
    
    ## Usage
    
    Use the interactive API documentation at `/docs` to explore all endpoints.
    """,
    version="1.0.0",
    contact={
        "name": "Options Simulator Pro",
        "url": "https://github.com/options-simulator-pro",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(price.router, prefix="/api/v1", tags=["Pricing"])
app.include_router(greeks.router, prefix="/api/v1", tags=["Greeks"])
app.include_router(surface.router, prefix="/api/v1", tags=["Surface Plots"])


@app.get("/")
async def root():
    """
    Root endpoint with API information.
    
    Returns:
        API information and available endpoints
    """
    return {
        "message": "Options Simulator Pro API",
        "version": "1.0.0",
        "description": "Comprehensive options pricing and Greeks simulator",
        "endpoints": {
            "pricing": "/api/v1/price",
            "greeks": "/api/v1/greeks",
            "surface_plots": "/api/v1/surface",
            "documentation": "/docs",
            "redoc": "/redoc"
        },
        "models": ["black_scholes", "binomial", "monte_carlo"],
        "option_types": ["call", "put"],
        "greeks": ["delta", "gamma", "vega", "theta", "rho"]
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        API health status
    """
    return {
        "status": "healthy",
        "message": "Options Simulator Pro API is running",
        "version": "1.0.0",
        "timestamp": "2024-01-01T00:00:00Z"
    }


@app.get("/api/v1/health")
async def api_health_check():
    """
    API health check endpoint.
    
    Returns:
        API health status
    """
    return {
        "status": "healthy",
        "message": "Options Simulator Pro API is running",
        "version": "1.0.0",
        "timestamp": "2024-01-01T00:00:00Z"
    }
    return {
        "status": "healthy",
        "service": "Options Simulator Pro",
        "version": "1.0.0"
    }


@app.get("/api/v1/compare")
async def compare_models(
    option_type: str = "call",
    model1: str = "black_scholes",
    model2: str = "binomial",
    spot_price: float = 100.0,
    strike_price: float = 100.0,
    time_to_expiry: float = 1.0,
    volatility: float = 0.2,
    risk_free_rate: float = 0.05,
    steps: int = 100,
    simulations: int = 10000,
    is_american: bool = False,
    use_antithetic: bool = True
):
    """
    Compare option prices and Greeks across different models.
    
    Args:
        option_type: "call" or "put"
        model1: First model to compare
        model2: Second model to compare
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
        Comparison results for both models
    """
    try:
        # Validate inputs
        option_input = OptionInput(
            option_type=option_type,
            model=model1,  # Use first model for validation
            spot_price=spot_price,
            strike_price=strike_price,
            time_to_expiry=time_to_expiry,
            volatility=volatility,
            risk_free_rate=risk_free_rate,
            steps=steps,
            simulations=simulations
        )
        
        # Compare models
        models_to_compare = [model1, model2]
        comparison = OptionPricer.compare_models(
            spot=spot_price,
            strike=strike_price,
            time=time_to_expiry,
            volatility=volatility,
            risk_free_rate=risk_free_rate,
            option_type=option_type,
            models=models_to_compare,
            steps=steps,
            simulations=simulations,
            is_american=is_american,
            use_antithetic=use_antithetic
        )
        
        return {
            "comparison": comparison,
            "parameters": {
                "option_type": option_type,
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
        raise HTTPException(status_code=500, detail=f"Comparison error: {str(e)}")


@app.get("/api/v1/info")
async def get_api_info():
    """
    Get comprehensive API information.
    
    Returns:
        Detailed API information including models, parameters, and examples
    """
    return {
        "api_info": {
            "name": "Options Simulator Pro",
            "version": "1.0.0",
            "description": "Comprehensive options pricing and Greeks simulator"
        },
        "models": {
            "black_scholes": {
                "description": "Closed-form solution for European options",
                "supported_options": ["call", "put"],
                "greeks": ["delta", "gamma", "vega", "theta", "rho"],
                "parameters": ["spot_price", "strike_price", "time_to_expiry", "volatility", "risk_free_rate"]
            },
            "binomial": {
                "description": "N-step tree with early exercise for American options",
                "supported_options": ["call", "put"],
                "greeks": ["delta", "gamma", "vega", "theta", "rho"],
                "parameters": ["spot_price", "strike_price", "time_to_expiry", "volatility", "risk_free_rate", "steps", "is_american"]
            },
            "monte_carlo": {
                "description": "Simulation with antithetic variates for variance reduction",
                "supported_options": ["call", "put"],
                "greeks": ["delta", "gamma", "vega", "theta", "rho"],
                "parameters": ["spot_price", "strike_price", "time_to_expiry", "volatility", "risk_free_rate", "simulations", "use_antithetic"]
            }
        },
        "endpoints": {
            "pricing": {
                "GET": "/api/v1/price",
                "POST": "/api/v1/price",
                "description": "Calculate option price"
            },
            "greeks": {
                "GET": "/api/v1/greeks",
                "POST": "/api/v1/greeks",
                "GET_specific": "/api/v1/greeks/{greek}",
                "description": "Calculate option Greeks"
            },
            "surface_plots": {
                "GET_price": "/api/v1/surface/price",
                "POST_price": "/api/v1/surface/price",
                "GET_greek": "/api/v1/surface/greek/{greek}",
                "POST_greek": "/api/v1/surface/greek/{greek}",
                "description": "Generate surface plot data"
            },
            "comparison": {
                "GET": "/api/v1/compare",
                "description": "Compare models"
            }
        },
        "examples": {
            "black_scholes_call": {
                "url": "/api/v1/price?option_type=call&model=black_scholes&spot_price=100&strike_price=100&time_to_expiry=1&volatility=0.2&risk_free_rate=0.05",
                "description": "Calculate Black-Scholes call option price"
            },
            "binomial_put": {
                "url": "/api/v1/price?option_type=put&model=binomial&spot_price=100&strike_price=100&time_to_expiry=1&volatility=0.2&risk_free_rate=0.05&steps=100&is_american=true",
                "description": "Calculate binomial put option price (American)"
            },
            "monte_carlo_greeks": {
                "url": "/api/v1/greeks?option_type=call&model=monte_carlo&spot_price=100&strike_price=100&time_to_expiry=1&volatility=0.2&risk_free_rate=0.05&simulations=10000",
                "description": "Calculate Monte Carlo Greeks"
            }
        }
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    Global exception handler for unhandled errors.
    
    Args:
        request: FastAPI request object
        exc: Exception that occurred
        
    Returns:
        JSON response with error details
    """
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc),
            "type": type(exc).__name__
        }
    )


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
