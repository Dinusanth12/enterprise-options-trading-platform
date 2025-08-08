"""
Market Data Service for Enterprise Options Trading Platform.

This module provides real-time and historical market data integration
using various data sources like Alpha Vantage, Yahoo Finance, etc.
"""

import streamlit as st
import requests
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta
import time
import yfinance as yf

class MarketDataService:
    """Service for fetching real market data."""
    
    def __init__(self):
        self.cache = {}
        self.cache_timeout = 300  # 5 minutes
        self.last_update = {}
    
    def get_real_time_price(self, symbol: str) -> Optional[float]:
        """Get real-time price for a symbol."""
        try:
            # Use Yahoo Finance for real-time data
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return info.get('regularMarketPrice', None)
        except Exception as e:
            st.error(f"Error fetching real-time price for {symbol}: {str(e)}")
            return None
    
    def get_historical_data(self, symbol: str, period: str = "1y") -> Optional[pd.DataFrame]:
        """Get historical data for a symbol."""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            return hist
        except Exception as e:
            st.error(f"Error fetching historical data for {symbol}: {str(e)}")
            return None
    
    def get_option_chain(self, symbol: str) -> Optional[Dict[str, Any]]:
        """Get option chain data for a symbol."""
        try:
            ticker = yf.Ticker(symbol)
            options = ticker.options
            
            if not options:
                return None
            
            # Get the nearest expiration
            nearest_expiry = options[0]
            chain = ticker.option_chain(nearest_expiry)
            
            return {
                'expiry': nearest_expiry,
                'calls': chain.calls.to_dict('records'),
                'puts': chain.puts.to_dict('records')
            }
        except Exception as e:
            st.error(f"Error fetching option chain for {symbol}: {str(e)}")
            return None
    
    def get_market_overview(self) -> Dict[str, Any]:
        """Get market overview with real indices."""
        try:
            # Major indices
            indices = {
                'SPY': 'S&P 500 ETF',
                'QQQ': 'NASDAQ-100 ETF', 
                'IWM': 'Russell 2000 ETF',
                'GLD': 'Gold ETF',
                'TLT': '20+ Year Treasury Bond ETF'
            }
            
            market_data = {}
            for symbol, name in indices.items():
                try:
                    ticker = yf.Ticker(symbol)
                    info = ticker.info
                    
                    current_price = info.get('regularMarketPrice', 0)
                    previous_close = info.get('regularMarketPreviousClose', current_price)
                    change = current_price - previous_close
                    change_percent = (change / previous_close) * 100 if previous_close else 0
                    
                    market_data[symbol] = {
                        'name': name,
                        'price': current_price,
                        'change': change,
                        'change_percent': change_percent,
                        'volume': info.get('volume', 0)
                    }
                except Exception as e:
                    st.warning(f"Could not fetch data for {symbol}: {str(e)}")
                    # Fallback to simulated data
                    market_data[symbol] = self._get_simulated_market_data(symbol, name)
            
            return market_data
            
        except Exception as e:
            st.error(f"Error fetching market overview: {str(e)}")
            return self._get_simulated_market_overview()
    
    def get_volatility_data(self, symbol: str) -> Optional[Dict[str, Any]]:
        """Get volatility data for a symbol."""
        try:
            # Get historical data
            hist_data = self.get_historical_data(symbol, "3mo")
            if hist_data is None:
                return None
            
            # Calculate realized volatility
            returns = hist_data['Close'].pct_change().dropna()
            realized_vol = returns.std() * np.sqrt(252) * 100  # Annualized percentage
            
            # Calculate VIX-like measure (simplified)
            rolling_vol = returns.rolling(window=20).std() * np.sqrt(252) * 100
            
            return {
                'realized_volatility': realized_vol,
                'rolling_volatility': rolling_vol.tolist(),
                'current_volatility': rolling_vol.iloc[-1] if len(rolling_vol) > 0 else realized_vol
            }
            
        except Exception as e:
            st.error(f"Error calculating volatility for {symbol}: {str(e)}")
            return None
    
    def _get_simulated_market_data(self, symbol: str, name: str) -> Dict[str, Any]:
        """Get simulated market data as fallback."""
        base_prices = {
            'SPY': 450.0,
            'QQQ': 380.0,
            'IWM': 180.0,
            'GLD': 190.0,
            'TLT': 90.0
        }
        
        base_price = base_prices.get(symbol, 100.0)
        change = np.random.normal(0, base_price * 0.01)
        current_price = base_price + change
        change_percent = (change / base_price) * 100
        
        return {
            'name': name,
            'price': round(current_price, 2),
            'change': round(change, 2),
            'change_percent': round(change_percent, 2),
            'volume': int(np.random.uniform(1000000, 50000000))
        }
    
    def _get_simulated_market_overview(self) -> Dict[str, Any]:
        """Get simulated market overview as fallback."""
        return {
            'SPY': self._get_simulated_market_data('SPY', 'S&P 500 ETF'),
            'QQQ': self._get_simulated_market_data('QQQ', 'NASDAQ-100 ETF'),
            'IWM': self._get_simulated_market_data('IWM', 'Russell 2000 ETF'),
            'GLD': self._get_simulated_market_data('GLD', 'Gold ETF'),
            'TLT': self._get_simulated_market_data('TLT', '20+ Year Treasury Bond ETF')
        }

# Global market data service instance
market_data_service = MarketDataService()

def get_real_time_market_data() -> Dict[str, Any]:
    """Get real-time market data."""
    return market_data_service.get_market_overview()

def get_option_chain_data(symbol: str) -> Optional[Dict[str, Any]]:
    """Get option chain data for a symbol."""
    return market_data_service.get_option_chain(symbol)

def get_volatility_data(symbol: str) -> Optional[Dict[str, Any]]:
    """Get volatility data for a symbol."""
    return market_data_service.get_volatility_data(symbol)
