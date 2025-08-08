"""
API client utilities for Options Simulator Pro.

This module handles all API communication with the backend.
"""

import streamlit as st
import requests
from typing import Dict, Any, Optional

# API configuration
API_BASE_URL = "http://localhost:8000/api/v1"

def check_api_health() -> bool:
    """
    Check if the API is running and healthy.
    
    Returns:
        True if API is healthy, False otherwise
    """
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def make_api_request(endpoint: str, params: Dict[str, Any] = None, method: str = "GET") -> Optional[Dict[str, Any]]:
    """
    Make API request to the backend.
    
    Args:
        endpoint: API endpoint
        params: Query parameters or request body
        method: HTTP method (GET or POST)
        
    Returns:
        API response or None if failed
    """
    try:
        url = f"{API_BASE_URL}{endpoint}"
        if method.upper() == "POST":
            response = requests.post(url, json=params, timeout=30)
        else:
            response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ **Backend API is not running!** Please start the backend server first.")
        st.info("💡 **Solution:** Run `python run_backend.py` in a separate terminal.")
        return None
    except requests.exceptions.Timeout:
        st.error("⏰ **API request timed out!** The backend is taking too long to respond.")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"🔌 **API request failed:** {str(e)}")
        return None

def calculate_option_price_and_greeks(params: Dict[str, Any]) -> tuple[Optional[Dict[str, Any]], Optional[Dict[str, Any]]]:
    """
    Calculate option price and Greeks using the API.
    
    Args:
        params: Input parameters
        
    Returns:
        Tuple of (price_response, greeks_response)
    """
    # Convert percentages to decimals
    api_params = params.copy()
    api_params['volatility'] = params['volatility'] / 100
    api_params['risk_free_rate'] = params['risk_free_rate'] / 100
    
    # Get price and Greeks
    price_response = make_api_request("/price", api_params, "POST")
    greeks_response = make_api_request("/greeks", api_params, "POST")
    
    return price_response, greeks_response

def get_surface_data(surface_params: Dict[str, Any], plot_type: str) -> Optional[Dict[str, Any]]:
    """
    Get surface plot data from the API.
    
    Args:
        surface_params: Parameters for surface calculation
        plot_type: Type of surface plot
        
    Returns:
        Surface data or None if failed
    """
    if plot_type == "price":
        return make_api_request("/surface/price", surface_params)
    else:
        return make_api_request(f"/surface/greek/{plot_type}", surface_params)

def compare_models(compare_params: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Compare different pricing models.
    
    Args:
        compare_params: Parameters for model comparison
        
    Returns:
        Comparison data or None if failed
    """
    return make_api_request("/compare", compare_params)
